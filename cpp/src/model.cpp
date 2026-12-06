// model.cpp - parse the normalized manifest model JSON (produced by the C
// tokenizer or the Python fallback) into ManifestModel.
#include <cctype>
#include <cstdlib>
#include <string>

#include "json_min.hpp"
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
  std::string v = to_lower(value);
  return v == "true" || v == "1" || v == "yes";
}

AttrMap parse_attr_map(const JsonPtr& node) {
  AttrMap map;
  if (!node || !node->is_object()) {
    return map;
  }
  for (const auto& [key, value] : node->object) {
    map.values[key] = value ? value->as_string() : "";
  }
  return map;
}

std::vector<std::string> parse_string_array(const JsonPtr& node) {
  std::vector<std::string> out;
  if (!node || !node->is_array()) {
    return out;
  }
  for (const auto& item : node->array) {
    if (item && item->is_string()) {
      out.push_back(item->text);
    }
  }
  return out;
}

}  // namespace

const Component* ManifestModel::find_component(const std::string& name) const {
  for (const auto& component : components) {
    if (component.name == name) {
      return &component;
    }
  }
  return nullptr;
}

ManifestModel ModelParser::parse(const std::string& json) {
  JsonPtr root = JsonParser::parse(json);
  if (!root || !root->is_object()) {
    throw JsonError("manifest model is not a JSON object");
  }
  ManifestModel model;
  model.raw_json = json;
  if (const JsonPtr* pkg = root->find("package")) {
    model.package = (*pkg)->as_string();
  }
  if (const JsonPtr* vc = root->find("version_code")) {
    model.version_code = (*vc)->as_string();
  }
  if (const JsonPtr* tk = root->find("tokenizer")) {
    model.tokenizer = (*tk)->as_string();
  }
  if (const JsonPtr* sdk = root->find("uses_sdk")) {
    if (*sdk && (*sdk)->is_object()) {
      if (const JsonPtr* mn = (*sdk)->find("min")) {
        if (*mn && !(*mn)->is_null()) {
          model.min_sdk = (*mn)->as_string();
        }
      }
      if (const JsonPtr* tg = (*sdk)->find("target")) {
        if (*tg && !(*tg)->is_null()) {
          model.target_sdk = (*tg)->as_string();
        }
      }
    }
  }
  if (const JsonPtr* app = root->find("application")) {
    if (*app && (*app)->is_object()) {
      model.has_application = true;
      if (const JsonPtr* attrs = (*app)->find("attributes")) {
        model.application = parse_attr_map(*attrs);
      }
    }
  }
  if (const JsonPtr* comps = root->find("components")) {
    if (*comps && (*comps)->is_array()) {
      for (const auto& item : (*comps)->array) {
        if (!item || !item->is_object()) {
          continue;
        }
        Component component;
        if (const JsonPtr* kind = item->find("kind")) {
          component.kind = (*kind)->as_string();
        }
        if (const JsonPtr* name = item->find("name")) {
          component.name = (*name)->as_string();
        }
        if (const JsonPtr* attrs = item->find("attributes")) {
          component.attributes = parse_attr_map(*attrs);
        }
        if (const JsonPtr* raw = item->find("raw_attributes")) {
          component.raw_attributes = parse_attr_map(*raw);
        }
        if (const JsonPtr* line = item->find("line")) {
          component.line = (*line)->as_int(0);
        }
        if (const JsonPtr* filters = item->find("intent_filters")) {
          if (*filters && (*filters)->is_array()) {
            for (const auto& filter_node : (*filters)->array) {
              if (!filter_node || !filter_node->is_object()) {
                continue;
              }
              IntentFilter filter;
              if (const JsonPtr* actions = filter_node->find("actions")) {
                filter.actions = parse_string_array(*actions);
              }
              if (const JsonPtr* categories = filter_node->find("categories")) {
                filter.categories = parse_string_array(*categories);
              }
              if (const JsonPtr* data = filter_node->find("data")) {
                if (*data && (*data)->is_array()) {
                  for (const auto& d : (*data)->array) {
                    filter.data.push_back(parse_attr_map(d));
                  }
                }
              }
              if (const JsonPtr* prio = filter_node->find("priority")) {
                if (*prio && !(*prio)->is_null()) {
                  filter.priority = (*prio)->as_string();
                }
              }
              if (const JsonPtr* av = filter_node->find("auto_verify")) {
                if (*av && !(*av)->is_null()) {
                  filter.auto_verify = (*av)->as_string();
                }
              }
              component.intent_filters.push_back(std::move(filter));
            }
          }
        }
        if (const JsonPtr* paths = item->find("path_permissions")) {
          if (*paths && (*paths)->is_array()) {
            for (const auto& p : (*paths)->array) {
              component.path_permissions.push_back(parse_attr_map(p));
            }
          }
        }
        model.components.push_back(std::move(component));
      }
    }
  }
  if (const JsonPtr* perms = root->find("uses_permissions")) {
    if (*perms && (*perms)->is_array()) {
      for (const auto& item : (*perms)->array) {
        if (!item || !item->is_object()) {
          continue;
        }
        UsesPermission permission;
        if (const JsonPtr* name = item->find("name")) {
          permission.name = (*name)->as_string();
        }
        if (const JsonPtr* element = item->find("element")) {
          permission.element = (*element)->as_string();
        }
        if (const JsonPtr* max_sdk = item->find("max_sdk")) {
          if (*max_sdk && !(*max_sdk)->is_null()) {
            permission.max_sdk = (*max_sdk)->as_string();
          }
        }
        model.uses_permissions.push_back(std::move(permission));
      }
    }
  }
  if (const JsonPtr* custom = root->find("permissions")) {
    if (*custom && (*custom)->is_array()) {
      for (const auto& item : (*custom)->array) {
        if (!item || !item->is_object()) {
          continue;
        }
        CustomPermission permission;
        if (const JsonPtr* name = item->find("name")) {
          permission.name = (*name)->as_string();
        }
        if (const JsonPtr* pl = item->find("protection_level")) {
          if (*pl && !(*pl)->is_null()) {
            permission.protection_level = (*pl)->as_string();
          }
        }
        if (const JsonPtr* line = item->find("line")) {
          permission.line = (*line)->as_int(0);
        }
        model.permissions.push_back(std::move(permission));
      }
    }
  }
  (void)truthy;
  return model;
}

}  // namespace ams
