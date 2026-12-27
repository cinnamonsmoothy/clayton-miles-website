"""Preview the GitHub Pages layout without installing Ruby/Jekyll.

Only explicit HTML permalinks are supported; this is not a Jekyll replacement.
Run from any directory: python tools/preview.py [port]
"""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
import io
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def page_routes():
    routes = {}
    for source in sorted((ROOT / "pages").glob("*.html")):
        data = source.read_bytes()
        match = re.match(rb"\A---\r?\n(.*?)\r?\n---\r?\n", data, re.S)
        if not match:
            raise ValueError(f"Missing front matter: {source.name}")
        permalink = re.search(rb"^permalink: (/[^\s?#]+\.html)\r?$", match[1], re.M)
        if not permalink:
            raise ValueError(f"Missing HTML permalink: {source.name}")
        route = permalink[1].decode("utf-8")
        # New location pages use /locations/city.html. Existing root URLs
        # still have to match the source name, and traversal is never allowed.
        expected_name = route.lstrip('/').replace('/', '-')
        if (expected_name != source.name or '..' in route.split('/')
                or route in routes or '\\' in route or '//' in route):
            raise ValueError(f"Changed or duplicate public URL: {source.name}")
        routes[route] = (source, match.end())
    return routes


class PreviewHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def send_head(self):
        path = unquote(urlsplit(self.path).path)
        if path.startswith(("/pages/", "/tools/", "/docs/", "/page-briefs-deletelater/", "/.")) or path == "/_config.yml":
            self.send_error(404)
            return None
        routes = page_routes()
        route = path if path.endswith(".html") else f"{path}.html"
        if route in routes:
            source, offset = routes[route]
            content = source.read_bytes()[offset:]
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            return io.BytesIO(content)
        return super().send_head()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"Preview: http://127.0.0.1:{port}/", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), PreviewHandler).serve_forever()
