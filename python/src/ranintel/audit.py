"""Append-only audit records for every recommendation/action."""

from __future__ import annotations

from ranintel.schemas import AuditRecord


def audit_record(action: str, subject: str, detail: str) -> AuditRecord:
    return AuditRecord(action=action, subject=subject, detail=detail)
