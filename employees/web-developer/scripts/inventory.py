"""Static inventory checks. No external requests or script execution."""
from collections import defaultdict
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = set()
        self.base = None

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if data.get("id"):
            self.ids.add(data["id"])
        if tag == "base" and self.base is None:
            self.base = data.get("href")
        if tag in ("a", "area") and data.get("href") is not None:
            self.refs.append((data["href"], True))
        if tag in ("script", "img", "source", "video", "audio") and data.get("src"):
            self.refs.append((data["src"], False))
        if tag == "link" and "stylesheet" in (data.get("rel") or "").lower().split():
            self.refs.append((data.get("href") or "", False))


def audit(root, pages, titles, errors):
    origins = {(urlsplit(url).scheme, urlsplit(url).netloc) for url in pages}
    if len(origins) != 1:
        raise ValueError("Use one canonical origin per build")
    origin = origins.pop()
    home = "://".join(origin) + "/"
    if home not in pages:
        raise ValueError("Full inventory requires the home page")
    graph = defaultdict(set)
    warnings = []
    for title, group in titles.items():
        if title and len(group) > 1:
            errors.append("Duplicate title: " + ", ".join(sorted(group)))
    checked = 0
    for url, page in pages.items():
        base = urljoin(url, page.base or "")
        for href, navigation in page.refs:
            target = urlsplit(urljoin(base, href))
            if (target.scheme, target.netloc) != origin:
                continue
            checked += 1
            path = unquote(target.path or "/")
            dest = home[:-1] + (target.path or "/")
            if navigation and dest in pages:
                graph[url].add(dest)
                anchor = unquote(target.fragment)
                if anchor and anchor not in pages[dest].ids and not anchor.startswith(":~:"):
                    errors.append(f"Missing anchor: {url} -> {href}")
                continue
            file = (root / path.lstrip("/")).resolve()
            if path.endswith("/"):
                file = (file / "index.html").resolve()
            if not file.is_relative_to(root) or not file.is_file():
                errors.append(f"Missing local target: {url} -> {href}")
            elif navigation and file.suffix == ".html":
                warnings.append(f"Link outside registry: {url} -> {href}")
    reachable = set()
    queue = [home]
    while queue:
        url = queue.pop()
        if url not in reachable:
            reachable.add(url)
            queue.extend(graph[url] - reachable)
    for url in sorted(set(pages) - reachable):
        errors.append("Unreachable from home: " + url)
    known = {urlsplit(u).path.lstrip("/") + ("index.html" if u.endswith("/") else "")
             for u in pages}
    for path in sorted(root.rglob("*.html")):
        if path.relative_to(root).as_posix() not in known:
            warnings.append("Unregistered HTML: " + path.relative_to(root).as_posix())
    return dict(local_references=checked, reachable=len(reachable), warnings=warnings)
