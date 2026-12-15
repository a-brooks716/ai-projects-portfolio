"""Synthetic, offline training demo; no live integrations or personal data."""
from datetime import datetime
from pathlib import Path
import json


def normalize(value):
    return " ".join(str(value or "").casefold().split())


def event_summary(records):
    accepted, review, seen = [], [], set()
    for index, row in enumerate(records):
        fields = [row.get(k) for k in ("title", "start", "venue", "city", "source")]
        if not all(isinstance(x, str) and x.strip() for x in fields):
            review.append({"index": index, "reason": "missing required field"})
            continue
        try:
            start = datetime.fromisoformat(row["start"])
            if start.utcoffset() is None:
                raise ValueError("timezone required")
        except ValueError:
            review.append({"index": index, "reason": "invalid or timezone-free start"})
            continue
        if not row["source"].startswith("https://"):
            review.append({"index": index, "reason": "source must be HTTPS; verify manually"})
            continue
        key = (normalize(row["title"]), start.timestamp(), normalize(row["venue"]), normalize(row["city"]))
        if key in seen:
            review.append({"index": index, "reason": "possible duplicate; verify source"})
            continue
        seen.add(key)
        accepted.append(row)
    return {"accepted_candidates": accepted, "review_queue": review,
            "note": "Candidate records only; URLs and availability are not verified."}


def rsvp_summary(records):
    valid, review, conflicts = {}, [], set()
    for index, row in enumerate(records):
        key = normalize(row.get("contact_code"))
        size = row.get("party_size")
        if not key or type(size) is not int or not 1 <= size <= 20:
            review.append({"index": index, "reason": "invalid contact code or party size"})
            continue
        if key in valid:
            if valid[key] != size:
                conflicts.add(key)
                review.append({"index": index, "reason": "conflicting request; owner must resolve"})
            else:
                review.append({"index": index, "reason": "duplicate request"})
            continue
        valid[key] = size
    accepted = {k: v for k, v in valid.items() if k not in conflicts}
    return {"submission_rows": len(records), "valid_distinct_requests": len(accepted),
            "requested_party_slots": sum(accepted.values()), "review_queue": review,
            "confirmed_guests": None, "actual_attendance": None}


def metric_summary(rows):
    # Treat missing values as missing, not zero; count coverage separately.
    result = {}
    for metric in ("delivered", "total_clicks", "unique_clicks", "website_sessions"):
        values = [row.get(metric) for row in rows]
        if any(v is not None and (type(v) is not int or v < 0) for v in values):
            raise ValueError(f"Invalid value for {metric}")
        known = [v for v in values if v is not None]
        result[metric] = {"known_sum": sum(known) if known else None,
                          "coverage": f"{len(known)}/{len(rows)}",
                          "complete_total": sum(known) if known and len(known) == len(rows) else None}
    result["note"] = "Sum of per-issue counts; not distinct people across issues. Clicks and sessions are separate metrics."
    return result


def main():
    data = json.loads(Path(__file__).with_name("synthetic-fixtures.json").read_text())
    print(json.dumps({"synthetic": True, "events": event_summary(data["events"]),
                      "rsvps": rsvp_summary(data["rsvps"]), "metrics": metric_summary(data["metrics"])}, indent=2))


if __name__ == "__main__":
    main()
