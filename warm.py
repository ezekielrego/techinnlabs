from pathlib import Path
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
import re, json
from server import fetch, CACHE
html=Path(__file__).with_name('index.html').read_text()
seen=set()
queue=set(re.findall(r'(?:src|href)="(/_next/static/[^"?]+)',html))
for src in BeautifulSoup(html,'html.parser').find_all('img'):
    for key in ['src','srcset']:
        val=src.get(key,'')
        for url in re.findall(r'(/_next/[^\s,]+)',val): queue.add(url.replace('&amp;','&'))
for turn in range(4):
    batch=queue-seen
    if not batch: break
    seen.update(batch)
    print('Fetching',len(batch),'assets',flush=True)
    def run(url):
        try:
            data,kind=fetch(url)
            if 'javascript' in kind or 'css' in kind:
                txt=data.decode('utf-8','ignore')
                found=set(re.findall(r'(?:/_next/)?static/(?:media|chunks)/[\w/().-]+\.(?:js|css|svg|png|jpg|webp|woff2|wasm)',txt))
                return {'/_next/'+x if x.startswith('static/') else x for x in found}
        except Exception as e: print(url,str(e),flush=True)
        return set()
    with ThreadPoolExecutor(max_workers=8) as pool:
        for found in pool.map(run,batch): queue.update(found or set())
print('Cached',len(seen),'assets',flush=True)
