"""Offline contract exercise with a caller-supplied, authoritative job snapshot."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "contracts/job-event.schema.json").read_text(encoding="utf-8"))
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def review(event, job, seen):
    """Classify a delivery without executing work or contacting a queue."""
    if not VALIDATOR.is_valid(event):
        return "invalid_event"
    if job is None:
        return "job_missing"
    if any(job.get(key) != event[key] for key in ("tenant_id", "job_id", "actor_sub")):
        return "owner_mismatch"
    if job.get("tenant_active") is not True:
        return "inactive_tenant"
    key = (event["tenant_id"], event["event_id"])
    if key in seen:
        return "duplicate" if seen[key] == event else "event_conflict"
    seen[key] = event.copy()
    return "eligible"


if __name__ == "__main__":
    sample = json.loads((ROOT / "examples/replay.json").read_text(encoding="utf-8"))
    ledger = {}
    event, job = sample["event"], sample["job"]
    print(json.dumps({
        "first": review(event, job, ledger),
        "retry": review(event, job, ledger),
        "different_tenant": review(event, {**job, "tenant_id": "other"}, ledger),
        "inactive": review(event, {**job, "tenant_active": False}, ledger),
    }, indent=2))
