-- Android Manifest Analyzer -- SQLite scan history schema (version 1)
--
-- Every scan appends one row to `scans` and one row per finding to `findings`.
-- The scanner only ever writes: the analysed manifest or APK is opened
-- read-only and never modified.  Apply with:
--
--     sqlite3 reports/history.db < sql/schema.sql
--
-- (The history store in python/manifest_analyzer/history.py runs the same
-- statements on connect, so an empty database is created automatically.)

PRAGMA journal_mode = DELETE;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS scans (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    target        TEXT    NOT NULL,
    target_sha256 TEXT    NOT NULL,
    package       TEXT,
    version_code  TEXT,
    version_name  TEXT,
    scanned_at    TEXT    NOT NULL,
    duration_ms   INTEGER NOT NULL DEFAULT 0,
    exit_code     INTEGER NOT NULL,
    tool_version  TEXT    NOT NULL,
    critical      INTEGER NOT NULL DEFAULT 0,
    high          INTEGER NOT NULL DEFAULT 0,
    medium        INTEGER NOT NULL DEFAULT 0,
    low           INTEGER NOT NULL DEFAULT 0,
    info          INTEGER NOT NULL DEFAULT 0,
    findings      INTEGER NOT NULL DEFAULT 0,
    summary       TEXT,
    metadata_json TEXT
);

CREATE TABLE IF NOT EXISTS findings (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id       INTEGER NOT NULL REFERENCES scans(id) ON DELETE CASCADE,
    rule_id       TEXT    NOT NULL,
    title         TEXT    NOT NULL,
    severity      TEXT    NOT NULL CHECK (severity IN
                    ('Critical','High','Medium','Low','Info')),
    subject       TEXT    NOT NULL,
    evidence      TEXT,
    description   TEXT,
    recommendation TEXT,
    cwe           TEXT,
    reference     TEXT,
    hash          TEXT    NOT NULL,
    UNIQUE (scan_id, hash)
);

CREATE INDEX IF NOT EXISTS idx_findings_scan ON findings(scan_id);
CREATE INDEX IF NOT EXISTS idx_findings_rule ON findings(rule_id, severity);
CREATE INDEX IF NOT EXISTS idx_scans_package ON scans(package, scanned_at);
CREATE INDEX IF NOT EXISTS idx_scans_date ON scans(scanned_at);
