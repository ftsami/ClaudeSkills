"""Offline completeness check. No network or ticket writes."""
import json
import sys
from datetime import date
from pathlib import Path

def queue(rows, today):
    if not isinstance(rows, list):
        raise ValueError("Expected a list")
    seen = set()
    result = []
    for row in rows:
        if not isinstance(row, dict) or any(not isinstance(v, str) for v in row.values()):
            raise ValueError("Expected a record with string fields")
        r = {k: v.strip() for k, v in row.items()}
        key = r.get("id", "")
        if not key or key.casefold() in seen:
            raise ValueError("Missing or duplicate ID")
        seen.add(key.casefold())
        due = date.fromisoformat(r["due"]) if r.get("due") else None
        expiry = date.fromisoformat(r["expiry"]) if r.get("expiry") else None
        missing = [k for k in ("owner", "due") if not r.get(k)]
        if r.get("retest", "") not in ("", "pass", "fail"):
            raise ValueError("Invalid retest")
        if r.get("retest") == "fail" or (expiry and expiry <= today):
            status = "reopen"
        elif missing:
            status = "assign"
        elif expiry or r.get("approver"):
            missing.extend(k for k in ("expiry", "approver") if not r.get(k))
            status = "review exception" if missing else "exception open"
        else:
            missing.extend(k for k in ("change", "deployment", "retest", "test_record", "reviewer") if not r.get(k))
            status = "verify" if missing else "ready for review"
        result.append(dict(id=key, owner=r.get("owner",""), due=str(due or ""),
                           overdue=bool(due and due < today), status=status, missing=missing))
    return sorted(result, key=lambda x: (not x["overdue"], x["due"] or "9999", x["id"]))

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 check.py sample.json YYYY-MM-DD")
    print(json.dumps(queue(json.loads(Path(sys.argv[1]).read_text(encoding="utf8")),
                           date.fromisoformat(sys.argv[2])), indent=2))
