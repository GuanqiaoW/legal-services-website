"""Build the public CloudBase site from the current static pages."""
import json
from pathlib import Path
import shutil
from urllib.parse import urlsplit
from html.parser import HTMLParser
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
cfg = json.loads((root / 'src/content.json').read_text(encoding='utf-8'))
origin = cfg['domain'].rstrip('/')
src = root / 'src/site'
out = root / 'dist'
pages = set()

class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ('href', 'src') and value and value.startswith('/'):
                path = urlsplit(value).path
                file = src / path.lstrip('/')
                if file.is_dir():
                    file = file / 'index.html'
                if not file.is_file():
                    raise ValueError(f'{rel}: broken link {path}')

for page in src.rglob('*.html'):
    rel = page.relative_to(src).as_posix()
    html = page.read_text(encoding='utf-8')
    Links().feed(html)
    if cfg['icp'] not in html or 'https://beian.miit.gov.cn/' not in html:
        raise ValueError(f'{rel}: check filing number')
    if rel not in ('404.html','404/index.html'):
        url = origin + '/' + rel.removesuffix('index.html')
        if f'rel="canonical" href="{url}"' not in html or 'noindex' in html:
            raise ValueError(f'{rel}: check canonical and indexing')
        pages.add(url)
if pages != {e.text for e in ET.parse(src / 'sitemap.xml').iterfind('.//{*}loc')}:
    raise ValueError('Sitemap mismatch')
if origin + '/sitemap.xml' not in (src / 'robots.txt').read_text():
    raise ValueError('Check robots.txt')
if out.exists():
    shutil.rmtree(out)
shutil.copytree(src, out)
(out / 'CNAME').write_text(urlsplit(origin).hostname + '\n', encoding='utf-8')
print(f'Built {len(pages)} indexable pages for {origin}')
