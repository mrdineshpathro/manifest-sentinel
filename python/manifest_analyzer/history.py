"""SQLite scan history.

The schema lives in ``sql/schema.sql`` and the reporting queries in
``sql/queries.sql`` (both are also embedded below so the module works when
the package is copied without the repository around it).  Import uses only
``INSERT``/``SELECT`` statements on the connection; a scanned APK is never
modified.

Usage::

    history = HistoryStore("reports/history.db")
    history.record(scan_result)
    runs = history.recent_runs(limit=10)
    history.close()
"""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .severity import Finding, ScanResult, Severity

__all__ = ["HistoryError", "HistoryStore", "SCHEMA_SQL"]

REPO_ROOT = Path(__file__).resolve().parents[2]

SCHEMA_SQL = """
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
"""


class HistoryError(RuntimeError):
    pass


@dataclass
class ScanRecord:
    id: int
    target: str
    package: str | None
    scanned_at: str
    findings: int
    critical: int
    high: int
    medium: int
    low: int
    info: int

    @classmethod
    def from_row(cls, row: sqlite3.Row) -> "ScanRecord":
        return cls(
            id=row["id"],
            target=row["target"],
            package=row["package"],
            scanned_at=row["scanned_at"],
            findings=row["findings"],
            critical=row["critical"],
            high=row["high"],
            medium=row["medium"],
            low=row["low"],
            info=row["info"],
        )


class HistoryStore:
    """Thin sqlite3 wrapper for the scan history database."""

    def __init__(self, path: str | Path) -> None:
        self.path = str(path)
        if self.path != ":memory:":
            directory = Path(self.path).expanduser().resolve().parent
            directory.mkdir(parents=True, exist_ok=True)
        try:
            self.conn = sqlite3.connect(self.path)
            self.conn.row_factory = sqlite3.Row
            self.conn.executescript(SCHEMA_SQL)
            _migrate(self.conn)
        except sqlite3.Error as exc:
            raise HistoryError(f"cannot open history database {self.path}: {exc}") from exc

    # -- writes ------------------------------------------------------
    def record(self, result: ScanResult) -> int:
        counts = result.counts()
        meta = result.metadata or {}
        summary = {
            "rule_engine": meta.get("rule_engine"),
            "tokenizer": meta.get("tokenizer"),
            "rule_pack_version": meta.get("rule_pack_version"),
            "source_kind": meta.get("source_kind"),
            "warnings": result.warnings,
        }
        try:
            with self.conn:
                cur = self.conn.execute(
                    """
                    INSERT INTO scans (target, target_sha256, package, version_code,
                        version_name, scanned_at, duration_ms, exit_code, tool_version,
                        critical, high, medium, low, info, findings, summary, metadata_json)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        result.target,
                        meta.get("target_sha256") or meta.get("manifest_sha256") or "",
                        result.package,
                        result.version_code,
                        result.version_name,
                        result.finished_at,
                        result.duration_ms,
                        result.exit_code,
                        "1.0.0",
                        counts["Critical"],
                        counts["High"],
                        counts["Medium"],
                        counts["Low"],
                        counts["Info"],
                        len(result.findings),
                        json.dumps(summary),
                        json.dumps(meta, default=str),
                    ),
                )
                scan_id = int(cur.lastrowid)
                self.conn.executemany(
                    """
                    INSERT OR IGNORE INTO findings (scan_id, rule_id, title, severity,
                        subject, evidence, description, recommendation, cwe,
                        reference, hash)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    [
                        (
                            scan_id,
                            f.rule_id,
                            f.title,
                            f.severity.value,
                            f.subject,
                            f.evidence,
                            f.description,
                            f.recommendation,
                            f.cwe,
                            f.reference,
                            f.hash,
                        )
                        for f in result.findings
                    ],
                )
            return scan_id
        except sqlite3.Error as exc:
            raise HistoryError(f"cannot record scan: {exc}") from exc

    # -- reads -------------------------------------------------------
    def recent_runs(self, limit: int = 20) -> list[ScanRecord]:
        cur = self.conn.execute(
            "SELECT id, target, package, scanned_at, findings, critical, high, "
            "medium, low, info FROM scans ORDER BY id DESC LIMIT ?",
            (int(limit),),
        )
        return [ScanRecord.from_row(row) for row in cur.fetchall()]

    def findings_for_scan(self, scan_id: int) -> list[Finding]:
        cur = self.conn.execute(
            "SELECT rule_id, title, severity, subject, evidence, description, "
            "recommendation, cwe, reference, hash FROM findings "
            "WHERE scan_id = ? ORDER BY id",
            (int(scan_id),),
        )
        return [
            Finding(
                rule_id=row["rule_id"],
                title=row["title"],
                severity=Severity.parse(row["severity"]),
                description=row["description"] or "",
                recommendation=row["recommendation"] or "",
                cwe=row["cwe"] or "",
                subject=row["subject"],
                evidence=row["evidence"] or "",
                reference=row["reference"] or "",
                hash=row["hash"],
            )
            for row in cur.fetchall()
        ]

    def top_rules(self, limit: int = 10) -> list[dict[str, Any]]:
        cur = self.conn.execute(
            """
            SELECT rule_id, severity, COUNT(*) AS occurrences,
                   COUNT(DISTINCT scan_id) AS scans
            FROM findings
            GROUP BY rule_id, severity
            ORDER BY occurrences DESC, rule_id
            LIMIT ?
            """,
            (int(limit),),
        )
        return [dict(row) for row in cur.fetchall()]

    def counts(self) -> dict[str, int]:
        cur = self.conn.execute("SELECT COUNT(*) AS scans FROM scans")
        scans = cur.fetchone()["scans"]
        cur = self.conn.execute("SELECT COUNT(*) AS findings FROM findings")
        findings = cur.fetchone()["findings"]
        return {"scans": int(scans), "findings": int(findings)}

    def close(self) -> None:
        try:
            self.conn.close()
        except sqlite3.Error:
            pass

    def __enter__(self) -> "HistoryStore":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()


_COLUMNS = {
    "target_sha256": "TEXT",
    "tool_version": "TEXT",
    "summary": "TEXT",
    "metadata_json": "TEXT",
}


def _migrate(conn: sqlite3.Connection) -> None:
    """Add columns introduced after the first schema version."""
    cur = conn.execute("PRAGMA table_info(scans)")
    existing = {row["name"] for row in cur.fetchall()}
    for column, kind in _COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE scans ADD COLUMN {column} {kind}")
    conn.commit()
