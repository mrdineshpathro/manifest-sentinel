// test_rule_engine.cpp - unit tests for the C++ rule engine.
//
// Build & run: make -C cpp test
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

#include "json_min.hpp"
#include "rule.hpp"

namespace {

int g_checks = 0;
int g_failures = 0;

#define CHECK(cond)                                                          \
  do {                                                                       \
    ++g_checks;                                                              \
    if (!(cond)) {                                                           \
      std::fprintf(stderr, "FAIL %s:%d: %s\n", __FILE__, __LINE__, #cond);   \
      ++g_failures;                                                          \
    }                                                                        \
  } while (0)

#define CHECK_EQ(a, b)                                                       \
  do {                                                                       \
    ++g_checks;                                                              \
    const auto a_ = (a);                                                     \
    const auto b_ = (b);                                                     \
    if (!(a_ == b_)) {                                                       \
      std::fprintf(stderr, "FAIL %s:%d: %s != %s\n", __FILE__, __LINE__, #a, \
                   #b);                                                      \
      ++g_failures;                                                          \
    }                                                                        \
  } while (0)

const char* kModel = R"JSON({
  "package": "com.example.vuln",
  "version_code": "7",
  "uses_sdk": {"min": "19", "target": "28"},
  "application": {"attributes": {"debuggable": "true", "allowBackup": "true",
                                 "usesCleartextTraffic": "true"},
                  "raw_attributes": {}},
  "uses_permissions": [
    {"name": "android.permission.SEND_SMS", "element": "uses-permission"},
    {"name": "android.permission.CAMERA", "element": "uses-permission"}
  ],
  "permissions": [
    {"name": "com.example.vuln.CUSTOM", "protection_level": "normal"},
    {"name": "com.example.vuln.SIG", "protection_level": "signature"}
  ],
  "components": [
    {"kind": "activity", "name": "com.example.vuln.MainActivity",
     "attributes": {"exported": "true"},
     "raw_attributes": {},
     "intent_filters": [{"actions": ["android.intent.action.VIEW"],
                         "categories": [], "data": []}]},
    {"kind": "service", "name": "com.example.vuln.SyncService",
     "attributes": {"exported": "true", "permission": "com.example.vuln.SIG"},
     "raw_attributes": {},
     "intent_filters": []},
    {"kind": "provider", "name": "com.example.vuln.DataProvider",
     "attributes": {"exported": "true", "grantUriPermissions": "true",
                    "authorities": "com.example.vuln.data"},
     "raw_attributes": {}, "intent_filters": []},
    {"kind": "receiver", "name": "com.example.vuln.Receiver",
     "attributes": {}, "raw_attributes": {},
     "intent_filters": [{"actions": ["android.intent.action.BOOT_COMPLETED"],
                         "categories": [], "data": []}]}
  ],
  "tokenizer": "test"
})JSON";

const char* kRules = R"JSON({
  "rules": [
    {"id": "AMS-DEBUGGABLE", "type": "boolean", "title": "debuggable",
     "severity": "Critical", "cwe": "CWE-489",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "debuggable", "expected": "true"}},
    {"id": "AMS-ALLOW-BACKUP", "type": "boolean", "title": "backup",
     "severity": "Medium", "cwe": "CWE-312",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "allowBackup", "expected": "true",
                "check_missing": true, "missing_is_vulnerable": true}},
    {"id": "AMS-CLEARTEXT-TRAFFIC", "type": "boolean", "title": "cleartext",
     "severity": "High", "cwe": "CWE-319",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "usesCleartextTraffic", "expected": "true"}},
    {"id": "AMS-MIN-SDK", "type": "integer", "title": "minsdk",
     "severity": "Medium", "cwe": "CWE-1104",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "minSdkVersion", "threshold": 24}},
    {"id": "AMS-EXPORTED-COMPONENT", "type": "exported_component",
     "title": "exported", "severity": "High", "cwe": "CWE-926",
     "description": "d", "recommendation": "r",
     "params": {"kinds": ["activity", "service", "receiver"]}},
    {"id": "AMS-PROVIDER-EXPOSURE", "type": "provider", "title": "provider",
     "severity": "High", "cwe": "CWE-284",
     "description": "d", "recommendation": "r", "params": {}},
    {"id": "AMS-CUSTOM-PERMISSION-NORMAL", "type": "custom_permission",
     "title": "permission", "severity": "Medium", "cwe": "CWE-732",
     "description": "d", "recommendation": "r", "params": {}},
    {"id": "AMS-IMPLICIT-INTENT", "type": "implicit_intent", "title": "intent",
     "severity": "Medium", "cwe": "CWE-927",
     "description": "d", "recommendation": "r",
     "params": {"exported_only": true}},
    {"id": "AMS-DANGEROUS-PERMISSION", "type": "dangerous_permission",
     "title": "dangerous", "severity": "Low", "cwe": "CWE-250",
     "description": "d", "recommendation": "r",
     "params": {"low_at": 10, "medium_at": 30, "high_at": 60,
                "risk": {"android.permission.SEND_SMS": 40,
                         "android.permission.CAMERA": 30}}},
    {"id": "AMS-NETWORK-SECURITY-CONFIG", "type": "network_security_config",
     "title": "nsc", "severity": "Low", "cwe": "CWE-1188",
     "description": "d", "recommendation": "r", "params": {}}
  ]
})JSON";

