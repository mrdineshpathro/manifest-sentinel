// json_min.hpp - a small, dependency free JSON reader used for the three
// documents the C++ engine consumes: the normalized manifest model, the
// rule pack and the optional CLI summary.
//
// It is a *reader only* (no writer; writers live in the callers) with full
// support for objects, arrays, strings with escapes, numbers, booleans and
// null.  Duplicate keys keep the last value, matching Android's parser.
#ifndef AMS_JSON_MIN_HPP
#define AMS_JSON_MIN_HPP

#include <cstddef>
#include <cstdio>
#include <map>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

namespace ams {

class JsonError : public std::runtime_error {
 public:
  explicit JsonError(const std::string& what) : std::runtime_error(what) {}
};

class JsonValue;
using JsonPtr = std::shared_ptr<JsonValue>;

class JsonValue {
 public:
  enum class Type { Null, Bool, Number, String, Array, Object };

  Type type = Type::Null;
  bool boolean = false;
  double number = 0.0;
  std::string text;
  std::vector<JsonPtr> array;
  std::map<std::string, JsonPtr> object;

  bool is_null() const { return type == Type::Null; }
  bool is_string() const { return type == Type::String; }
  bool is_bool() const { return type == Type::Bool; }
  bool is_number() const { return type == Type::Number; }
  bool is_array() const { return type == Type::Array; }
  bool is_object() const { return type == Type::Object; }

  const JsonPtr* find(const std::string& key) const {
    if (type != Type::Object) {
      return nullptr;
    }
    auto it = object.find(key);
    return it == object.end() ? nullptr : &it->second;
  }

  std::string to_json_like() const {
    if (type == Type::Null) return "null";
    if (type == Type::Bool) return boolean ? "true" : "false";
    if (type == Type::Number) {
      char buf[64];
      std::snprintf(buf, sizeof(buf), "%g", number);
      return buf;
    }
    if (type == Type::String) {
      std::string out = "\"";
      for (char c : text) {
        if (c == '"' || c == '\\') {
          out.push_back('\\');
          out.push_back(c);
        } else if (c == '\n') {
          out += "\\n";
        } else {
          out.push_back(c);
        }
      }
      out += "\"";
      return out;
    }
    if (type == Type::Array) {
      std::string out = "[";
      for (size_t i = 0; i < array.size(); ++i) {
        if (i) out += ",";
        out += array[i]->to_json_like();
      }
      return out + "]";
    }
    std::string out = "{";
    bool first = true;
    for (const auto& [k, v] : object) {
      if (!first) out += ",";
      first = false;
      out += "\"" + k + "\":" + v->to_json_like();
    }
    return out + "}";
  }

  std::string as_string(const std::string& fallback = "") const {
    if (type == Type::String) {
      return text;
    }
    if (type == Type::Number) {
      return std::to_string(number);
    }
    if (type == Type::Bool) {
      return boolean ? "true" : "false";
    }
    return fallback;
  }

  int as_int(int fallback = 0) const {
    if (type == Type::Number) {
      return static_cast<int>(number);
    }
    if (type == Type::String) {
      try {
        return std::stoi(text);
      } catch (const std::exception&) {
        return fallback;
      }
    }
    return fallback;
  }
};

class JsonParser {
 public:
  static JsonPtr parse(const std::string& input) {
    JsonParser parser(input);
    JsonPtr value = parser.parse_value();
    parser.skip_ws();
    if (parser.pos_ != input.size()) {
      throw JsonError("trailing data at offset " + std::to_string(parser.pos_));
    }
    return value;
  }

 private:
  explicit JsonParser(const std::string& input) : in_(input) {}

  void skip_ws() {
    while (pos_ < in_.size()) {
      char c = in_[pos_];
      if (c == ' ' || c == '\t' || c == '\n' || c == '\r') {
        ++pos_;
      } else {
        break;
      }
    }
  }

  char peek() {
    if (pos_ >= in_.size()) {
      throw JsonError("unexpected end of input");
    }
    return in_[pos_];
  }

  void expect(char c) {
    if (pos_ >= in_.size() || in_[pos_] != c) {
      throw JsonError(std::string("expected '") + c + "' at offset " +
                      std::to_string(pos_));
    }
    ++pos_;
  }

  JsonPtr parse_value() {
    skip_ws();
    char c = peek();
    switch (c) {
      case '{':
        return parse_object();
      case '[':
        return parse_array();
      case '"':
        return parse_string();
      case 't':
      case 'f':
        return parse_bool();
      case 'n':
        return parse_null();
      default:
        return parse_number();
    }
  }

  JsonPtr make(JsonValue::Type type) {
    auto v = std::make_shared<JsonValue>();
    v->type = type;
    return v;
  }

