CC ?= gcc
CFLAGS ?= -std=c11 -D_POSIX_C_SOURCE=200809L -Wall -Wextra -Werror -Isrc -Itests
BUILD := build

APP_SRCS := src/main.c src/log.c src/modbus_client.c src/tcp_port_posix.c
TESTS := $(patsubst tests/%.c,$(BUILD)/%,$(wildcard tests/test_*.c))

.PHONY: all test clean

all: $(BUILD)/meter-gateway

$(BUILD)/meter-gateway: $(APP_SRCS) | $(BUILD)
	$(CC) $(CFLAGS) -o $@ $(APP_SRCS)

# テストごとに、リンクするソースを指定する
$(BUILD)/test_log: tests/test_log.c src/log.c | $(BUILD)
	$(CC) $(CFLAGS) -o $@ $^

$(BUILD)/test_modbus_frame: tests/test_modbus_frame.c tests/tcp_port_stub.c src/modbus_client.c | $(BUILD)
	$(CC) $(CFLAGS) -o $@ $^

$(BUILD)/test_modbus_client: tests/test_modbus_client.c tests/tcp_port_stub.c src/modbus_client.c | $(BUILD)
	$(CC) $(CFLAGS) -o $@ $^

test: $(TESTS)
	@for t in $(TESTS); do echo "== $$t"; $$t || exit 1; done

$(BUILD):
	mkdir -p $(BUILD)

clean:
	rm -rf $(BUILD)
