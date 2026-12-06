// rule_engine.cpp - command line front end for the C++ rule engine.
//
//   rule_engine --rules rules/rules.json [--config cfg.json] [--pretty]
//               [--list-rules] < model.json
//
// Reads the normalized manifest model on stdin and writes a JSON document
// with findings and warnings on stdout.  Exit codes:
//   0 - analysis completed (findings may or may not be present)
//   1 - findings present (only with --exit-findings)
//   2 - usage / input error
#include <cstdio>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "json_min.hpp"
#include "rule.hpp"

#if __has_include("version.hpp")
#include "version.hpp"
#else
#define AMS_RULE_ENGINE_VERSION "1.0.0"
#endif

namespace {

void usage() {
  std::cerr
      << "usage: rule_engine --rules <rules.json> [options] < model.json\n"
      << "options:\n"
      << "  --config <file>       JSON configuration (thresholds, policy)\n"
      << "  --min-sdk <n>         override the minSdkVersion threshold\n"
      << "  --no-info             omit Info findings\n"
      << "  --list-rules          print the loaded rule ids and exit\n"
      << "  --pretty              pretty print (one finding per line)\n"
      << "  --version             print the engine version\n";
}

ams::RuleConfig load_config(const std::string& path, bool& ok,
                            std::string& error) {
  ams::RuleConfig config;
  std::ifstream in(path);
  if (!in) {
    ok = false;
    error = "cannot open config " + path;
    return config;
  }
  std::ostringstream os;
  os << in.rdbuf();
  try {
    auto root = ams::JsonParser::parse(os.str());
    if (const auto* th = root->find("min_sdk_threshold")) {
      config.min_sdk_threshold = (*th)->as_int(config.min_sdk_threshold);
    }
    if (const auto* mult = root->find("dangerous_permission_multiplier")) {
      if ((*mult)->is_number()) {
        config.dangerous_permission_multiplier = (*mult)->number;
      }
    }
    if (const auto* info = root->find("report_info")) {
      config.report_info = (*info)->is_bool() ? (*info)->boolean : true;
    }
  } catch (const std::exception& exc) {
    ok = false;
    error = exc.what();
  }
  ok = true;
  return config;
}

void print_findings(const std::vector<ams::Finding>& findings, bool pretty) {
  if (!pretty) {
    std::cout << ams::results_to_json(findings) << "\n";
    return;
  }
  std::cout << "{\"findings\":[\n";
  for (size_t i = 0; i < findings.size(); ++i) {
    std::cout << "  " << findings[i].to_json();
    if (i + 1 < findings.size()) {
      std::cout << ",";
    }
    std::cout << "\n";
  }
  std::cout << "]}\n";
}

}  // namespace

int main(int argc, char** argv) {
  std::string rules_path = "rules/rules.json";
  std::string config_path;
  bool pretty = false;
  bool list_rules = false;
  bool no_info = false;
  int min_sdk_override = -1;

  for (int i = 1; i < argc; ++i) {
    const std::string arg = argv[i];
    if (arg == "--rules" && i + 1 < argc) {
      rules_path = argv[++i];
    } else if (arg == "--config" && i + 1 < argc) {
      config_path = argv[++i];
    } else if (arg == "--min-sdk" && i + 1 < argc) {
      try {
        min_sdk_override = std::stoi(argv[++i]);
      } catch (const std::exception&) {
        std::cerr << "rule_engine: --min-sdk expects an integer\n";
        return 2;
      }
    } else if (arg == "--pretty") {
      pretty = true;
    } else if (arg == "--no-info") {
      no_info = true;
    } else if (arg == "--list-rules") {
      list_rules = true;
    } else if (arg == "--version") {
      std::cout << "rule_engine " << AMS_RULE_ENGINE_VERSION << "\n";
      return 0;
    } else if (arg == "--help" || arg == "-h") {
      usage();
      return 0;
    } else {
      std::cerr << "rule_engine: unknown argument " << arg << "\n";
      usage();
      return 2;
    }
  }

  std::vector<std::string> warnings;
  std::vector<std::unique_ptr<ams::Rule>> rules;
  try {
    rules = ams::RuleFactory::load_file(rules_path, warnings);
  } catch (const std::exception& exc) {
    std::cerr << "rule_engine: cannot load rules: " << exc.what() << "\n";
    return 2;
  }

  if (list_rules) {
    for (const auto& rule : rules) {
      std::cout << rule->id() << "\t" << rule->severity() << "\t"
                << rule->type() << "\t" << rule->cwe() << "\n";
    }
    return 0;
  }

  ams::RuleConfig config;
  if (!config_path.empty()) {
    bool ok = true;
    std::string error;
    config = load_config(config_path, ok, error);
    if (!ok) {
      std::cerr << "rule_engine: " << error << "\n";
      return 2;
    }
  }
  if (min_sdk_override >= 0) {
    config.min_sdk_threshold = min_sdk_override;
  }
  if (no_info) {
    config.report_info = false;
  }

  std::ostringstream input;
  input << std::cin.rdbuf();
  if (input.str().empty()) {
    std::cerr << "rule_engine: expected a manifest model on stdin\n";
    return 2;
  }

  ams::ManifestModel model;
  try {
    model = ams::ModelParser::parse(input.str());
  } catch (const std::exception& exc) {
    std::cerr << "rule_engine: invalid model: " << exc.what() << "\n";
    return 2;
  }

  std::vector<ams::Rule*> raw;
  raw.reserve(rules.size());
  for (auto& rule : rules) {
    raw.push_back(rule.get());
  }
  ams::RuleResult result = ams::analyze(model, raw, config);
  result.warnings.insert(result.warnings.end(), warnings.begin(), warnings.end());

  if (!result.warnings.empty()) {
    std::cerr << "rule_engine: " << result.warnings.size() << " warning(s)\n";
    for (const auto& warning : result.warnings) {
      std::cerr << "  - " << warning << "\n";
    }
  }
  print_findings(result.findings, pretty);
  return 0;
}
