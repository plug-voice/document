/* ログ出力。レベルが下限より低いメッセージは出力しない。 */
#ifndef LOG_H
#define LOG_H

typedef enum { LOG_DEBUG = 0, LOG_INFO, LOG_WARN, LOG_ERROR } log_level_t;

/* 1行分の文字列を受け取る出力先。既定は標準出力。 */
typedef void (*log_sink_t)(const char *line);

void log_set_level(log_level_t min_level);
void log_set_sink(log_sink_t sink);
void log_write(log_level_t level, const char *fmt, ...);

#endif /* LOG_H */
