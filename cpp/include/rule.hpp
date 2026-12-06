// rule.hpp - rule engine interfaces for Android Manifest Analyzer.
//
// Class hierarchy (see cpp/src/engine.cpp):
//
//   Rule (abstract)
//   ├── AttributeRule       value checks on a single attribute
//   │   ├── BooleanRule     debuggable / allowBackup / cleartext / testOnly
//   │   └── IntegerRule     minSdkVersion threshold
//   └── ComponentRule       exported component / provider / intent checks
//       └── ExportedComponentRule, ProviderRule, CustomPermissionRule
//
// Rules are declared in rules/rules.json and built by RuleFactory.
#ifndef AMS_RULE_HPP
#define AMS_RULE_HPP

#include <map>
#include <memory>
#include <optional>
#include <string>
#include <vector>

namespace ams {

using Json = std::map<std::string, std::string>;
using JsonList = std::vector<Json>;

// ---------------------------------------------------------------------------
// Normalized manifest model (mirrors the JSON produced by the C tokenizer).
// ---------------------------------------------------------------------------
struct AttrMap {
  std::map<std::string, std::string> values;

  bool has(const std::string& key) const { return values.count(key) > 0; }
  std::optional<std::string> get(const std::string& key) const {
    auto it = values.find(key);
    if (it == values.end()) {
      return std::nullopt;
    }
    return it->second;
  }
  std::string get_or(const std::string& key, const std::string& fallback) const {
    auto it = values.find(key);
    return it == values.end() ? fallback : it->second;
  }
};

struct IntentFilter {
  std::vector<std::string> actions;
  std::vector<std::string> categories;
  std::vector<AttrMap> data;
  std::optional<std::string> priority;
  std::optional<std::string> auto_verify;
};

struct Component {
  std::string kind;  // activity | service | receiver | provider
  std::string name;
  AttrMap attributes;
  AttrMap raw_attributes;
  std::vector<IntentFilter> intent_filters;
  std::vector<AttrMap> path_permissions;
  int line = 0;
};

struct UsesPermission {
  std::string name;
  std::string element;
  std::optional<std::string> max_sdk;
};

struct CustomPermission {
  std::string name;
  std::optional<std::string> protection_level;
  int line = 0;
};

struct ManifestModel {
  std::string package;
  std::string version_code;
  std::optional<std::string> min_sdk;
  std::optional<std::string> target_sdk;
  AttrMap application;
  bool has_application = false;
  std::vector<Component> components;
  std::vector<UsesPermission> uses_permissions;
  std::vector<CustomPermission> permissions;
  std::string tokenizer;
  std::string raw_json;

  const Component* find_component(const std::string& name) const;
};

// Minimal JSON reader for the normalized model.
struct ModelParser {
  static ManifestModel parse(const std::string& json);
};

// ---------------------------------------------------------------------------
// Findings
// ---------------------------------------------------------------------------
struct Finding {
  std::string rule_id;
  std::string title;
  std::string severity;  // Critical | High | Medium | Low | Info
  std::string description;
  std::string recommendation;
  std::string cwe;
  std::string subject;
  std::string evidence;
  std::string reference;
  std::string location;
  std::string rule_source;

  std::string to_json() const;
  int weight() const;
};

std::string json_escape(const std::string& input);
std::string json_quote(const std::string& input);

// ---------------------------------------------------------------------------
// Rule configuration and results
// ---------------------------------------------------------------------------
struct RuleConfig {
  int min_sdk_threshold = 24;
  double dangerous_permission_multiplier = 1.0;
  bool report_info = true;
  std::string unknown_rule_policy = "error";  // error | warn | ignore
};

struct RuleResult {
  std::vector<Finding> findings;
  std::vector<std::string> warnings;
};

// ---------------------------------------------------------------------------
// Rule hierarchy
// ---------------------------------------------------------------------------
class Rule {
 public:
  Rule(std::string id, std::string severity, std::string cwe,
       std::string description, std::string recommendation)
      : id_(std::move(id)),
        severity_(std::move(severity)),
        cwe_(std::move(cwe)),
        description_(std::move(description)),
        recommendation_(std::move(recommendation)) {}
  virtual ~Rule() = default;

