//! permguard - a safe, allocation-conscious parser for Android permission
//! strings.
//!
//! The analyzer sees permissions in several formats:
//!
//! * declared names: `android.permission.CAMERA`
//! * short names: `CAMERA`, `permission.CAMERA`
//! * Kotlin/Java array literals: `arrayOf(Manifest.permission.CAMERA)`
//! * `aapt dump permissions` output: `uses-permission: name='...'`
//! * multi-valued protection levels: `signature|privileged`
//! * custom permissions: `com.example.PRIVATE_KEY`
//!
//! `permguard` normalizes all of these into [`Permission`] values so the rest
//! of the toolchain can compare and classify them without re-implementing
//! the rules.  The crate is `#![forbid(unsafe_code)]` and never panics on
//! arbitrary input: every parser returns a `Result` or an `Option`.
//!
//! # Example
//!
//! ```
//! use permguard::{parse_permission, PermissionKind};
//!
//! let permission = parse_permission("permission.CAMERA").unwrap();
//! assert_eq!(permission.name, "android.permission.CAMERA");
//! assert_eq!(permission.short_name, "CAMERA");
//! assert_eq!(permission.kind, PermissionKind::DangerousSystem);
//! ```

#![forbid(unsafe_code)]
#![deny(missing_docs)]
#![deny(clippy::all)]

use std::collections::BTreeSet;
use std::fmt;
use std::str::FromStr;

/// Well known Android platform permission prefixes.
pub const ANDROID_PREFIX: &str = "android.permission.";
/// Prefix used by the platform for signature-level permissions.
pub const PLATFORM_PREFIX: &str = "com.android.";
/// Maximum accepted permission string length (defensive limit).
pub const MAX_PERMISSION_LEN: usize = 512;

/// Classification of a permission.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
pub enum PermissionKind {
    /// A platform `android.permission.*` entry.
    System,
    /// A platform entry that is also a dangerous (runtime) permission.
    DangerousSystem,
    /// A permission declared by the app itself or another app.
    Custom,
    /// A signature-protected platform permission.
    SignatureSystem,
    /// Anything that does not fit the patterns above.
    Unknown,
}

impl PermissionKind {
    /// The lowercase token used in reports.
    pub fn as_str(self) -> &'static str {
        match self {
            PermissionKind::System => "system",
            PermissionKind::DangerousSystem => "dangerous_system",
            PermissionKind::Custom => "custom",
            PermissionKind::SignatureSystem => "signature_system",
            PermissionKind::Unknown => "unknown",
        }
    }
}

impl fmt::Display for PermissionKind {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(self.as_str())
    }
}

/// A parsed, normalized permission.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Permission {
    /// Fully qualified name (`android.permission.CAMERA`).
    pub name: String,
    /// Short name (`CAMERA`) used for display.
    pub short_name: String,
    /// Package that defines the permission (`android`, `com.example`).
    pub package: String,
    /// Classification of the permission.
    pub kind: PermissionKind,
    /// True when the name is a platform dangerous permission.
    pub dangerous: bool,
    /// True when the name looks like a signature-level platform permission.
    pub signature: bool,
}

/// Errors returned by the parsers.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum PermissionError {
    /// The input was empty or only whitespace.
    Empty,
    /// The input contained characters that can never appear in a permission.
    InvalidCharacters(String),
    /// The input was longer than [`MAX_PERMISSION_LEN`].
    TooLong(usize),
    /// The input looked like a permission but had no usable segment.
    NotAPermission(String),
}

impl fmt::Display for PermissionError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            PermissionError::Empty => f.write_str("empty permission string"),
            PermissionError::InvalidCharacters(chars) => {
                write!(f, "permission contains invalid characters: {chars}")
            }
            PermissionError::TooLong(len) => {
                write!(f, "permission is {len} bytes (limit {MAX_PERMISSION_LEN})")
            }
            PermissionError::NotAPermission(text) => {
                write!(f, "not a permission string: {text}")
            }
        }
    }
}

impl std::error::Error for PermissionError {}

