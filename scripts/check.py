from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parents[1]/'docs'; errors=[]
class Links(HTMLParser):
    def __init__(self,file):super().__init__();self.file=file
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k not in ('href','src') or not v:continue
            u=urlsplit(v)
            if u.scheme or u.netloc or not u.path:continue
            p=self.file.parent/unquote(u.path)
            if not p.exists():errors.append(f'{self.file.name}: missing {v}')
for p in base.glob('*.html'):
    h=Links(p);h.feed(p.read_text());
    if 'MATHPLACEHOLDER' in p.read_text():errors.append(f'{p.name}: unresolved math placeholder')
for p in [base/'feed.xml',base/'sitemap.xml']:ET.parse(p)
assert not errors, '\n'.join(errors)
print(f'PASS: {len(list(base.glob("*.html")))} HTML pages; local links and XML verified.')