  virtual std::vector<Finding> evaluate(const ManifestModel& model,
                                        const RuleConfig& config) const = 0;

  const std::string& id() const { return id_; }
  const std::string& severity() const { return severity_; }
  const std::string& cwe() const { return cwe_; }
  const std::string& type() const { return type_; }

  // Optional metadata from rules.json overrides the C++ defaults.
  void override_title(const std::string& title) {
    if (!title.empty()) title_ = title;
  }
  void override_reference(const std::string& reference) {
    if (!reference.empty()) reference_ = reference;
  }

  virtual std::string params_json() const { return "{}"; }

 protected:
  Finding make_finding(const std::string& subject,
                       const std::string& evidence,
                       const std::optional<std::string>& location = std::nullopt,
                       const std::optional<std::string>& severity = std::nullopt)
      const {
    Finding f;
    f.rule_id = id_;
    f.title = title_;
    f.severity = severity.value_or(severity_);
    f.description = description_;
    f.recommendation = recommendation_;
    f.cwe = cwe_;
    f.subject = subject;
    f.evidence = evidence;
    f.reference = reference_;
    f.location = location.value_or("");
    f.rule_source = source_;
    return f;
  }

  std::string id_;
  std::string severity_;
  std::string cwe_;
  std::string description_;
  std::string recommendation_;
  std::string title_;
  std::string reference_;
  std::string source_ = "rules.json";
  std::string type_ = "base";
};

// `android:debuggable="true"`
class BooleanRule : public Rule {
 public:
  BooleanRule(std::string id, std::string severity, std::string cwe,
              std::string description, std::string recommendation,
              std::string attribute, std::string expected,
              bool check_missing_default, bool missing_is_vulnerable,
              std::string scope)
      : Rule(std::move(id), std::move(severity), std::move(cwe),
             std::move(description), std::move(recommendation)),
        attribute_(std::move(attribute)),
        expected_(std::move(expected)),
        check_missing_(check_missing_default),
        missing_is_vulnerable_(missing_is_vulnerable),
        scope_(std::move(scope)) {
    type_ = "boolean";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
  std::string params_json() const override;

 private:
  std::string attribute_;
  std::string expected_;
  bool check_missing_;
  bool missing_is_vulnerable_;
  std::string scope_;
};

class IntegerRule : public Rule {
 public:
  IntegerRule(std::string id, std::string severity, std::string cwe,
              std::string description, std::string recommendation,
              std::string attribute, int threshold)
      : Rule(std::move(id), std::move(severity), std::move(cwe),
             std::move(description), std::move(recommendation)),
        attribute_(std::move(attribute)),
        threshold_(threshold) {
    type_ = "integer";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig& config) const override;
  std::string params_json() const override;

