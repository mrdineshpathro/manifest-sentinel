// rules.cpp - rule implementations (see rule.hpp for the hierarchy).
#include <algorithm>
#include <cctype>
#include <set>
#include <sstream>

#include "rule.hpp"

namespace ams {
namespace {

std::string to_lower(std::string s) {
  for (char& c : s) {
    c = static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
  }
  return s;
}

bool truthy(const std::string& value) {
  const std::string v = to_lower(value);
  return v == "true" || v == "1";
}

bool parse_bool(const std::string& value, bool& out) {
  const std::string v = to_lower(value);
  if (v == "true" || v == "1") {
    out = true;
    return true;
  }
  if (v == "false" || v == "0") {
    out = false;
    return true;
  }
  return false;
}

std::string component_label(const Component& component) {
  if (component.name.empty()) {
    return component.kind + " (unnamed)";
  }
  return component.kind + " " + component.name;
}

bool has_guard(const Component& component) {
  const auto permission = component.attributes.get("permission");
  return permission.has_value() && !permission->empty();
}

bool is_exported(const Component& component) {
  const auto exported = component.attributes.get("exported");
  if (exported.has_value()) {
    bool value = false;
    if (parse_bool(*exported, value)) {
      return value;
    }
    return false;
  }
  // default: a component with an intent filter is exported (API < 31 rules,
  // and unchanged for receivers and providers).
  return !component.intent_filters.empty();
}

}  // namespace

// ---------------------------------------------------------------------------
// BooleanRule
// ---------------------------------------------------------------------------
std::vector<Finding> BooleanRule::evaluate(const ManifestModel& model,
                                           const RuleConfig&) const {
  std::vector<Finding> findings;
  const AttrMap& scope =
      (scope_ == "application") ? model.application : model.application;
  const bool scope_present =
      (scope_ == "application") ? model.has_application : model.has_application;
  if (!scope_present) {
    return findings;
  }
  const auto value = scope.get(attribute_);
  if (!value.has_value()) {
    if (check_missing_ && missing_is_vulnerable_) {
      findings.push_back(make_finding(
          "application", "attribute '" + attribute_ + "' is absent", std::nullopt,
          severity_));
    }
    return findings;
  }
  if (expected_ == "true" && truthy(*value)) {
    findings.push_back(make_finding(
        "application", "android:" + attribute_ + "=\"" + *value + "\""));
  } else if (expected_ == "false" && !truthy(*value)) {
    findings.push_back(make_finding(
        "application", "android:" + attribute_ + "=\"" + *value + "\""));
  }
  return findings;
}

std::string BooleanRule::params_json() const {
  std::ostringstream os;
  os << "{\"attribute\":" << json_quote(attribute_)
     << ",\"expected\":" << json_quote(expected_)
     << ",\"check_missing\":" << (check_missing_ ? "true" : "false")
     << ",\"missing_is_vulnerable\":"
     << (missing_is_vulnerable_ ? "true" : "false") << "}";
  return os.str();
}

// ---------------------------------------------------------------------------
// IntegerRule (minSdkVersion threshold)
// ---------------------------------------------------------------------------
std::vector<Finding> IntegerRule::evaluate(const ManifestModel& model,
                                           const RuleConfig& config) const {
  std::vector<Finding> findings;
  int threshold = threshold_;
  if (attribute_ == "minSdkVersion" && config.min_sdk_threshold > 0) {
    threshold = config.min_sdk_threshold;
  }
  if (!model.min_sdk.has_value()) {
    // Missing uses-sdk means the platform default (1); flag it, because the
    // app may then be installed on ancient devices.
    findings.push_back(make_finding(
        "uses-sdk", "no android:minSdkVersion declared (platform default 1)"));
    return findings;
  }
  const std::string& raw = *model.min_sdk;
  int value = 0;
  try {
    value = std::stoi(raw);
  } catch (const std::exception&) {
    return findings;  // preview codenames ("S") are handled by the caller
  }
  if (value < threshold) {
    findings.push_back(make_finding(
        "uses-sdk", "android:minSdkVersion=\"" + raw + "\" < " +
                        std::to_string(threshold)));
  }
  return findings;
}

std::string IntegerRule::params_json() const {
  std::ostringstream os;
  os << "{\"attribute\":" << json_quote(attribute_)
     << ",\"threshold\":" << threshold_ << "}";
  return os.str();
}

// ---------------------------------------------------------------------------
// ExportedComponentRule
// ---------------------------------------------------------------------------
bool ExportedComponentRule::is_vulnerable(const Component& component) const {
  if (!is_exported(component)) {
    return false;
  }
  if (has_guard(component)) {
    return false;
  }
  // The launcher activity of every app is exported; flagging it would make
  // the rule useless.  Any other export (or an exported service/receiver/
  // provider, including ones with implicit filters) is reported.
  if (component.kind == "activity") {
    for (const auto& filter : component.intent_filters) {
      for (const auto& category : filter.categories) {
        if (category == "android.intent.category.LAUNCHER") {
          return false;
        }
      }
    }
  }
  return true;
}

std::vector<Finding> ExportedComponentRule::evaluate(const ManifestModel& model,
                                                     const RuleConfig&) const {
  std::vector<Finding> findings;
  std::set<std::string> wanted(kinds_.begin(), kinds_.end());
  for (const auto& component : model.components) {
    if (!wanted.empty() && wanted.count(component.kind) == 0) {
      continue;
    }
    if (!is_vulnerable(component)) {
      continue;
    }
    std::string evidence =
        "android:exported=\"" + component.attributes.get_or("exported", "(implicit)") +
        "\"";
    if (!component.attributes.has("permission")) {
      evidence += ", no android:permission";
    }
    findings.push_back(make_finding(component_label(component), evidence,
                                    std::nullopt, severity_));
  }
  return findings;
}

std::string ExportedComponentRule::params_json() const {
  std::ostringstream os;
  os << "{\"kinds\":[";
  for (size_t i = 0; i < kinds_.size(); ++i) {
    if (i) os << ",";
    os << json_quote(kinds_[i]);
  }
  os << "]}";
  return os.str();
}

// ---------------------------------------------------------------------------
// ProviderRule
// ---------------------------------------------------------------------------
std::vector<Finding> ProviderRule::evaluate(const ManifestModel& model,
                                            const RuleConfig&) const {
  std::vector<Finding> findings;
  for (const auto& component : model.components) {
    if (component.kind != "provider") {
      continue;
    }
    const bool exported = is_exported(component);
    const auto grant = component.attributes.get("grantUriPermissions");
    const bool grants = grant.has_value() && truthy(*grant);
    const bool reads = component.attributes.get("readPermission").has_value();
    const bool writes = component.attributes.get("writePermission").has_value();
    const bool guarded = has_guard(component);

    std::vector<std::string> reasons;
    if (exported && !guarded) {
      reasons.push_back("exported without android:permission");
    }
    if (grants) {
      reasons.push_back("android:grantUriPermissions=\"true\"");
    }
    if (!reads && !writes && !guarded) {
      reasons.push_back("no writePermission/readPermission");
    }
    if (reasons.empty()) {
      continue;
    }
    std::string evidence;
    for (size_t i = 0; i < reasons.size(); ++i) {
      if (i) evidence += "; ";
      evidence += reasons[i];
    }
    std::string severity = severity_;
    // a fully open provider (exported, grantable, unguarded) is critical
    if (exported && grants && !reads && !writes && !guarded) {
      severity = "Critical";
    }
    findings.push_back(
        make_finding(component_label(component), evidence, std::nullopt, severity));
  }
  return findings;
}

// ---------------------------------------------------------------------------
// CustomPermissionRule
// ---------------------------------------------------------------------------
std::vector<Finding> CustomPermissionRule::evaluate(const ManifestModel& model,
                                                    const RuleConfig&) const {
  std::vector<Finding> findings;
  for (const auto& permission : model.permissions) {
    if (!permission.protection_level.has_value()) {
      continue;  // default is "normal" but the platform warns; covered by Info
    }
    const std::string level = to_lower(*permission.protection_level);
    // A level may be a combination ("signature|privileged"); only flag when
    // "normal" is present on its own or combined without a stronger flag.
    if (level.find("signature") != std::string::npos) {
      continue;
    }
    if (level.find("normal") == std::string::npos) {
      continue;
    }
    findings.push_back(make_finding(
        permission.name.empty() ? "permission (unnamed)" : permission.name,
        "android:protectionLevel=\"" + *permission.protection_level + "\""));
  }
  for (const auto& component : model.components) {
    // components protected by a permission declared normal in this manifest
    for (const auto& permission : model.permissions) {
      if (component.attributes.get("permission").value_or("") != permission.name) {
        continue;
      }
      if (permission.protection_level.has_value() &&
          to_lower(*permission.protection_level).find("normal") !=
              std::string::npos) {
        findings.push_back(make_finding(
            component_label(component),
            "guarded by normal-permission " + permission.name));
      }
    }
  }
  return findings;
}

// ---------------------------------------------------------------------------
// ImplicitIntentRule
// ---------------------------------------------------------------------------
std::vector<Finding> ImplicitIntentRule::evaluate(const ManifestModel& model,
                                                  const RuleConfig&) const {
  std::vector<Finding> findings;
  static const std::set<std::string> kGenericActions = {
      "android.intent.action.VIEW", "android.intent.action.SEND",
      "android.intent.action.SENDTO", "android.intent.action.MAIN",
      "android.intent.action.EDIT", "android.intent.action.CALL"};
  for (const auto& component : model.components) {
    const bool exported = is_exported(component);
    if (exported_only_ && !exported) {
      continue;
    }
    if (!exported && component.intent_filters.empty()) {
      continue;
    }
    for (const auto& filter : component.intent_filters) {
      bool has_browsable = false;
      bool has_launcher = false;
      for (const auto& category : filter.categories) {
        if (category == "android.intent.category.BROWSABLE") {
          has_browsable = true;
        }
        if (category == "android.intent.category.LAUNCHER") {
          has_launcher = true;
        }
      }
      bool restricted_data = false;
      for (const auto& data : filter.data) {
        if (data.has("scheme") || data.has("host") || data.has("path") ||
            data.has("pathPrefix") || data.has("mimeType")) {
          restricted_data = true;
        }
      }
      std::string action;
      for (const auto& candidate : filter.actions) {
        if (kGenericActions.count(candidate) > 0) {
          action = candidate;
          break;
        }
        if (action.empty()) {
          action = candidate;
        }
      }
      if (action.empty()) {
        continue;
      }
      if (has_browsable) {
        // deep link; the dedicated AMS-DEEPLINK rule handles AUTO_VERIFY
        continue;
      }
      if (has_launcher) {
        // the launcher filter is the app entry point, not an attack surface
        continue;
      }
      if (restricted_data) {
        continue;
      }
      findings.push_back(make_finding(
          component_label(component),
          "intent filter action " + action + " without category/data"));
    }
  }
  return findings;
}

std::string ImplicitIntentRule::params_json() const {
  return std::string("{\"exported_only\":") + (exported_only_ ? "true" : "false") +
         "}";
}

// ---------------------------------------------------------------------------
// DangerousPermissionRule
// ---------------------------------------------------------------------------
std::vector<Finding> DangerousPermissionRule::evaluate(const ManifestModel& model,
                                                       const RuleConfig& config) const {
  std::vector<Finding> findings;
  std::set<std::string> reported;
  int total_risk = 0;
  std::vector<const UsesPermission*> interesting;
  for (const auto& permission : model.uses_permissions) {
    const std::string name = permission.name;
    if (name.empty() || reported.count(name) > 0) {
      continue;
    }
    const size_t dot = name.rfind('.');
    const std::string short_name = dot == std::string::npos ? name : name.substr(dot + 1);
    auto it = risk_.find(name);
    if (it == risk_.end()) {
      it = risk_.find(short_name);
    }
    if (it == risk_.end()) {
      continue;
    }
    reported.insert(name);
    total_risk += it->second;
    interesting.push_back(&permission);
  }
  for (const auto* permission : interesting) {
    const std::string name = permission->name;
    const std::string short_name = name.substr(name.rfind('.') + 1);
    auto it = risk_.find(name);
    if (it == risk_.end()) {
      it = risk_.find(short_name);
    }
    int risk = it->second;
    double scaled = static_cast<double>(risk) * config.dangerous_permission_multiplier;
    std::string severity = severity_;
    if (static_cast<int>(scaled) >= critical_at_) {
      severity = "High";
    } else if (static_cast<int>(scaled) >= high_at_) {
      severity = "Medium";
    } else if (static_cast<int>(scaled) >= medium_at_) {
      severity = "Low";
    }
    findings.push_back(make_finding(name,
                                    "android:name=\"" + name + "\" (risk " +
                                        std::to_string(risk) + ")",
                                    std::nullopt, severity));
  }
  (void)total_risk;
  return findings;
}

std::string DangerousPermissionRule::params_json() const {
  std::ostringstream os;
  os << "{\"risk\":{";
  bool first = true;
  for (const auto& [name, score] : risk_) {
    if (!first) os << ",";
    first = false;
    os << json_quote(name) << ":" << score;
  }
  os << "},\"medium_at\":" << medium_at_ << ",\"high_at\":" << high_at_
     << ",\"critical_at\":" << critical_at_ << "}";
  return os.str();
}

// ---------------------------------------------------------------------------
// NetworkSecurityConfigRule
// ---------------------------------------------------------------------------
std::vector<Finding> NetworkSecurityConfigRule::evaluate(const ManifestModel& model,
                                                         const RuleConfig&) const {
  std::vector<Finding> findings;
  if (!model.has_application) {
    return findings;
  }
  if (model.application.has("networkSecurityConfig")) {
    return findings;
  }
  int target = 0;
  if (model.target_sdk.has_value()) {
    try {
      target = std::stoi(*model.target_sdk);
    } catch (const std::exception&) {
      target = 0;
    }
  }
  std::string sev = severity_;
  if (target > 0 && target < 28) {
    sev = "Medium";
  }
  findings.push_back(make_finding(
      "application",
      "no android:networkSecurityConfig attribute" +
          (target > 0 ? " (targetSdkVersion " + std::to_string(target) + ")"
                      : ""),
      std::nullopt, sev));
  return findings;
}

}  // namespace ams
