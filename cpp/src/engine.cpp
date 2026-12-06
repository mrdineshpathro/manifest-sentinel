// engine.cpp - rule loading (rules.json), serialisation and the public API.
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <fstream>
#include <set>
#include <sstream>

#include "json_min.hpp"
#include "rule.hpp"

namespace ams {

std::string json_escape(const std::string& input);

std::string json_quote(const std::string& input) {
  return "\"" + json_escape(input) + "\"";
}

std::string json_escape(const std::string& input) {
  std::string out;
  out.reserve(input.size() + 8);
  for (unsigned char c : input) {
    switch (c) {
      case '"': out += "\\\""; break;
      case '\\': out += "\\\\"; break;
      case '\n': out += "\\n"; break;
      case '\r': out += "\\r"; break;
      case '\t': out += "\\t"; break;
      default:
        if (c < 0x20) {
          char tmp[8];
          std::snprintf(tmp, sizeof(tmp), "\\u%04x", c);
          out += tmp;
        } else {
          out.push_back(static_cast<char>(c));
        }
    }
  }
  return out;
}

int Finding::weight() const {
  if (severity == "Critical") return 5;
  if (severity == "High") return 4;
  if (severity == "Medium") return 3;
  if (severity == "Low") return 2;
  return 1;
}

std::string Finding::to_json() const {
  std::ostringstream os;
  os << "{\"rule_id\":" << json_quote(rule_id)
     << ",\"title\":" << json_quote(title)
     << ",\"severity\":" << json_quote(severity)
     << ",\"description\":" << json_quote(description)
     << ",\"recommendation\":" << json_quote(recommendation)
     << ",\"cwe\":" << json_quote(cwe)
     << ",\"subject\":" << json_quote(subject)
     << ",\"evidence\":" << json_quote(evidence)
     << ",\"reference\":" << json_quote(reference)
     << ",\"location\":" << json_quote(location)
     << ",\"weight\":" << weight() << "}";
  return os.str();
}

namespace {

std::string str_or(const JsonPtr& obj, const std::string& key,
                   const std::string& fallback) {
  if (!obj || !obj->is_object()) {
    return fallback;
  }
  const JsonPtr* value = obj->find(key);
  if (!value || !*value) {
    return fallback;
  }
  return (*value)->as_string(fallback);
}

bool bool_or(const JsonPtr& obj, const std::string& key, bool fallback) {
  if (!obj || !obj->is_object()) {
    return fallback;
  }
  const JsonPtr* value = obj->find(key);
  if (!value || !*value) {
    return fallback;
  }
  if ((*value)->is_bool()) {
    return (*value)->boolean;
  }
  if ((*value)->is_string()) {
    return (*value)->text == "true";
  }
  return fallback;
}

int int_or(const JsonPtr& obj, const std::string& key, int fallback) {
  if (!obj || !obj->is_object()) {
    return fallback;
  }
  const JsonPtr* value = obj->find(key);
  if (!value || !*value) {
    return fallback;
  }
  return (*value)->as_int(fallback);
}

std::string spec_get(const Json& spec, const std::string& key,
                     const std::string& fallback) {
  auto it = spec.find(key);
  return it == spec.end() ? fallback : it->second;
}

std::unique_ptr<Rule> build(const Json& spec, std::vector<std::string>& warnings) {
  const std::string type = spec_get(spec, "type", "");
  const std::string id = spec_get(spec, "id", "");
  const std::string severity = spec_get(spec, "severity", "Medium");
  const std::string title = spec_get(spec, "title", id);
  const std::string cwe = spec_get(spec, "cwe", "");
  const std::string description = spec_get(spec, "description", "");
  const std::string recommendation = spec_get(spec, "recommendation", "");
  const std::string reference = spec_get(spec, "reference", "");
  if (id.empty()) {
    throw std::runtime_error("rule without id");
  }
  auto params = JsonParser::parse(spec_get(spec, "params", "{}"));
  std::unique_ptr<Rule> rule;
  if (type == "boolean") {
    rule = std::make_unique<BooleanRule>(
        id, severity, cwe, description, recommendation,
        str_or(params, "attribute", ""), str_or(params, "expected", "true"),
        bool_or(params, "check_missing", false),
        bool_or(params, "missing_is_vulnerable", false),
        str_or(params, "scope", "application"));
  } else if (type == "integer") {
    rule = std::make_unique<IntegerRule>(id, severity, cwe, description,
                                         recommendation,
                                         str_or(params, "attribute", ""),
                                         int_or(params, "threshold", 24));
  } else if (type == "exported_component") {
    std::vector<std::string> kinds;
    if (const JsonPtr* k = params->find("kinds")) {
      if ((*k)->is_array()) {
        for (const auto& item : (*k)->array) {
          if (item->is_string()) {
            kinds.push_back(item->text);
          }
        }
      }
    }
    rule = std::make_unique<ExportedComponentRule>(kinds);
  } else if (type == "provider") {
    rule = std::make_unique<ProviderRule>();
  } else if (type == "custom_permission") {
    rule = std::make_unique<CustomPermissionRule>();
  } else if (type == "implicit_intent") {
    rule = std::make_unique<ImplicitIntentRule>(
        bool_or(params, "exported_only", true));
  } else if (type == "dangerous_permission") {
    std::map<std::string, int> risk;
    if (const JsonPtr* r = params->find("risk")) {
      if ((*r)->is_object()) {
        for (const auto& [name, score] : (*r)->object) {
          risk[name] = score->as_int(0);
        }
      }
    }
    rule = std::make_unique<DangerousPermissionRule>(
        risk, int_or(params, "low_at", 10), int_or(params, "medium_at", 30),
        int_or(params, "high_at", 60));
  } else if (type == "network_security_config") {
    rule = std::make_unique<NetworkSecurityConfigRule>();
  } else {
    warnings.push_back("unknown rule type '" + type + "' for rule " + id);
  }
  if (rule) {
    rule->override_title(title);
    rule->override_reference(reference);
  }
  return rule;
}

}  // namespace

std::unique_ptr<Rule> RuleFactory::create(const Json& spec,
                                         std::vector<std::string>& warnings) {
  return build(spec, warnings);
}

std::vector<std::unique_ptr<Rule>> RuleFactory::load(
    const std::string& json_text, std::vector<std::string>& warnings) {
  std::vector<std::unique_ptr<Rule>> rules;
  JsonPtr root = JsonParser::parse(json_text);
  if (!root || !root->is_object()) {
    throw JsonError("rule pack is not a JSON object");
  }
  const JsonPtr* list = root->find("rules");
  if (!list || !(*list)->is_array()) {
    throw JsonError("rule pack has no 'rules' array");
  }
  std::set<std::string> seen;
  for (const auto& item : (*list)->array) {
    if (!item || !item->is_object()) {
      warnings.push_back("rule entry is not an object, skipped");
      continue;
    }
    // convert the generic JsonValue object back into the flat Json map
    Json spec;
    for (const auto& [key, value] : item->object) {
      if (!value) {
        continue;
      }
      if (value->is_string()) {
        spec[key] = value->text;
      } else if (value->is_bool()) {
        spec[key] = value->boolean ? "true" : "false";
      } else if (value->is_number()) {
        spec[key] = std::to_string(static_cast<long long>(value->number));
      } else {
        // nested structures are re-serialised for the parameter parser
        spec[key] = value->to_json_like();
      }
    }
    auto rule = build(spec, warnings);
    if (!rule) {
      continue;
    }
    if (seen.count(rule->id()) > 0) {
      warnings.push_back("duplicate rule id '" + rule->id() + "' skipped");
      continue;
    }
    seen.insert(rule->id());
    rules.push_back(std::move(rule));
  }
  return rules;
}

std::vector<std::unique_ptr<Rule>> RuleFactory::load_file(
    const std::string& path, std::vector<std::string>& warnings) {
  std::ifstream in(path);
  if (!in) {
    throw std::runtime_error("cannot open rule pack: " + path);
  }
  std::ostringstream os;
  os << in.rdbuf();
  return load(os.str(), warnings);
}

RuleResult analyze(const ManifestModel& model, const std::vector<Rule*>& rules,
                   const RuleConfig& config) {
  RuleResult result;
  for (const Rule* rule : rules) {
    if (!rule) {
      continue;
    }
    for (auto& finding : rule->evaluate(model, config)) {
      if (!config.report_info && finding.severity == "Info") {
        continue;
      }
      result.findings.push_back(std::move(finding));
    }
  }
  std::stable_sort(result.findings.begin(), result.findings.end(),
                   [](const Finding& a, const Finding& b) {
                     if (a.weight() != b.weight()) {
                       return a.weight() > b.weight();
                     }
                     if (a.rule_id != b.rule_id) {
                       return a.rule_id < b.rule_id;
                     }
                     return a.subject < b.subject;
                   });
  return result;
}

std::string results_to_json(const std::vector<Finding>& findings) {
  std::ostringstream os;
  os << "{\"findings\":[";
  for (size_t i = 0; i < findings.size(); ++i) {
    if (i) os << ",";
    os << findings[i].to_json();
  }
  os << "]}";
  return os.str();
}

}  // namespace ams