const DANGEROUS: &[&str] = &[
    "READ_CALENDAR",
    "WRITE_CALENDAR",
    "CAMERA",
    "READ_CONTACTS",
    "WRITE_CONTACTS",
    "GET_ACCOUNTS",
    "ACCESS_FINE_LOCATION",
    "ACCESS_COARSE_LOCATION",
    "ACCESS_BACKGROUND_LOCATION",
    "RECORD_AUDIO",
    "READ_PHONE_STATE",
    "READ_PHONE_NUMBERS",
    "CALL_PHONE",
    "ANSWER_PHONE_CALLS",
    "READ_CALL_LOG",
    "WRITE_CALL_LOG",
    "ADD_VOICEMAIL",
    "USE_SIP",
    "PROCESS_OUTGOING_CALLS",
    "BODY_SENSORS",
    "BODY_SENSORS_BACKGROUND",
    "SEND_SMS",
    "RECEIVE_SMS",
    "READ_SMS",
    "RECEIVE_WAP_PUSH",
    "RECEIVE_MMS",
    "READ_EXTERNAL_STORAGE",
    "WRITE_EXTERNAL_STORAGE",
    "READ_MEDIA_IMAGES",
    "READ_MEDIA_VIDEO",
    "READ_MEDIA_AUDIO",
    "READ_MEDIA_VISUAL_USER_SELECTED",
    "ACCESS_MEDIA_LOCATION",
    "POST_NOTIFICATIONS",
    "NEARBY_WIFI_DEVICES",
    "BLUETOOTH_SCAN",
    "BLUETOOTH_CONNECT",
    "BLUETOOTH_ADVERTISE",
    "UWB_RANGING",
];

const SIGNATURE: &[&str] = &[
    "INSTALL_PACKAGES",
    "DELETE_PACKAGES",
    "WRITE_SECURE_SETTINGS",
    "READ_LOGS",
    "SET_DEBUG_APP",
    "REBOOT",
    "SHUTDOWN",
    "BIND_ACCESSIBILITY_SERVICE",
    "BIND_DEVICE_ADMIN",
    "BIND_VPN_SERVICE",
    "BIND_NOTIFICATION_LISTENER_SERVICE",
    "PACKAGE_USAGE_STATS",
    "MANAGE_EXTERNAL_STORAGE",
    "REQUEST_INSTALL_PACKAGES",
    "QUERY_ALL_PACKAGES",
    "SYSTEM_ALERT_WINDOW",
];

fn is_valid_char(c: char) -> bool {
    c.is_ascii_alphanumeric() || c == '.' || c == '_'
}

/// Normalize a permission segment list into a fully qualified name.
fn qualify(segments: &[&str]) -> String {
    // "CAMERA" -> android.permission.CAMERA
    if segments.len() == 1 {
        return format!("{ANDROID_PREFIX}{}", segments[0]);
    }
    // "permission.CAMERA" -> android.permission.CAMERA
    if segments.len() == 2 && segments[0] == "permission" {
        return format!("{ANDROID_PREFIX}{}", segments[1]);
    }
    // "Manifest.permission.CAMERA" -> android.permission.CAMERA
    if segments.len() == 3 && segments[0].eq_ignore_ascii_case("manifest") && segments[1] == "permission" {
        return format!("{ANDROID_PREFIX}{}", segments[2]);
    }
    segments.join(".")
}

