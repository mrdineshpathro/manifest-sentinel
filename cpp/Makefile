# Makefile for the C++ rule engine.  Run from this directory (make -C cpp).
CXX      ?= c++
CXXFLAGS ?= -O2 -g -Wall -Wextra -Wpedantic -std=c++17
CPPFLAGS ?= -Iinclude -Isrc -I.
BUILD_DIR ?= ../build

ENGINE_SRCS := src/model.cpp src/rules.cpp src/engine.cpp
ENGINE_OBJS := $(patsubst src/%.cpp,$(BUILD_DIR)/obj/cpp/%.o,$(ENGINE_SRCS))

.PHONY: all test clean

all: $(BUILD_DIR)/rule_engine

$(BUILD_DIR)/obj/cpp:
	@mkdir -p $@

$(BUILD_DIR)/obj/cpp/%.o: src/%.cpp include/rule.hpp src/json_min.hpp | $(BUILD_DIR)/obj/cpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) -c $< -o $@

$(BUILD_DIR)/rule_engine: $(ENGINE_OBJS) cli/rule_engine.cpp include/rule.hpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) cli/rule_engine.cpp $(ENGINE_OBJS) -o $@

test: $(BUILD_DIR)/test_rule_engine
	$(BUILD_DIR)/test_rule_engine

$(BUILD_DIR)/test_rule_engine: tests/test_rule_engine.cpp $(ENGINE_OBJS) include/rule.hpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) tests/test_rule_engine.cpp $(ENGINE_OBJS) -o $@

clean:
	rm -rf $(BUILD_DIR)/obj/cpp $(BUILD_DIR)/rule_engine $(BUILD_DIR)/test_rule_engine
