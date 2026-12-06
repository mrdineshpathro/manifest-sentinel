# Makefile for the C core of Android Manifest Analyzer.
# Builds:
#   build/libams_core.so  - shared library used by Python (ctypes)
#   build/ams_c             - CLI front end (banner, model, tokenize, hash)
#   build/test_ams_c        - native unit tests
#
# Only requires gcc + nasm (see install.sh).

CC      ?= cc
NASM    ?= nasm
CFLAGS  ?= -O2 -g -Wall -Wextra -Wpedantic -std=c11 -fPIC
CPPFLAGS?= -Iinclude
LDFLAGS ?=

BUILD_DIR ?= build
OBJ_DIR   := $(BUILD_DIR)/obj
LIB       := $(BUILD_DIR)/libams_core.so
CLI       := $(BUILD_DIR)/ams_c
TEST_BIN  := $(BUILD_DIR)/test_ams_c

C_SRCS := src/ams_mem.c src/ams_banner.c src/ams_json.c \
          src/ams_tokenizer.c src/ams_model.c
C_OBJS := $(patsubst src/%.c,$(OBJ_DIR)/%.o,$(C_SRCS))
ASM_OBJ := $(OBJ_DIR)/fnv1a.o

.PHONY: all lib cli test clean

all: lib cli

$(OBJ_DIR):
	@mkdir -p $(OBJ_DIR)

$(OBJ_DIR)/%.o: src/%.c include/ams_core.h src/ams_internal.h | $(OBJ_DIR)
	$(CC) $(CPPFLAGS) $(CFLAGS) -c $< -o $@

$(ASM_OBJ): asm/fnv1a.asm | $(OBJ_DIR)
	$(NASM) -f elf64 -O2 $< -o $@

lib: $(LIB)

$(LIB): $(C_OBJS) $(ASM_OBJ)
	$(CC) -shared -o $@ $(C_OBJS) $(ASM_OBJ) $(LDFLAGS)

cli: $(CLI)

$(CLI): cli/ams_cli.c $(LIB)
	$(CC) $(CPPFLAGS) $(CFLAGS) cli/ams_cli.c -o $@ -L$(BUILD_DIR) \
	    -lams_core -Wl,-rpath,'$$ORIGIN'

test: $(TEST_BIN)
	$(TEST_BIN)

$(TEST_BIN): tests/test_ams_c.c $(LIB)
	$(CC) $(CPPFLAGS) $(CFLAGS) tests/test_ams_c.c -o $@ \
	    -L$(BUILD_DIR) -lams_core -Wl,-rpath,'$$ORIGIN'

clean:
	rm -rf $(BUILD_DIR)/obj $(LIB) $(CLI) $(TEST_BIN)