/// Parse a permission string into a [`Permission`].
pub fn parse_permission(input: &str) -> Result<Permission, PermissionError> {
    let trimmed = input.trim();
    if trimmed.is_empty() {
        return Err(PermissionError::Empty);
    }
    if trimmed.len() > MAX_PERMISSION_LEN {
        return Err(PermissionError::TooLong(trimmed.len()));
    }
    // Strip common decoration: quotes, commas, trailing semicolons, java/kotlin
    // array syntax, and aapt's "uses-permission:" prefix.
    let mut value = trimmed.trim_matches(|c: char| {
        c == '"' || c == '\'' || c == ',' || c == ';' || c == ')' || c == '('
    });
    if let Some(rest) = value.strip_prefix("uses-permission:") {
        value = rest.trim();
        if let Some(rest) = value.strip_prefix("name=") {
            value = rest.trim().trim_matches(|c: char| c == '"' || c == '\'');
        }
    }
    if let Some(inner) = value.strip_prefix("Manifest.permission.") {
        value = inner;
    }
    // arrayOf(Manifest.permission.CAMERA)
    if let Some(start) = value.find("arrayOf(") {
        let rest = &value[start + "arrayOf(".len()..];
        let inner = rest.split([')', ',']).next().unwrap_or("").trim();
        if !inner.is_empty() {
            value = inner
                .trim_start_matches("Manifest.permission.")
                .trim_matches(|c: char| c == '"' || c == '\'');
        }
    }
    // R.string.permission_camera style indirection is not resolvable here.
    if value.is_empty() {
        return Err(PermissionError::NotAPermission(trimmed.to_string()));
    }
    if !value.chars().all(is_valid_char) {
        let bad: String = value.chars().filter(|c| !is_valid_char(*c)).collect();
        return Err(PermissionError::InvalidCharacters(bad));
    }
    let segments: Vec<&str> = value.split('.').filter(|s| !s.is_empty()).collect();
    if segments.is_empty() {
        return Err(PermissionError::NotAPermission(trimmed.to_string()));
    }
    // Reject segments that are not identifiers (leading digits, etc.)
    for segment in &segments {
        if !segment
            .chars()
            .next()
            .map(|c| c.is_ascii_alphabetic() || c == '_')
            .unwrap_or(false)
        {
            return Err(PermissionError::NotAPermission(trimmed.to_string()));
        }
    }
    let name = qualify(&segments);
    let short_name = name.rsplit('.').next().unwrap_or(&name).to_string();
    let package = if name.starts_with(ANDROID_PREFIX) {
        "android".to_string()
    } else if let Some((pkg, _)) = name.rsplit_once('.') {
        pkg.split('.').take(2).collect::<Vec<_>>().join(".")
    } else {
        String::new()
    };
    let is_system = name.starts_with(ANDROID_PREFIX);
    let dangerous = is_system && DANGEROUS.contains(&short_name.as_str());
    let signature = is_system && SIGNATURE.contains(&short_name.as_str());
    let kind = if dangerous {
        PermissionKind::DangerousSystem
    } else if signature {
        PermissionKind::SignatureSystem
    } else if is_system {
        PermissionKind::System
    } else if package.is_empty() {
        PermissionKind::Unknown
    } else {
        PermissionKind::Custom
    };
    Ok(Permission {
        name,
        short_name,
        package,
        kind,
        dangerous,
        signature,
    })
}

impl FromStr for Permission {
    type Err = PermissionError;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        parse_permission(s)
    }
}

impl fmt::Display for Permission {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.name)
    }
}

/// Parse many permissions, collecting errors instead of failing fast.
pub fn parse_permissions<I, S>(inputs: I) -> (Vec<Permission>, Vec<PermissionError>)
where
    I: IntoIterator<Item = S>,
    S: AsRef<str>,
{
    let mut ok = Vec::new();
    let mut errors = Vec::new();
    let mut seen = BTreeSet::new();
    for input in inputs {
        match parse_permission(input.as_ref()) {
            Ok(permission) => {
                if seen.insert(permission.name.clone()) {
                    ok.push(permission);
                }
            }
            Err(error) => errors.push(error),
        }
    }
    ok.sort_by(|a, b| a.name.cmp(&b.name));
    (ok, errors)
}

/// Extract every permission declared in an AndroidManifest XML document.
///
/// This is intentionally a tag scanner, not a full XML parser: it looks at
/// `<uses-permission ...>` and `<permission ...>` tags, which is all a
/// manifest audit needs, and is immune to entity tricks because it never
/// expands anything.  Comments are skipped, quoted and unquoted names are
/// both accepted, and tags may span several lines.
pub fn scan_manifest_permissions(text: &str) -> Vec<Permission> {
    let mut found = Vec::new();
    let mut seen = BTreeSet::new();
    let mut rest = text;

    while let Some(open) = rest.find('<') {
        let after = &rest[open..];
        let Some(close) = after.find('>') else { break };
        let tag = &after[1..close];
        rest = &after[close + 1..];

        // Skip comments and declarations outright.
        if tag.starts_with('!') || tag.starts_with('?') {
            continue;
        }
        let lower = tag.trim_start().to_ascii_lowercase();
        let is_permission_tag = lower.starts_with("uses-permission")
            || lower.starts_with("permission")
            || lower.starts_with("uses-permission-sdk-23")
            || lower.starts_with("uses-permission-sdk-m");
        if !is_permission_tag {
            continue;
        }
        let Some(position) = lower.find("android:name") else {
            continue;
        };
        let mut value = tag[position + "android:name".len()..].trim_start();
        value = value.strip_prefix('=').unwrap_or(value).trim_start();
        let candidate = if let Some(inner) = value.strip_prefix('"') {
            inner.split('"').next().unwrap_or("")
        } else if let Some(inner) = value.strip_prefix('\'') {
            inner.split('\'').next().unwrap_or("")
        } else {
            value.split_whitespace().next().unwrap_or("")
        };
        if let Ok(permission) = parse_permission(candidate) {
            if seen.insert(permission.name.clone()) {
                found.push(permission);
            }
        }
    }
    found.sort_by(|a, b| a.name.cmp(&b.name));
    found
}

