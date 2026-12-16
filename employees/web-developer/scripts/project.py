"""Private project ledger and static release preflight. Never deploys."""
import argparse
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from .check_site import check
else:
    from check_site import check

STAGES = {
    "01-intake": "Confirm audience, conversion, markets, scope and baseline.",
    "02-facts": "Verify source dates, terms, claims and unresolved conflicts.",
    "03-demand": "Validate query sources, geography, intent and buyer questions.",
    "04-urls": "Review route ownership, navigation, redirects and exclusions.",
    "05-architecture": "Prove reproducibility, content updates and rollback.",
    "06-copy": "Review factual support, unique value and next actions.",
    "07-design": "Review representative mobile and desktop pages with real copy.",
    "08-components": "Test components, accessibility, edge cases and scripts.",
    "09-generation": "Compare registry, generated routes, sitemap and crawl.",
    "10-integrations": "Verify conversion paths and event delivery in a test environment.",
    "11-preflight": "Review release scope, browser evidence and rollback target.",
    "11-live": "Check deployed URLs, index controls, redirects and conversions.",
    "12-measure": "Compare outcomes against baseline and record the next experiment.",
}
PRE = list(STAGES)[:-2]


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fingerprint(folder, build):
    if not build.is_dir() or build.is_symlink():
        raise ValueError("Supply a regular build directory")
    digest = hashlib.sha256()
    digest.update(sha(folder / "registry.json").encode())
    for path in sorted(build.rglob("*")):
        if path.is_symlink():
            raise ValueError("Use a self-contained build without symlinks")
        if path.is_file():
            digest.update(path.relative_to(build).as_posix().encode() + b"\0")
            digest.update(sha(path).encode())
    return digest.hexdigest()


def init(folder):
    folder.mkdir(parents=True, exist_ok=False)
    (folder / "evidence").mkdir()
    data = {"goal": "", "market": "", "conversion": "", "revision": "", "reviewed_build": "",
            "reviews": {key: {"status": "BLOCKED", "evidence": "", "revision": "",
                              "reviewer": "", "observed": "", "utc": ""}
                        for key in STAGES}}
    (folder / "project.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    (folder / "registry.json").write_text("[]\n", encoding="utf-8")
    return {"status": "INITIALIZED", "next": STAGES["01-intake"]}


def review(folder):
    data = json.loads((folder / "project.json").read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("reviews"), dict):
        raise ValueError("Invalid project ledger")
    missing = [k for k in ("goal", "market", "conversion", "revision")
               if not isinstance(data.get(k), str) or not data[k].strip()]
    issues = {}
    evidence = {}
    for key in STAGES:
        row = data["reviews"].get(key)
        if not isinstance(row, dict) or row.get("status") != "PASS":
            issues[key] = "Review incomplete"
            continue
        if not all(isinstance(row.get(k), str) and row[k].strip()
                   for k in ("reviewer", "observed", "utc", "evidence", "revision")):
            issues[key] = "Incomplete evidence record"
            continue
        if row["revision"] != data.get("revision"):
            issues[key] = "Stale review"
            continue
        file = (folder / "evidence" / row["evidence"]).resolve()
        if not file.is_relative_to(folder.resolve() / "evidence") or not file.is_file() or not file.stat().st_size:
            issues[key] = "Missing or invalid evidence file"
            continue
        evidence[key] = sha(file)
    first = next(iter(issues), None)
    return dict(status="BLOCKED" if missing or issues else "RECORDED",
                revision=data.get("revision"), missing=missing, issues=issues,
                evidence_sha256=evidence, next=STAGES["01-intake"] if missing else STAGES.get(first))


def preflight(folder, build):
    result = review(folder)
    registry = folder / "registry.json"
    result["registry_sha256"] = sha(registry)
    result["build_sha256"] = fingerprint(folder, build)
    result["static"] = check(registry, build, full=True)
    if fingerprint(folder, build) != result["build_sha256"]:
        raise ValueError("Build changed during inspection")
    ledger = json.loads((folder / "project.json").read_text(encoding="utf-8"))
    if ledger.get("reviewed_build") != result["build_sha256"]:
        result["issues"]["11-preflight"] = "Build fingerprint missing or stale"
        result["next"] = STAGES[next(iter(sorted(result["issues"])))]
    state = result["static"]["status"]
    if state == "PASS":
        if result["missing"] or any(key in result["issues"] for key in PRE):
            state = "BLOCKED"
        else:
            state = "READY_FOR_OWNER_REVIEW"
            result["next"] = "Verify release authorization before any deployment."
    else:
        result["next"] = "Resolve static findings and repeat preflight."
    result["status"] = state
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["init", "status", "preflight"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("build", type=Path, nargs="?")
    args = parser.parse_args()
    try:
        if args.action == "init":
            report = init(args.folder)
        elif args.action == "status":
            report = review(args.folder)
        elif args.build is None:
            raise ValueError("Supply the local build directory")
        else:
            report = preflight(args.folder, args.build)
    except (OSError, ValueError, ET.ParseError) as exc:
        report = {"status": "BLOCKED", "reason": str(exc)}
    report["utc"] = utc()
    print(json.dumps(report, indent=2))
    sys.exit({"BLOCKED": 2, "FAIL": 1, "WARN": 3}.get(report["status"], 0))