std::vector<ams::Finding> run(const std::string& model_json,
                              const std::string& rules_json,
                              const ams::RuleConfig& config,
                              std::vector<std::string>* warnings = nullptr) {
  std::vector<std::string> local_warnings;
  auto rules = ams::RuleFactory::load(rules_json, local_warnings);
  ams::ManifestModel model = ams::ModelParser::parse(model_json);
  std::vector<ams::Rule*> raw;
  for (auto& rule : rules) {
    raw.push_back(rule.get());
  }
  ams::RuleResult result = ams::analyze(model, raw, config);
  if (warnings) {
    *warnings = local_warnings;
  }
  return result.findings;
}

const ams::Finding* find_rule(const std::vector<ams::Finding>& findings,
                              const std::string& rule_id) {
  for (const auto& finding : findings) {
    if (finding.rule_id == rule_id) {
      return &finding;
    }
  }
  return nullptr;
}

int count_rule(const std::vector<ams::Finding>& findings,
               const std::string& rule_id) {
  int n = 0;
  for (const auto& finding : findings) {
    if (finding.rule_id == rule_id) {
      ++n;
    }
  }
  return n;
}

void test_json_parser() {
  auto v = ams::JsonParser::parse(R"({"a": [1, 2, "x\n"], "b": true, "c": null})");
  CHECK(v->is_object());
  CHECK_EQ(v->object.size(), 3u);
  CHECK_EQ((*v->find("a"))->array.size(), 3u);
  CHECK_EQ((*v->find("a"))->array[2]->text, "x\n");
  CHECK((*v->find("b"))->boolean);
  CHECK((*v->find("c"))->is_null());

  bool threw = false;
  try {
    ams::JsonParser::parse("{\"a\": }");
  } catch (const ams::JsonError&) {
    threw = true;
  }
  CHECK(threw);

  threw = false;
  try {
    ams::JsonParser::parse("{\"a\": 1} trailing");
  } catch (const ams::JsonError&) {
    threw = true;
  }
  CHECK(threw);
}

void test_model_parser() {
  ams::ManifestModel model = ams::ModelParser::parse(kModel);
  CHECK_EQ(model.package, std::string("com.example.vuln"));
  CHECK_EQ(model.version_code, std::string("7"));
  CHECK(model.min_sdk.has_value());
  CHECK_EQ(*model.min_sdk, std::string("19"));
  CHECK(model.has_application);
  CHECK_EQ(model.components.size(), 4u);
  CHECK_EQ(model.uses_permissions.size(), 2u);
  CHECK_EQ(model.permissions.size(), 2u);
  const ams::Component* activity = model.find_component("com.example.vuln.MainActivity");
  CHECK(activity != nullptr);
  CHECK_EQ(activity->intent_filters.size(), 1u);
  CHECK_EQ(activity->intent_filters[0].actions[0],
           std::string("android.intent.action.VIEW"));
}

void test_default_rules() {
  ams::RuleConfig config;
  config.min_sdk_threshold = 24;
  auto findings = run(kModel, kRules, config);
  // debuggable + allowBackup + cleartext + minSdk
  CHECK(find_rule(findings, "AMS-DEBUGGABLE") != nullptr);
  CHECK(find_rule(findings, "AMS-ALLOW-BACKUP") != nullptr);
  CHECK(find_rule(findings, "AMS-CLEARTEXT-TRAFFIC") != nullptr);
  CHECK(find_rule(findings, "AMS-MIN-SDK") != nullptr);
  // activity without permission + receiver (implicit export)
  CHECK_EQ(count_rule(findings, "AMS-EXPORTED-COMPONENT"), 2);
  // service is exported but guarded -> no finding for it
  const ams::Finding* exported = find_rule(findings, "AMS-EXPORTED-COMPONENT");
  CHECK(exported != nullptr && exported->severity == "High");
  // provider: open + grants
  CHECK(find_rule(findings, "AMS-PROVIDER-EXPOSURE") != nullptr);
  // custom permission normal + component guarded by it (none here)
  CHECK_EQ(count_rule(findings, "AMS-CUSTOM-PERMISSION-NORMAL"), 1);
  // implicit intent on activity and receiver (BOOT_COMPLETED has no data)
  CHECK(find_rule(findings, "AMS-IMPLICIT-INTENT") != nullptr);
  // dangerous permissions
  CHECK_EQ(count_rule(findings, "AMS-DANGEROUS-PERMISSION"), 2);
  // network security config missing
  CHECK(find_rule(findings, "AMS-NETWORK-SECURITY-CONFIG") != nullptr);
  // findings are sorted by severity
  CHECK(findings.front().weight() >= findings.back().weight());
}