/// Parse an `aapt dump permissions` transcript and return every permission.
pub fn parse_aapt_permissions(text: &str) -> Vec<Permission> {
    let mut found = Vec::new();
    let mut seen = BTreeSet::new();
    for line in text.lines() {
        let line = line.trim();
        let candidate = if let Some(rest) = line.strip_prefix("uses-permission:") {
            rest.trim().strip_prefix("name=").unwrap_or(rest.trim())
        } else if let Some(rest) = line.strip_prefix("permission:") {
            // aapt prints "permission: name='...' protectionLevel=..."
            let rest = rest.trim();
            let name = rest.strip_prefix("name=").unwrap_or(rest);
            name.split_whitespace().next().unwrap_or("")
        } else if line.starts_with("android.permission.") {
            line
        } else {
            continue;
        };
        if let Ok(permission) = parse_permission(candidate) {
            if seen.insert(permission.name.clone()) {
                found.push(permission);
            }
        }
    }
    found.sort_by(|a, b| a.name.cmp(&b.name));
    found
}

/// Parse a protection level such as `signature|privileged`.
///
/// Returns the flags lowercased, deduplicated and trimmed.  `normal` on its
/// own is valid; an empty string yields an empty vector.
pub fn parse_protection_level(level: &str) -> Vec<String> {
    let mut flags: Vec<String> = level
        .split('|')
        .map(|part| part.trim().to_ascii_lowercase())
        .filter(|part| !part.is_empty())
        .collect();
    flags.dedup();
    flags
}

/// True when a protection level is effectively "normal" (auto-granted).
pub fn is_normal_protection_level(level: &str) -> bool {
    let flags = parse_protection_level(level);
    !flags.is_empty()
        && flags.iter().any(|f| f == "normal")
        && !flags.iter().any(|f| f == "signature" || f == "signatureorsystem")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn parses_full_system_name() {
        let permission = parse_permission("android.permission.CAMERA").unwrap();
        assert_eq!(permission.name, "android.permission.CAMERA");
        assert_eq!(permission.short_name, "CAMERA");
        assert_eq!(permission.package, "android");
        assert_eq!(permission.kind, PermissionKind::DangerousSystem);
        assert!(permission.dangerous);
    }

    #[test]
    fn qualifies_short_names() {
        assert_eq!(
            parse_permission("CAMERA").unwrap().name,
            "android.permission.CAMERA"
        );
        assert_eq!(
            parse_permission("permission.SEND_SMS").unwrap().name,
            "android.permission.SEND_SMS"
        );
        assert_eq!(
            parse_permission("Manifest.permission.READ_CONTACTS")
                .unwrap()
                .name,
            "android.permission.READ_CONTACTS"
        );
    }

    #[test]
    fn strips_quotes_and_aapt_prefix() {
        let permission = parse_permission("uses-permission: name='android.permission.READ_SMS'").unwrap();
        assert_eq!(permission.name, "android.permission.READ_SMS");
        let quoted = parse_permission("\"android.permission.CAMERA\",").unwrap();
        assert_eq!(quoted.name, "android.permission.CAMERA");
    }

    #[test]
    fn parses_kotlin_array_syntax() {
        let permission = parse_permission("arrayOf(Manifest.permission.CAMERA)").unwrap();
        assert_eq!(permission.name, "android.permission.CAMERA");
    }

    #[test]
    fn detects_custom_permissions() {
        let permission = parse_permission("com.example.vuln.INBOX_READ").unwrap();
        assert_eq!(permission.kind, PermissionKind::Custom);
        assert_eq!(permission.package, "com.example");
        assert!(!permission.dangerous);
    }

    #[test]
    fn rejects_invalid_input() {
        assert_eq!(parse_permission(""), Err(PermissionError::Empty));
        assert_eq!(parse_permission("   "), Err(PermissionError::Empty));
        assert!(matches!(
            parse_permission("android.permission.CAMERA; DROP TABLE"),
            Err(PermissionError::InvalidCharacters(_))
        ));
        assert!(matches!(
            parse_permission(&"a".repeat(MAX_PERMISSION_LEN + 1)),
            Err(PermissionError::TooLong(_))
        ));
        assert!(matches!(
            parse_permission("1234.CAMERA"),
            Err(PermissionError::NotAPermission(_))
        ));
    }

    #[test]
    fn signature_permissions() {
        let permission = parse_permission("android.permission.WRITE_SECURE_SETTINGS").unwrap();
        assert!(permission.signature);
        assert_eq!(permission.kind, PermissionKind::SignatureSystem);
    }

    #[test]
    fn parse_many_dedupes() {
        let (ok, errors) = parse_permissions([
            "android.permission.CAMERA",
            "CAMERA",
            "",
            "com.example.CUSTOM",
        ]);
        assert_eq!(ok.len(), 2, "duplicates must collapse: {ok:?}");
        assert_eq!(errors.len(), 1);
        assert_eq!(ok[0].name, "android.permission.CAMERA");
        assert_eq!(ok[1].name, "com.example.CUSTOM");
    }

    #[test]
    fn aapt_transcript() {
        let text = "package: com.example.vuln\n\nuses-permission: name='android.permission.SEND_SMS'\nuses-permission: name='android.permission.CAMERA'\npermission: name='com.example.vuln.ADMIN' protectionLevel=signature\n";
        let permissions = parse_aapt_permissions(text);
        assert_eq!(permissions.len(), 3);
        assert_eq!(permissions[0].name, "android.permission.CAMERA");
        assert_eq!(permissions[2].name, "com.example.vuln.ADMIN");
    }

    #[test]
    fn protection_levels() {
        assert_eq!(
            parse_protection_level("signature|privileged"),
            vec!["signature", "privileged"]
        );
        assert!(is_normal_protection_level("normal"));
        assert!(is_normal_protection_level("NORMAL"));
        assert!(is_normal_protection_level("normal|instant"));
        assert!(!is_normal_protection_level("signature|normal"));
        assert!(!is_normal_protection_level("dangerous"));
        assert!(!is_normal_protection_level(""));
    }
}

