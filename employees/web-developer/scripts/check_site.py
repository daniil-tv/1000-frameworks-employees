"""Compare a local static build against its approved canonical URL list."""
from collections import defaultdict
import json
import re
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {key: [] for key in ("title", "h1", "description", "canonical")}
        self.active = None
        self.blocked = False

    def handle_starttag(self, tag, attrs):
        data = {k: (v or "").strip() for k, v in attrs}
        if tag in ("title", "h1"):
            self.active = tag
            self.fields[tag].append("")
        if tag == "link" and "canonical" in data.get("rel", "").lower().split():
            self.fields["canonical"].append(data.get("href", ""))
        if tag == "meta":
            name = data.get("name", "").lower()
            content = data.get("content", "")
            if name == "description":
                self.fields[name].append(content)
            if name in ("robots", "googlebot", "yandex", "bingbot"):
                self.blocked |= bool(re.search(r"\b(noindex|none)\b", content, re.I))

    def handle_endtag(self, tag):
        if tag == self.active:
            self.active = None

    def handle_data(self, data):
        if self.active:
            self.fields[self.active][-1] += data


def check(registry, root, full=False):
    root = Path(root).resolve()
    urls = json.loads(Path(registry).read_text(encoding="utf-8"))
    if not isinstance(urls, list) or not urls or not all(isinstance(u, str) for u in urls):
        raise ValueError("Expected a nonempty JSON list of URL strings")
    tree = ET.parse(root / "sitemap.xml").getroot()
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    if tree.tag != ns + "urlset":
        raise ValueError("Expected one standard sitemap urlset")
    listed = [(node.findtext(ns + "loc") or "").strip() for node in tree.findall(ns + "url")]
    errors = []
    for name, items in (("registry", urls), ("sitemap", listed)):
        if len(set(items)) != len(items):
            errors.append("Duplicate URL in " + name)
    for url in sorted(set(urls) - set(listed)):
        errors.append("Missing from sitemap: " + url)
    for url in sorted(set(listed) - set(urls)):
        errors.append("Unexpected sitemap URL: " + url)
    seen = set()
    html_read = 0
    pages = {}
    titles = defaultdict(list)
    if full:
        if __package__:
            from .inventory import Links, audit
        else:
            from inventory import Links, audit
    for url in urls:
        parts = urlsplit(url)
        if (parts.scheme not in ("https", "http") or not parts.hostname
                or "?" in url or "#" in url or not parts.path.endswith(("/", ".html"))):
            raise ValueError("Unsupported URL: " + url)
        path = root / parts.path.lstrip("/")
        if parts.path.endswith("/"):
            path /= "index.html"
        path = path.resolve()
        if not path.is_relative_to(root):
            raise ValueError("Path outside build directory")
        if path in seen:
            errors.append("Multiple URLs map to one file: " + url)
        seen.add(path)
        if not path.is_file():
            errors.append("Missing HTML: " + url)
            continue
        page = Page()
        source = path.read_text(encoding="utf-8")
        html_read += 1
        page.feed(source)
        page.close()
        for key, values in page.fields.items():
            if len(values) != 1 or not values[0].strip():
                errors.append(f"Expected one nonempty {key}: {url}")
            elif key == "canonical" and values[0] != url:
                errors.append("Canonical mismatch: " + url)
        if full:
            links = Links()
            links.feed(source)
            links.close()
            pages[url] = links
            for title in page.fields["title"]:
                titles[" ".join(title.casefold().split())].append(url)
        if page.blocked:
            errors.append("Indexing blocked by meta directive: " + url)
    extra = {}
    if full and len(pages) == len(urls):
        extra = audit(root, pages, titles, errors)
    state = "FAIL" if errors else "WARN" if extra.get("warnings") else "PASS"
    return dict(status=state, expected=len(urls), html_read=html_read, **extra,
                sitemap_entries=len(listed), errors=errors)


if __name__ == "__main__":
    try:
        full = sys.argv[1:2] == ["--full"]
        args = sys.argv[2:] if full else sys.argv[1:]
        if len(args) != 2:
            raise ValueError("Usage: python3 check_site.py [--full] registry.json dist")
        result = check(*args, full=full)
    except (OSError, ValueError, ET.ParseError) as exc:
        result = dict(status="BLOCKED", errors=[str(exc)])
    result["utc"] = datetime.now(timezone.utc).isoformat()
    print(json.dumps(result, indent=2))
    sys.exit({"PASS": 0, "FAIL": 1, "BLOCKED": 2, "WARN": 3}[result["status"]])
