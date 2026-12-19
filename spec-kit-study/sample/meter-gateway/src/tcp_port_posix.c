/* tcp_port.h の PC（POSIX）用の実装。 */
#include "tcp_port.h"

#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <sys/select.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>

static int wait_fd(int fd, int for_write, uint32_t timeout_ms)
{
    fd_set set;
    struct timeval tv;

    FD_ZERO(&set);
    FD_SET(fd, &set);
    tv.tv_sec = (time_t)(timeout_ms / 1000U);
    tv.tv_usec = (suseconds_t)((timeout_ms % 1000U) * 1000U);
    return select(fd + 1, for_write ? NULL : &set, for_write ? &set : NULL, NULL, &tv);
}

tcp_result_t tcp_port_connect(tcp_conn_t *conn, const char *ip, uint16_t port,
                              uint32_t timeout_ms)
{
    struct sockaddr_in addr = {0};
    int fd;
    int err = 0;
    socklen_t err_len = sizeof(err);

    if (conn == NULL || ip == NULL) {
        return TCP_ERR_CONNECT;
    }
    conn->fd = -1;
    addr.sin_family = AF_INET;
    addr.sin_port = htons(port);
    if (inet_pton(AF_INET, ip, &addr.sin_addr) != 1) {
        return TCP_ERR_CONNECT;
    }
    fd = socket(AF_INET, SOCK_STREAM, 0);
    if (fd < 0) {
        return TCP_ERR_CONNECT;
    }
    (void)fcntl(fd, F_SETFL, fcntl(fd, F_GETFL, 0) | O_NONBLOCK);
    if (connect(fd, (struct sockaddr *)&addr, sizeof(addr)) != 0) {
        if (errno != EINPROGRESS) {
            close(fd);
            return TCP_ERR_CONNECT;
        }
        if (wait_fd(fd, 1, timeout_ms) <= 0) {
            close(fd);
            return TCP_ERR_TIMEOUT;
        }
        if (getsockopt(fd, SOL_SOCKET, SO_ERROR, &err, &err_len) != 0 || err != 0) {
            close(fd);
            return TCP_ERR_CONNECT;
        }
    }
    conn->fd = fd;
    return TCP_OK;
}

tcp_result_t tcp_port_send(tcp_conn_t *conn, const uint8_t *data, size_t len)
{
    size_t sent = 0;

    if (conn == NULL || conn->fd < 0 || data == NULL) {
        return TCP_ERR_IO;
    }
    while (sent < len) {
        ssize_t n = send(conn->fd, data + sent, len - sent, MSG_NOSIGNAL);
        if (n > 0) {
            sent += (size_t)n;
        } else if (errno == EAGAIN || errno == EWOULDBLOCK) {
            if (wait_fd(conn->fd, 1, 1000U) <= 0) {
                return TCP_ERR_TIMEOUT;
            }
        } else {
            return (errno == EPIPE || errno == ECONNRESET) ? TCP_ERR_CLOSED : TCP_ERR_IO;
        }
    }
    return TCP_OK;
}

tcp_result_t tcp_port_recv(tcp_conn_t *conn, uint8_t *buf, size_t len,
                           uint32_t timeout_ms)
{
    size_t got = 0;

    if (conn == NULL || conn->fd < 0 || buf == NULL) {
        return TCP_ERR_IO;
    }
    while (got < len) {
        ssize_t n;

        if (wait_fd(conn->fd, 0, timeout_ms) <= 0) {
            return TCP_ERR_TIMEOUT;
        }
        n = recv(conn->fd, buf + got, len - got, 0);
        if (n > 0) {
            got += (size_t)n;
        } else if (n == 0) {
            return TCP_ERR_CLOSED;
        } else if (errno != EAGAIN && errno != EWOULDBLOCK) {
            return TCP_ERR_IO;
        }
    }
    return TCP_OK;
}

void tcp_port_close(tcp_conn_t *conn)
{
    if (conn != NULL && conn->fd >= 0) {
        close(conn->fd);
        conn->fd = -1;
    }
}

uint32_t tcp_port_now_ms(void)
{
    struct timespec ts;

    (void)clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint32_t)((uint64_t)ts.tv_sec * 1000U + (uint64_t)ts.tv_nsec / 1000000U);
}