  JsonPtr parse_object() {
    expect('{');
    auto v = make(JsonValue::Type::Object);
    skip_ws();
    if (pos_ < in_.size() && in_[pos_] == '}') {
      ++pos_;
      return v;
    }
    for (;;) {
      skip_ws();
      if (peek() != '"') {
        throw JsonError("expected object key at offset " + std::to_string(pos_));
      }
      JsonPtr key = parse_string();
      skip_ws();
      expect(':');
      JsonPtr val = parse_value();
      v->object[key->text] = val;
      skip_ws();
      char c = peek();
      if (c == ',') {
        ++pos_;
        continue;
      }
      if (c == '}') {
        ++pos_;
        return v;
      }
      throw JsonError("expected ',' or '}' at offset " + std::to_string(pos_));
    }
  }

  JsonPtr parse_array() {
    expect('[');
    auto v = make(JsonValue::Type::Array);
    skip_ws();
    if (pos_ < in_.size() && in_[pos_] == ']') {
      ++pos_;
      return v;
    }
    for (;;) {
      v->array.push_back(parse_value());
      skip_ws();
      char c = peek();
      if (c == ',') {
        ++pos_;
        continue;
      }
      if (c == ']') {
        ++pos_;
        return v;
      }
      throw JsonError("expected ',' or ']' at offset " + std::to_string(pos_));
    }
  }

  JsonPtr parse_string() {
    expect('"');
    std::string out;
    while (pos_ < in_.size()) {
      unsigned char c = static_cast<unsigned char>(in_[pos_++]);
      if (c == '"') {
        auto v = make(JsonValue::Type::String);
        v->text = std::move(out);
        return v;
      }
      if (c == '\\') {
        if (pos_ >= in_.size()) {
          throw JsonError("bad escape");
        }
        char e = in_[pos_++];
        switch (e) {
          case '"': out.push_back('"'); break;
          case '\\': out.push_back('\\'); break;
          case '/': out.push_back('/'); break;
          case 'b': out.push_back('\b'); break;
          case 'f': out.push_back('\f'); break;
          case 'n': out.push_back('\n'); break;
          case 'r': out.push_back('\r'); break;
          case 't': out.push_back('\t'); break;
          case 'u': {
            if (pos_ + 4 > in_.size()) {
              throw JsonError("truncated \\u escape");
            }
            unsigned code = 0;
            for (int i = 0; i < 4; ++i) {
              char h = in_[pos_++];
              code <<= 4;
              if (h >= '0' && h <= '9') code |= static_cast<unsigned>(h - '0');
              else if (h >= 'a' && h <= 'f') code |= static_cast<unsigned>(h - 'a' + 10);
              else if (h >= 'A' && h <= 'F') code |= static_cast<unsigned>(h - 'A' + 10);
              else throw JsonError("bad \\u escape");
            }
            append_utf8(out, code);
            break;
          }
          default:
            throw JsonError("unknown escape");
        }
      } else if (c < 0x20) {
        throw JsonError("control character in string");
      } else {
        out.push_back(static_cast<char>(c));
      }
    }
    throw JsonError("unterminated string");
  }

  static void append_utf8(std::string& out, unsigned cp) {
    if (cp < 0x80) {
      out.push_back(static_cast<char>(cp));
    } else if (cp < 0x800) {
      out.push_back(static_cast<char>(0xC0 | (cp >> 6)));
      out.push_back(static_cast<char>(0x80 | (cp & 0x3F)));
    } else {
      out.push_back(static_cast<char>(0xE0 | (cp >> 12)));
      out.push_back(static_cast<char>(0x80 | ((cp >> 6) & 0x3F)));
      out.push_back(static_cast<char>(0x80 | (cp & 0x3F)));
    }
  }

  JsonPtr parse_number() {
    size_t start = pos_;
    if (pos_ < in_.size() && (in_[pos_] == '-' || in_[pos_] == '+')) {
      ++pos_;
    }
    while (pos_ < in_.size()) {
      char c = in_[pos_];
      if ((c >= '0' && c <= '9') || c == '.' || c == 'e' || c == 'E' ||
          c == '+' || c == '-') {
        ++pos_;
      } else {
        break;
      }
    }
    if (start == pos_) {
      throw JsonError("invalid value at offset " + std::to_string(pos_));
    }
    auto v = make(JsonValue::Type::Number);
    try {
      v->number = std::stod(in_.substr(start, pos_ - start));
    } catch (const std::exception&) {
      throw JsonError("invalid number at offset " + std::to_string(start));
    }
    return v;
  }

  JsonPtr parse_bool() {
    if (in_.compare(pos_, 4, "true") == 0) {
      pos_ += 4;
      auto v = make(JsonValue::Type::Bool);
      v->boolean = true;
      return v;
    }
    if (in_.compare(pos_, 5, "false") == 0) {
      pos_ += 5;
      return make(JsonValue::Type::Bool);
    }
    throw JsonError("invalid literal at offset " + std::to_string(pos_));
  }

  JsonPtr parse_null() {
    if (in_.compare(pos_, 4, "null") == 0) {
      pos_ += 4;
      return make(JsonValue::Type::Null);
    }
    throw JsonError("invalid literal at offset " + std::to_string(pos_));
  }

  const std::string& in_;
  size_t pos_ = 0;
};

}  // namespace ams

#endif  // AMS_JSON_MIN_HPP
