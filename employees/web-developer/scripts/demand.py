"""Audit a normalized keyword map without combining incompatible volume metrics."""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

FIELDS = "query,source,market,period,metric,volume,intent,cluster,url,decision,evidence".split(",")


def audit(path):
    errors, warnings = [], []
    destinations = defaultdict(set)
    clusters = defaultdict(set)
    targets = defaultdict(set)
    seen = set()
    count = 0
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        if rows.fieldnames != FIELDS:
            raise ValueError("Expected columns: " + ",".join(FIELDS))
        for line, row in enumerate(rows, 2):
            count += 1
            if None in row or None in row.values():
                errors.append(f"Row {line}: incorrect column count")
                continue
            r = {k: " ".join(v.split()) for k, v in row.items()}
            key = tuple(r[k].casefold() for k in FIELDS[:5])
            if key in seen:
                errors.append(f"Row {line}: duplicate observation")
            seen.add(key)
            if not all(key) or not r["evidence"]:
                errors.append(f"Row {line}: missing source context")
            if not r["volume"]:
                warnings.append(f"Row {line}: unknown volume")
            elif not r["volume"].isascii() or not r["volume"].isdigit():
                errors.append(f"Row {line}: use a nonnegative integer or leave volume blank")
            if r["decision"] == "exclude":
                if r["url"]:
                    errors.append(f"Row {line}: excluded query has a target")
                continue
            if r["decision"] == "review":
                warnings.append(f"Row {line}: decision pending")
                continue
            url = urlsplit(r["url"])
            if (r["decision"] != "include" or not r["intent"] or not r["cluster"]
                    or url.scheme not in ("http", "https") or not url.hostname
                    or "?" in r["url"] or "#" in r["url"] or " " in r["url"]):
                errors.append(f"Row {line}: incomplete or invalid mapping")
                continue
            group = (key[2], r["cluster"].casefold())
            destinations[group].add(r["url"])
            clusters[(key[2], r["url"])].add(group)
            targets[(key[2], key[0], r["intent"].casefold())].add(r["url"])
    if not count:
        raise ValueError("Empty keyword map")
    for mapping, message in [(destinations, "Cluster split across URLs"),
                             (targets, "Query and intent split across URLs")]:
        for group, values in mapping.items():
            if len(values) > 1:
                errors.append(f"{message}: {group}")
    for group, values in clusters.items():
        if len(values) > 1:
            warnings.append(f"Review merged clusters: {group}")
    if not destinations:
        errors.append("No mapped clusters")
    return dict(status="FAIL" if errors else "WARN" if warnings else "PASS",
                rows=count, clusters=len(destinations), errors=errors, warnings=warnings)


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage: python3 demand.py demand.csv")
        result = audit(sys.argv[1])
    except (OSError, ValueError, csv.Error) as exc:
        result = dict(status="BLOCKED", errors=[str(exc)])
    print(json.dumps(result, indent=2))
    sys.exit({"PASS": 0, "FAIL": 1, "BLOCKED": 2, "WARN": 3}[result["status"]])