#[cfg(test)]
mod scan_manifest_tests {
    use super::*;

    const MANIFEST: &str = r#"<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.x">
    <uses-permission android:name="android.permission.SEND_SMS"/>
    <uses-permission
        android:name="android.permission.CAMERA" />
    <permission android:name="com.x.ADMIN" android:protectionLevel="normal"/>
    <uses-permission android:name="ANOTHER_OK" />
    <application android:name=".App"/>
</manifest>
"#;

    #[test]
    fn finds_manifest_permissions() {
        let found = scan_manifest_permissions(MANIFEST);
        let names: Vec<&str> = found.iter().map(|p| p.name.as_str()).collect();
        // Bare names are qualified into the android namespace, which is the
        // documented behaviour of parse_permission().
        assert_eq!(names, vec![
            "android.permission.ANOTHER_OK",
            "android.permission.CAMERA",
            "android.permission.SEND_SMS",
            "com.x.ADMIN",
        ]);
    }

    #[test]
    fn ignores_non_permission_tags() {
        let found = scan_manifest_permissions(
            "<manifest><application android:name=\"x\"/></manifest>",
        );
        assert!(found.is_empty());
    }

    #[test]
    fn ignores_comments() {
        let found = scan_manifest_permissions(
            "<manifest><!-- <uses-permission android:name=\"A.B\"/> --></manifest>",
        );
        assert!(found.is_empty(), "comment must not be parsed: {found:?}");
    }

    #[test]
    fn handles_two_tags_on_one_line() {
        let found = scan_manifest_permissions(
            "<manifest><uses-permission android:name=\"A.B\"/><uses-permission android:name=\"C.D\"/></manifest>",
        );
        let names: Vec<&str> = found.iter().map(|p| p.name.as_str()).collect();
        assert_eq!(names, vec!["A.B", "C.D"]);
    }

    #[test]
    fn protects_against_duplicates() {
        let found = scan_manifest_permissions(
            "<manifest><uses-permission android:name=\"A.B\"/>\
             <uses-permission android:name=\"A.B\"/></manifest>",
        );
        assert_eq!(found.len(), 1);
    }
}
