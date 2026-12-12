"""Check reproducibility, Markdown resources and, optionally, public HTTP destinations."""
import argparse
from html.parser import HTMLParser
from html import unescape
from pathlib import Path
import re
import sys
from xml.etree import ElementTree
from urllib.parse import quote, unquote, urldefrag, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from generate_readme import ROOT, documents, read_data

class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('id','name') and value:
                self.ids.add(value.removeprefix('user-content-'))

def verify_image(path):
    data = path.read_bytes()
    if path.suffix == '.webp':
        ok = (data[:4] == b'RIFF' and data[8:12] == b'WEBP'
              and len(data) == int.from_bytes(data[4:8], 'little') + 8)
    elif path.suffix == '.gif':
        ok = (data.startswith(b'GIF89a') and data.endswith(b';')
              and b'NETSCAPE2.0' in data and data.count(b'\x21\xf9\x04') > 1)
    elif path.suffix == '.png':
        ok = data.startswith(b'\x89PNG\r\n\x1a\n') and data[-8:-4] == b'IEND'
    elif path.suffix == '.jpg':
        ok = data.startswith(b'\xff\xd8') and data.endswith(b'\xff\xd9')
    elif path.suffix == '.svg':
        try:
            svg = ElementTree.fromstring(data)
        except ElementTree.ParseError as error:
            raise ValueError(f'Invalid SVG: {path.name}') from error
        ok = svg.tag == '{http://www.w3.org/2000/svg}svg' and bool(svg.get('viewBox'))
    else:
        ok = False
    if not ok:
        raise ValueError(f'Unsupported or incomplete image: {path.name}')

def check_local():
    projects = read_data()
    private_repositories = {p['private_repository'] for p in projects[1] if 'private_repository' in p}
    urls, images = set(), set()
    generated = documents(*projects)
    local_docs = sorted({p['url'] for p in projects[1] if p['url'].startswith('docs/')})
    for name in [*generated, *local_docs]:
        actual = (ROOT / name).read_text(encoding='utf-8')
        if name in generated and actual != generated[name]:
            raise ValueError(f'{name} is stale. Run scripts/generate_readme.py')
        if re.search(r'<\s*(?:script|style|iframe)\b|\s(?:style|on\w+)\s*=',actual,re.I):
            raise ValueError(f'Unsupported markup in {name}')
        refs = re.findall(r'\]\(([^)]+)\)|(?:srcset|src|href)="([^"]+)"', actual)
        for markdown, html in refs:
            target = markdown or unescape(html)
            if urlsplit(target).scheme:
                urls.add(target)
                continue
            path = ((ROOT / name).parent / target).resolve()
            if not path.is_relative_to(ROOT) or not path.is_file():
                raise ValueError(f'{name}: missing or unsafe path {target}')
            if path.suffix != '.md':
                images.add(path)
    for path in sorted(images):
        verify_image(path)
    print(f'Markdown matches data. Verified {len(images)} local image paths.')
    return urls - private_repositories

def check_links(urls):
    cache = {}
    for target in sorted(urls):
        base, anchor = urldefrag(target)
        if base not in cache:
            parts = urlsplit(base)
            encoded = urlunsplit(parts._replace(path=quote(parts.path, safe='/%'),
                                                 query=quote(parts.query, safe='&=/%+')))
            req = Request(encoded, headers={'User-Agent':'GERKE-profile-link-check/1.0'})
            with urlopen(req, timeout=25) as response:
                parser = Anchors()
                if any(urldefrag(u)[0] == base and urldefrag(u)[1] for u in urls):
                    parser.feed(response.read().decode('utf-8', errors='replace'))
                cache[base] = parser.ids
        if anchor and unquote(anchor) not in cache[base]:
            raise ValueError(f'Anchor missing: {target}')
        print(f'OK {target}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--links', action='store_true', help='also fetch public destinations')
    args = parser.parse_args()
    try:
        urls = check_local()
        if args.links:
            check_links(urls)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        sys.exit(str(exc))

