#!/usr/bin/env python3
"""Check HTTPS source links in the site's video-description inputs.

The checker makes read-only HEAD requests, follows a small number of redirects,
and falls back to a one-byte-range GET where HEAD is unsupported. It pins DNS
results to public IPs and rejects private-address targets, including redirects.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import http.client
import ipaddress
import json
import os
import re
import socket
import ssl
import sys
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
URL_RE = re.compile(r"https?://[^\s<>\"«»،]+", re.IGNORECASE)
IGNORED_HOSTS = {
    "youtube.com", "www.youtube.com", "youtu.be", "m.youtube.com",
    "i.ytimg.com", "selfgrowthskills.github.io",
}
REDIRECTS = {301, 302, 303, 307, 308}
REVIEW_STATUSES = {401, 403, 405, 429}
HTTP_ONLY_ALLOWED = {"alamiria.com", "www.alamiria.com"}
SOFT_404_TERMS = (
    "404", "page not found", "not found", "error 404", "page does not exist",
    "الصفحة غير موجودة", "لم يتم العثور على الصفحة", "الصفحة غير متاحة",
)
UA = "skills-site-source-link-check/1.0"


def load_json(path: Path, default):
    if not path.exists():
        return default
    with path.open(encoding="utf8") as f:
        return json.load(f)


def source_rows():
    auto = load_json(ROOT / "tools/auto_descriptions.json", [])
    manual = load_json(ROOT / "tools/descriptions.json", [])
    by_id = {x.get("id"): x for x in auto if x.get("id")}
    by_id.update({x.get("id"): x for x in manual if x.get("id")})
    fixes = load_json(ROOT / "tools/link_fixes.json", {}).get("videos", {})
    found = {}
    for vid, entry in by_id.items():
        text = entry.get("desc") or ""
        for old, new in fixes.get(vid, {}).items():
            text = text.replace(old, new)
        for raw in URL_RE.findall(text):
            url = raw.rstrip(".,،؛:)]}>")
            try:
                parsed = urlsplit(url)
                host = (parsed.hostname or "").lower().rstrip(".")
                if not host or host in IGNORED_HOSTS:
                    continue
                if any(host.endswith("." + h) for h in IGNORED_HOSTS):
                    continue
                if host.endswith("facebook.com") and parsed.path.startswith("/share/"):
                    continue
                if parsed.scheme.lower() not in {"http", "https"}:
                    continue
                # Drop fragments because they do not affect the fetched resource.
                url = urlunsplit((parsed.scheme, parsed.netloc, parsed.path or "/", parsed.query, ""))
            except ValueError:
                continue
            found.setdefault(url, set()).add(str(vid))
    return [(url, sorted(ids)) for url, ids in sorted(found.items())]


def public_address(host: str, port: int) -> str:
    try:
        literal = ipaddress.ip_address(host)
        if not literal.is_global:
            raise ValueError("non-public IP target")
        return str(literal)
    except ValueError as e:
        # Continue only when the value was a hostname, not a forbidden IP.
        try:
            ipaddress.ip_address(host)
        except ValueError:
            pass
        else:
            raise e
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    addresses = []
    for info in infos:
        value = info[4][0]
        ip = ipaddress.ip_address(value)
        if not ip.is_global:
            raise ValueError("hostname resolved to a non-public IP")
        if value not in addresses:
            addresses.append(value)
    if not addresses:
        raise ValueError("hostname did not resolve")
    return sorted(addresses, key=lambda value: ipaddress.ip_address(value).version != 4)[0]


class PinnedHTTPSConnection(http.client.HTTPSConnection):
    def __init__(self, host, address, port, timeout):
        super().__init__(host, port=port, timeout=timeout, context=ssl.create_default_context())
        self.address = address

    def connect(self):
        sock = socket.create_connection((self.address, self.port), self.timeout)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.host)


class PinnedHTTPConnection(http.client.HTTPConnection):
    def __init__(self, host, address, port, timeout):
        super().__init__(host, port=port, timeout=timeout)
        self.address = address

    def connect(self):
        self.sock = socket.create_connection((self.address, self.port), self.timeout)


def request_once(url: str, method: str, timeout: int):
    parsed = urlsplit(url)
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("unsupported or malformed URL")
    if parsed.username or parsed.password:
        raise ValueError("URL contains user-info")
    port = parsed.port or (443 if scheme == "https" else 80)
    if port not in {80, 443} or (scheme == "https" and port != 443) or (scheme == "http" and port != 80):
        raise ValueError("non-standard port rejected")
    host = parsed.hostname.encode("idna").decode("ascii")
    address = public_address(host, port)
    conn = (PinnedHTTPSConnection(host, address, port, timeout) if scheme == "https"
            else PinnedHTTPConnection(host, address, port, timeout))
    path = quote(parsed.path or "/", safe="/%:@!$&'()*+,;=-._~")
    if parsed.query:
        path += "?" + quote(parsed.query, safe="/%?:@!$&'()*+,;=-._~")
    netloc = host + (f":{port}" if port != (443 if scheme == "https" else 80) else "")
    headers = {"Host": netloc, "User-Agent": UA, "Accept": "*/*", "Connection": "close"}
    try:
        conn.request(method, path, headers=headers)
        response = conn.getresponse()
        status = response.status
        location = response.getheader("Location")
        body = response.read(8192) if method == "GET" else b""
        return status, location, body
    finally:
        conn.close()


def is_soft_error_page(body: bytes, final_url: str) -> bool:
    path = urlsplit(final_url).path.lower()
    if re.search(r"(?:^|/)(?:404|not-found|page-not-found)(?:/|$)", path):
        return True
    match = re.search(rb"<title[^>]*>(.*?)</title>", body, re.IGNORECASE | re.DOTALL)
    if not match:
        return False
    title = re.sub(rb"<[^>]+>", b" ", match.group(1)).decode("utf8", "replace").lower()
    title = " ".join(title.split())
    return any(term in title for term in SOFT_404_TERMS)


def inspect(url: str, timeout: int = 15, max_redirects: int = 10):
    current = url
    seen = set()
    for _ in range(max_redirects + 1):
        if current in seen:
            return "review", "redirect loop", current
        seen.add(current)
        status, location, _ = request_once(current, "HEAD", timeout)
        body = b""
        if status >= 400 or status in {405, 501}:
            status, location, body = request_once(current, "GET", timeout)
        elif status not in REDIRECTS:
            # Confirm the final response and sample its title for soft-404 pages.
            get_status, get_location, body = request_once(current, "GET", timeout)
            status, location = get_status, get_location
        if status in REDIRECTS:
            if not location:
                return "review", f"HTTP {status} without Location", current
            current = urljoin(current, location)
            continue
        if status in REVIEW_STATUSES:
            return "review", f"HTTP {status}, automated access refused or rate-limited", current
        if 500 <= status <= 599:
            return "review", f"HTTP {status}, server error or temporary refusal", current
        if status >= 400 or status < 200:
            return "failed", f"HTTP {status}", current
        if is_soft_error_page(body, current):
            return "failed", "destination is a not-found/error page", current
        final = urlsplit(current)
        if final.scheme.lower() != "https":
            if (final.hostname or "").lower().rstrip(".") in HTTP_ONLY_ALLOWED:
                return "review", "official HTTP-only source, explicitly allowed; transport is not encrypted", current
            return "insecure", "redirect chain ends on HTTP", current
        return "ok", f"HTTP {status}", current
    return "review", "too many redirects", current


def check_one(item):
    url, ids = item
    try:
        state, detail, final_url = inspect(url)
        return {"url": url, "video_ids": ids, "state": state, "detail": detail, "final_url": final_url}
    except Exception as e:
        return {"url": url, "video_ids": ids, "state": "failed", "detail": f"{type(e).__name__}: {e}", "final_url": ""}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0, help="check only the first N URLs (for local smoke tests)")
    args = parser.parse_args()
    links = source_rows()
    if args.limit > 0:
        links = links[:args.limit]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(check_one, links))
    groups = {k: [r for r in results if r["state"] == k] for k in ("failed", "insecure", "review", "ok")}
    print(f"Checked {len(results)} unique source links from the current description inputs.")
    for key in ("failed", "insecure", "review"):
        print(f"{key}: {len(groups[key])}")
        for r in groups[key]:
            print(f"- {r['url']} | {r['detail']} | videos: {', '.join(r['video_ids'])}")
    summary = [
        "# Weekly source-link check",
        f"Checked **{len(results)}** unique source links.",
        f"Confirmed failures: **{len(groups['failed'])}**; insecure HTTP endings: **{len(groups['insecure'])}**; review needed (blocked/rate-limited): **{len(groups['review'])}**.",
    ]
    for title, key in (("Confirmed failures", "failed"), ("Insecure HTTP endings", "insecure"), ("Review needed", "review")):
        if groups[key]:
            summary.extend([f"\n## {title}"] + [f"- `{r['url']}`. {r['detail']}. Videos: {', '.join(r['video_ids'])}." for r in groups[key]])
    summary_text = "\n".join(summary) + "\n"
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf8") as f:
            f.write(summary_text)
    if groups["failed"] or groups["insecure"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
