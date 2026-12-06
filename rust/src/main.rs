//! permguard CLI - normalize and classify Android permission strings.
//!
//! ```text
//! permguard parse CAMERA
//! permguard parse --json android.permission.SEND_SMS
//! permguard dump < aapt-dump-permissions.txt
//! permguard check "signature|normal"          # exit 1 when effectively normal
//! echo "CAMERA, SEND_SMS" | permguard scan --stdin
//! ```
//!
//! Exit codes: 0 = ok, 1 = check failed (effectively normal protection level),
//! 2 = usage or parse error.

use std::io::{self, BufRead, Read};
use std::process::ExitCode;

use permguard::{
    is_normal_protection_level, parse_aapt_permissions, parse_permission, parse_permissions,
    parse_protection_level, scan_manifest_permissions, Permission,
};

const VERSION: &str = env!("CARGO_PKG_VERSION");

fn usage() -> ExitCode {
    eprintln!(
        "usage: permguard <command> [args]\n\
         \n\
         commands:\n\
         \x20 parse <permission>...      normalize and classify permissions\n\
         \x20 dump                       parse 'aapt dump permissions' from stdin\n\
         \x20 scan [file...]             scan text files/stdin for permissions\n\
         \x20 check <protectionLevel>    exit 1 if the level is effectively 'normal'\n\
         \x20 version                    print the version\n\
         \n\
         flags: --json  emit JSON instead of text\n\
         exit codes: 0 ok, 1 check failed, 2 error"
    );
    ExitCode::from(2)
}

fn json_escape(input: &str) -> String {
    let mut out = String::with_capacity(input.len() + 2);
    for c in input.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out
}

fn permission_json(permission: &Permission) -> String {
    format!(
        "{{\"name\":\"{}\",\"short_name\":\"{}\",\"package\":\"{}\",\
         \"kind\":\"{}\",\"dangerous\":{},\"signature\":{}}}",
        json_escape(&permission.name),
        json_escape(&permission.short_name),
        json_escape(&permission.package),
        permission.kind.as_str(),
        permission.dangerous,
        permission.signature
    )
}

fn permissions_json(permissions: &[Permission]) -> String {
    let items: Vec<String> = permissions.iter().map(permission_json).collect();
    format!("{{\"permissions\":[{}]}}", items.join(","))
}

fn print_permission(permission: &Permission, json: bool) {
    if json {
        println!("{}", permission_json(permission));
        return;
    }
    println!(
        "{:<44} {:<16} dangerous={:<5} signature={:<5} pkg={}",
        permission.name,
        permission.kind.as_str(),
        permission.dangerous,
        permission.signature,
        permission.package
    );
}

fn cmd_parse(args: &[String], json: bool) -> ExitCode {
    if args.is_empty() {
        return usage();
    }
    let mut failures = 0;
    for arg in args {
        match parse_permission(arg) {
            Ok(permission) => print_permission(&permission, json),
            Err(error) => {
                eprintln!("permguard: {arg}: {error}");
                failures += 1;
            }
        }
    }
    if failures > 0 {
        return ExitCode::from(2);
    }
    ExitCode::SUCCESS
}

fn cmd_dump(json: bool) -> ExitCode {
    let mut text = String::new();
    if let Err(error) = io::stdin().read_to_string(&mut text) {
        eprintln!("permguard: cannot read stdin: {error}");
        return ExitCode::from(2);
    }
    let permissions = parse_aapt_permissions(&text);
    if json {
        println!("{}", permissions_json(&permissions));
    } else {
        for permission in &permissions {
            print_permission(permission, false);
        }
        eprintln!("permguard: {} permission(s)", permissions.len());
    }
    ExitCode::SUCCESS
}

fn cmd_scan(files: &[String], json: bool) -> ExitCode {
    let mut inputs: Vec<String> = Vec::new();
    // XML manifests need the tag-aware scanner; plain text (permission lists,
    // aapt dumps) is one-name-per-line.  Both may be mixed on one command
    // line, so collect the XML permissions up front.
    let mut manifest_permissions: Vec<Permission> = Vec::new();
    if files.is_empty() {
        let stdin = io::stdin();
        for line in stdin.lock().lines() {
            match line {
                Ok(line) => inputs.push(line),
                Err(error) => {
                    eprintln!("permguard: cannot read stdin: {error}");
                    return ExitCode::from(2);
                }
            }
        }
    } else {
        for file in files {
            match std::fs::read_to_string(file) {
                Ok(content) => {
                    let looks_like_xml = file.to_ascii_lowercase().ends_with(".xml")
                        || content.trim_start().starts_with("<?xml")
                        || content.contains("<manifest");
                    if looks_like_xml {
                        manifest_permissions.extend(scan_manifest_permissions(&content));
                    } else {
                        inputs.extend(content.lines().map(str::to_string));
                    }
                }
                Err(error) => {
                    eprintln!("permguard: cannot read {file}: {error}");
                    return ExitCode::from(2);
                }
            }
        }
    }
    let (mut permissions, mut errors) = parse_permissions(&inputs);
    if !manifest_permissions.is_empty() {
        let (_, manifest_errors) = parse_permissions(
            manifest_permissions.iter().map(|p| p.name.clone()),
        );
        errors.extend(manifest_errors);
        permissions.extend(manifest_permissions);
        permissions.sort_by(|a, b| a.name.cmp(&b.name));
        permissions.dedup_by(|a, b| a.name == b.name);
    }
    if json {
        println!("{}", permissions_json(&permissions));
    } else {
        for permission in &permissions {
            print_permission(permission, false);
        }
        eprintln!(
            "permguard: {} permission(s), {} rejected line(s)",
            permissions.len(),
            errors.len()
        );
    }
    ExitCode::SUCCESS
}

fn cmd_check(level: Option<&String>, json: bool) -> ExitCode {
    let Some(level) = level else {
        return usage();
    };
    let flags = parse_protection_level(level);
    let weak = is_normal_protection_level(level);
    if json {
        println!(
            "{{\"protection_level\":\"{}\",\"flags\":[{}],\"effectively_normal\":{}}}",
            json_escape(level),
            flags
                .iter()
                .map(|f| format!("\"{}\"", json_escape(f)))
                .collect::<Vec<_>>()
                .join(","),
            weak
        );
    } else {
        println!(
            "{level}: flags=[{}] effectively_normal={weak}",
            flags.join(",")
        );
    }
    if weak {
        ExitCode::from(1)
    } else {
        ExitCode::SUCCESS
    }
}

fn main() -> ExitCode {
    let mut args: Vec<String> = std::env::args().skip(1).collect();
    if args.is_empty() {
        return usage();
    }
    let json = args.iter().any(|a| a == "--json");
    args.retain(|a| a != "--json");
    if args.is_empty() {
        return usage();
    }
    let command = args.remove(0);
    match command.as_str() {
        "parse" => cmd_parse(&args, json),
        "dump" => cmd_dump(json),
        "scan" => cmd_scan(&args, json),
        "check" => cmd_check(args.first(), json),
        "version" | "--version" | "-V" => {
            println!("permguard {VERSION}");
            ExitCode::SUCCESS
        }
        "help" | "--help" | "-h" => usage(),
        other => {
            eprintln!("permguard: unknown command '{other}'");
            usage()
        }
    }
}
