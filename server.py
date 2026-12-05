#!/usr/bin/env python3
"""Local, cached review copy of Huly's publicly delivered landing page."""
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit
import hashlib, json, mimetypes, threading, urllib.request, urllib.error
ROOT=Path(__file__).parent
CACHE=ROOT/'cache'
CACHE.mkdir(exist_ok=True)
PUBLIC_ASSETS=ROOT/'public-assets'
locks={}
guard=threading.Lock()

def fetch(path):
    with guard: lock=locks.setdefault(path, threading.Lock())
    with lock:
        key=hashlib.sha256(path.encode()).hexdigest()
        body=CACHE/key
        meta=CACHE/(key+'.json')
        if body.exists() and meta.exists(): return body.read_bytes(),json.loads(meta.read_text())['type']
        frozen_body=PUBLIC_ASSETS/key
        frozen_meta=PUBLIC_ASSETS/(key+'.json')
        if frozen_body.is_file() and frozen_meta.is_file():
            return frozen_body.read_bytes(),json.loads(frozen_meta.read_text())['type']
        req=urllib.request.Request('https://huly.io'+path,headers={'User-Agent':'Mozilla/5.0','Accept':'*/*'})
        with urllib.request.urlopen(req,timeout=45) as r:
            data=r.read()
            kind=r.headers.get('Content-Type','application/octet-stream')
        body.write_bytes(data)
        meta.write_text(json.dumps({'path':path,'type':kind}))
        return data,kind

class Handler(BaseHTTPRequestHandler):
    def do_HEAD(self): self.respond(False)
    def do_GET(self): self.respond(True)
    def respond(self,write):
        path=urlsplit(self.path).path
        if path in ('/', '/dev2', '/dev2/'):
            data=(ROOT/'index.html').read_bytes(); kind='text/html; charset=utf-8'
            if path != '/':
                data=data.replace(b'</head>', b'<link rel="stylesheet" href="/dev2/design.css"/><script src="/dev2/design.js" defer></script></head>', 1)
        elif path.startswith(('/ghost/','/brand/','/milky/','/downloads/','/dev2/')):
            asset=(ROOT/path.lstrip('/')).resolve()
            folder=path.strip('/').split('/')[0]
            if not asset.is_relative_to((ROOT/folder).resolve()) or not asset.is_file():
                self.send_error(404); return
            data=asset.read_bytes()
            kind=mimetypes.guess_type(str(asset))[0] or 'application/octet-stream'
        elif path=='/health':
            data=b'ok'; kind='text/plain'
        elif path.startswith(('/_next/','/images/','/videos/','/fonts/','/animations/','/favicon/','/rive/','/assets/','/lottie/','/models/','/textures/')) or path.endswith(('.riv','.wasm','.webm','.mp4','.json','.png','.jpg','.webp','.svg','.avif','.woff2','.glb')):
            try:
                data,kind=fetch(self.path)
                if 'javascript' in kind:
                    # The hero's pointer coordinates must follow its mirrored stage.
                    data=data.replace(b'A.clientX-e.left>=0&&g({x:A.clientX-e.left,y:A.clientY-e.top})',b'e.right-A.clientX>=0&&g({x:e.right-A.clientX,y:A.clientY-e.top})')
            except Exception as e:
                print('Asset fetch failed:',self.path,str(e),flush=True)
                self.send_error(502,'Asset unavailable'); return
        else:
            self.send_response(302); self.send_header('Location','https://huly.io'+self.path); self.end_headers(); return
        self.send_response(200)
        self.send_header('Content-Type',kind)
        self.send_header('Content-Length',str(len(data)))
        if path.startswith('/downloads/') and path.endswith(('.zip','.md')):
            self.send_header('Content-Disposition','attachment; filename="'+Path(path).name+'"')
        self.send_header('X-Robots-Tag','noindex, nofollow')
        self.send_header('Cache-Control','no-cache' if path in ('/','/dev2','/dev2/') or path.startswith(('/ghost/','/brand/','/milky/','/downloads/','/dev2/')) or 'javascript' in kind else 'public, max-age=86400')
        self.send_header('Content-Security-Policy',"default-src 'self' data: blob:; script-src 'self' 'unsafe-inline' 'unsafe-eval' https://unpkg.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob: https://huly.io; font-src 'self' data:; connect-src 'self' https://unpkg.com; worker-src 'self' blob:; frame-src 'none'; media-src 'self' blob: https://huly.io")
        self.end_headers()
        if write: self.wfile.write(data)
    def log_message(self,fmt,*args):
        if args and str(args[1] if len(args)>1 else '') not in ('200','304'): super().log_message(fmt,*args)

if __name__=='__main__': ThreadingHTTPServer(('127.0.0.1',3109),Handler).serve_forever()