void test_min_sdk_threshold_override() {
  ams::RuleConfig config;
  config.min_sdk_threshold = 21;
  auto findings = run(kModel, kRules, config);
  CHECK(find_rule(findings, "AMS-MIN-SDK") != nullptr);
  config.min_sdk_threshold = 19;
  findings = run(kModel, kRules, config);
  CHECK_EQ(count_rule(findings, "AMS-MIN-SDK"), 0);
  config.min_sdk_threshold = 30;
  findings = run(kModel, kRules, config);
  CHECK_EQ(count_rule(findings, "AMS-MIN-SDK"), 1);
}

void test_clean_manifest() {
  const char* clean = R"JSON({
    "package": "com.example.safe",
    "uses_sdk": {"min": "26", "target": "34"},
    "application": {"attributes": {"allowBackup": "false",
                                   "networkSecurityConfig": "@xml/nsc"},
                    "raw_attributes": {}},
    "uses_permissions": [],
    "permissions": [],
    "components": [
      {"kind": "activity", "name": "a.Main", "attributes": {"exported": "false"},
       "raw_attributes": {}, "intent_filters": []}
    ]
  })JSON";
  ams::RuleConfig config;
  auto findings = run(clean, kRules, config);
  CHECK_EQ(findings.size(), 0u);
}

void test_missing_allow_backup() {
  const char* partial = R"JSON({
    "package": "com.example.partial",
    "uses_sdk": {"min": "30", "target": "34"},
    "application": {"attributes": {}, "raw_attributes": {}},
    "components": []
  })JSON";
  ams::RuleConfig config;
  auto findings = run(partial, kRules, config);
  // allowBackup absent -> flagged via check_missing/default-true
  const ams::Finding* backup = find_rule(findings, "AMS-ALLOW-BACKUP");
  CHECK(backup != nullptr);
  CHECK(backup != nullptr && backup->evidence.find("absent") != std::string::npos);
}

void test_rule_pack_validation() {
  std::vector<std::string> warnings;
  auto rules = ams::RuleFactory::load(kRules, warnings);
  CHECK_EQ(rules.size(), 10u);
  CHECK(warnings.empty());
  for (const auto& rule : rules) {
    CHECK(!rule->id().empty());
    CHECK(!rule->severity().empty());
    CHECK(!rule->cwe().empty());
  }

  // unknown rule type -> warning, no crash
  std::vector<std::string> warnings2;
  auto rules2 = ams::RuleFactory::load(
      R"({"rules":[{"id":"X","type":"not-a-rule","severity":"Low"}]})",
      warnings2);
  CHECK_EQ(rules2.size(), 0u);
  CHECK_EQ(warnings2.size(), 1u);

  // duplicate ids are dropped
  std::vector<std::string> warnings3;
  auto rules3 = ams::RuleFactory::load(
      R"({"rules":[{"id":"D","type":"network_security_config","severity":"Low"},
                    {"id":"D","type":"network_security_config","severity":"Low"}]})",
      warnings3);
  CHECK_EQ(rules3.size(), 1u);
  CHECK_EQ(warnings3.size(), 1u);

  // invalid JSON throws
  bool threw = false;
  std::vector<std::string> warnings4;
  try {
    ams::RuleFactory::load("{not json", warnings4);
  } catch (const std::exception&) {
    threw = true;
  }
  CHECK(threw);
}

void test_finding_json() {
  ams::Finding f;
  f.rule_id = "X";
  f.title = "quote \" and \\ slash";
  f.severity = "High";
  f.description = "line\nbreak";
  f.cwe = "CWE-1";
  std::string json = f.to_json();
  CHECK(json.find("\\\"") != std::string::npos);
  CHECK(json.find("\\n") != std::string::npos);
  auto parsed = ams::JsonParser::parse(json);
  CHECK_EQ((*parsed->find("severity"))->text, std::string("High"));
  CHECK_EQ((*parsed->find("title"))->text, f.title);
}

void test_provider_critical() {
  ams::RuleConfig config;
  auto findings = run(kModel, kRules, config);
  const ams::Finding* provider = find_rule(findings, "AMS-PROVIDER-EXPOSURE");
  CHECK(provider != nullptr && provider->severity == "Critical");
}

void test_dangerous_permission_severity() {
  ams::RuleConfig config;
  auto findings = run(kModel, kRules, config);
  int sms_seen = 0;
  for (const auto& finding : findings) {
    if (finding.rule_id != "AMS-DANGEROUS-PERMISSION") {
      continue;
    }
    if (finding.subject == "android.permission.SEND_SMS") {
      // risk 40 -> >= high_at(60)? no; >= medium_at(30) -> Medium
      CHECK(finding.severity == "Medium");
      ++sms_seen;
    }
  }
  CHECK_EQ(sms_seen, 1);
}

}  // namespace

int main() {
  test_json_parser();
  test_model_parser();
  test_default_rules();
  test_min_sdk_threshold_override();
  test_clean_manifest();
  test_missing_allow_backup();
  test_rule_pack_validation();
  test_finding_json();
  test_provider_critical();
  test_dangerous_permission_severity();
  if (g_failures != 0) {
    std::fprintf(stderr, "%d/%d checks failed\n", g_failures, g_checks);
    return 1;
  }
  std::printf("test_rule_engine: %d checks passed\n", g_checks);
  return 0;
}