 private:
  std::string attribute_;
  int threshold_;
};

// Exported component without a permission guard.
class ExportedComponentRule : public Rule {
 public:
  explicit ExportedComponentRule(std::vector<std::string> kinds)
      : Rule("AMS-EXPORTED-COMPONENT", "High", "CWE-926",
             "An exported component can be started by any other app installed "
             "on the device, exposing its functionality and any data it "
             "handles.",
             "Set android:exported=\"false\" unless the component must be "
             "reached from outside, or protect it with a signature-level "
             "android:permission."),
        kinds_(std::move(kinds)) {
    type_ = "component";
    title_ = "Exported component without permission guard";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
  std::string params_json() const override;

 private:
  std::vector<std::string> kinds_;
  bool is_vulnerable(const Component& component) const;
};

// Content provider without read/write permissions or with
// grantUriPermissions.
class ProviderRule : public Rule {
 public:
  ProviderRule()
      : Rule("AMS-PROVIDER-EXPOSURE", "High", "CWE-284",
             "The content provider is exported, grants URI permissions or "
             "declares no read/write permission, so other apps may read or "
             "write its data.",
             "Export the provider only when required, set "
             "android:readPermission / android:writePermission to a "
             "signature permission and keep grantUriPermissions limited to "
             "specific paths.") {
    type_ = "provider";
    title_ = "Content provider exposure";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
};

// Custom permission with protectionLevel="normal" is auto-granted to every
// app that requests it.
class CustomPermissionRule : public Rule {
 public:
  CustomPermissionRule()
      : Rule("AMS-CUSTOM-PERMISSION-NORMAL", "Medium", "CWE-732",
             "A custom permission declared with protectionLevel=\"normal\" is "
             "granted automatically to any application that requests it, so it "
             "cannot protect components.",
             "Use protectionLevel=\"signature\" (or \"signatureOrSystem\" on "
             "older platforms) for permissions that guard exported "
             "components.") {
    type_ = "permission";
    title_ = "Custom permission with protectionLevel normal";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
};

// Implicit intent filter on an exported component.
class ImplicitIntentRule : public Rule {
 public:
  explicit ImplicitIntentRule(bool exported_only)
      : Rule("AMS-IMPLICIT-INTENT", "Medium", "CWE-927",
             "An exported component declares an intent filter with a "
             "generic action (for example android.intent.action.VIEW) and no "
             "restricting category or data scheme; any app can deliver an "
             "implicit intent to it.",
             "Require an explicit android:permission, restrict the filter "
             "with scheme/host attributes, or set android:exported=\"false\"."),
        exported_only_(exported_only) {
    type_ = "intent";
    title_ = "Implicit intent filter on exported component";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
  std::string params_json() const override;

 private:
  bool exported_only_;
};

// Dangerous uses-permission (severity scaled by risk score).
class DangerousPermissionRule : public Rule {
 public:
  DangerousPermissionRule(std::map<std::string, int> risk, int medium_at,
                          int high_at, int critical_at)
      : Rule("AMS-DANGEROUS-PERMISSION", "Medium", "CWE-250",
             "The app requests a dangerous permission; combined with another "
             "weakness (exported component, debuggable build) it enables "
             "privilege abuse.",
             "Request only permissions the feature needs, keep them behind a "
             "runtime permission prompt and prefer the least invasive "
             "alternative (for example APPROXIMATE_LOCATION)."),
        risk_(std::move(risk)),
        medium_at_(medium_at),
        high_at_(high_at),
        critical_at_(critical_at) {
    type_ = "permission-set";
    title_ = "Dangerous permission requested";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig& config) const override;
  std::string params_json() const override;

 private:
  std::map<std::string, int> risk_;
  int medium_at_;
  int high_at_;
  int critical_at_;
};

// Missing android:networkSecurityConfig on API 24+.
class NetworkSecurityConfigRule : public Rule {
 public:
  NetworkSecurityConfigRule()
      : Rule("AMS-NETWORK-SECURITY-CONFIG", "Low", "CWE-1188",
             "No android:networkSecurityConfig is declared, so the platform "
             "defaults apply; on API 27 and lower cleartext traffic is "
             "permitted for all hosts.",
             "Ship res/xml/network_security_config.xml that disables "
             "cleartextTrafficPermitted and reference it from the "
             "<application> element.") {
    type_ = "config";
    title_ = "Missing networkSecurityConfig";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
};

// Rule factory from rules.json.
class RuleFactory {
 public:
  static std::unique_ptr<Rule> create(const Json& spec,
                                      std::vector<std::string>& warnings);
  static std::vector<std::unique_ptr<Rule>> load(const std::string& json_text,
                                                 std::vector<std::string>& warnings);
  static std::vector<std::unique_ptr<Rule>> load_file(const std::string& path,
                                                      std::vector<std::string>& warnings);
};

// Public API
RuleResult analyze(const ManifestModel& model, const std::vector<Rule*>& rules,
                   const RuleConfig& config);
std::string results_to_json(const std::vector<Finding>& findings);

}  // namespace ams

#endif  // AMS_RULE_HPP
