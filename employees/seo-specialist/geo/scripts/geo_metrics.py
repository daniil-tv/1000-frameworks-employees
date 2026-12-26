"""Calculate descriptive GEO metrics from verified JSONL; no network."""
import argparse
import json
from collections import Counter, defaultdict
from urllib.parse import urlsplit

def calculate(rows):
    groups = defaultdict(lambda: {"attempts": 0, "valid": 0, "errors": 0, "no_answer": 0, "mentions": Counter(), "recommendations": Counter(), "domains": Counter()})
    seen = set()
    for row in rows:
        rid = row["response_id"]
        if not isinstance(rid, str) or not rid or rid in seen:
            raise ValueError("Missing or duplicate response_id")
        seen.add(rid)
        key = tuple(row[k] for k in ("platform", "mode", "cluster_id"))
        g = groups[key]
        g["attempts"] += 1
        status = row["status"]
        if status not in ("ok", "no_answer", "error"):
            raise ValueError("Unknown status")
        for field in ("mentions", "recommendations", "citations"):
            if not isinstance(row[field], list) or not all(isinstance(v, str) and v for v in row[field]):
                raise ValueError("Invalid array: " + field)
        if status != "ok":
            if any(row[k] for k in ("mentions", "recommendations", "citations")):
                raise ValueError("Non-answer must have empty labels")
            g["errors" if status == "error" else "no_answer"] += 1
            continue
        mentions, recs = set(row["mentions"]), set(row["recommendations"])
        if not recs <= mentions:
            raise ValueError("Recommendations must be mentions")
        hosts = set()
        for u in row["citations"]:
            parsed = urlsplit(u)
            if parsed.scheme not in ("https", "http") or not parsed.hostname:
                raise ValueError("Invalid citation URL")
            hosts.add(parsed.hostname.lower())
        g["valid"] += 1
        g["mentions"].update(mentions)
        g["recommendations"].update(recs)
        g["domains"].update(hosts)
    result = []
    for key, g in sorted(groups.items()):
        n = g["valid"]
        non_error = g["attempts"] - g["errors"]
        result.append(dict(zip(("platform", "mode", "cluster_id"), key)) | {k: g[k] for k in ("attempts", "valid", "errors", "no_answer")} | {"availability": n/non_error if non_error else None} | {k: {v: {"count": c, "rate": c/n} for v,c in sorted(g[k].items())} for k in ("mentions", "recommendations", "domains")})
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("--output")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as f:
        result = calculate(json.loads(line) for line in f if line.strip())
    out = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out+"\n")
    else:
        print(out)
if __name__ == "__main__":
    main()
