"""Copy the current public landing-page assets byte-for-byte into a review pack."""
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
from html import escape
import csv,hashlib,io,json,mimetypes,re,shutil,zipfile
from PIL import Image
import xml.etree.ElementTree as ET
ROOT=Path(__file__).parent
OUT=ROOT/'downloads'/'techinn-assets-2026-12-03'
OUT.mkdir(parents=True,exist_ok=True)
items=[]

def section(path):
    for key,label in [('hero','Hero / top carousel'),('stay-productive','Productivity feature cards'),('work-together','Community / office animation'),('sync-with-github','GitHub section'),('knowledge','Documentation section'),('/cta/','Closing call to action')]:
        if key in path:return label
    names={'tasks':'Idea / task collage','plan-work':'Planning collage','notes':'Notes collage','teammates':'Team collage','calendar':'Contribution collage','collab':'Collaboration collage','pm.':'Project collage','billboard':'Documentation illustration','pin-image':'Documentation avatars','cta-illustration':'Closing call to action','logo':'Branding','favicon':'Browser icon'}
    for key,label in names.items():
        if key in path:return label
    return 'Shared icons / decorative UI'

asset_metadata={p.name:p for directory in [ROOT/'public-assets',ROOT/'cache'] for p in directory.glob('*.json')}
for p in sorted(asset_metadata.values(),key=lambda p:p.name):
    m=json.loads(p.read_text());src=p.with_suffix('');url=m['path'];parts=urlsplit(url);kind=m['type'].split(';')[0]
    if parts.path=='/_next/image':
        q=parse_qs(parts.query);name=Path(q.get('url',['image'])[0]).name
        ext=mimetypes.guess_extension(kind) or Path(name).suffix
        if ext=='.jpe':ext='.jpg'
        rel='02-responsive-variants/'+Path(name).stem+'__w'+q.get('w',['auto'])[0]+'_q'+q.get('q',['auto'])[0]+ext
        priority=2
    elif kind.startswith('image/'):
        rel='01-original-images/'+parts.path.lstrip('/');priority=1
    elif kind.startswith('video/') or parts.path.endswith('.m3u8'):
        rel='03-videos/'+parts.path.lstrip('/');priority=3
    elif parts.path.endswith('.riv'):
        rel='04-rive-animations/'+parts.path.lstrip('/');priority=4
    else:
        rel='06-reference-code-and-fonts/'+parts.path.lstrip('/');priority=6
    items.append({'src':src,'file':rel,'url':'https://huly.io'+url,'type':kind,'section':section(url),'priority':priority})
for folder in ['brand','ghost']:
    for src in sorted((ROOT/folder).iterdir()):
        if not src.is_file() or src.name=='logo.webp':continue
        kind=mimetypes.guess_type(str(src))[0] or 'application/octet-stream'
        items.append({'src':src,'file':'05-current-brand-and-hacker/'+folder+'/'+src.name,'url':'https://applications.co.zw/'+folder+'/'+src.name,'type':kind,'section':'Current Techinn logo / favicon' if folder=='brand' else 'Ghost-Nime hacker character','priority':5})
items.sort(key=lambda i:(i['priority'],i['file']))
rows=[];gallery=[]
for i,item in enumerate(items,1):
    dest=OUT/item['file'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(item['src'],dest)
    data=dest.read_bytes();digest=hashlib.sha256(data).hexdigest()
    width=height=''
    if item['type'].startswith('image/'):
        try:
            if item['type']=='image/svg+xml':
                svg=ET.fromstring(data)
                box=svg.get('viewBox','').split()
                if len(box)==4:width,height=box[2:]
                else:width,height=svg.get('width',''),svg.get('height','')
            else:
                with Image.open(io.BytesIO(data)) as image:width,height=image.size
        except Exception:pass
    row={'width':width,'height':height,'id':f'A{i:03d}','file':item['file'],'section':item['section'],'content_type':item['type'],'bytes':len(data),'sha256':digest,'source_url':item['url']}
    rows.append(row)
    if item['type'].startswith('image/') and item['priority']!=2:
        gallery.append(f'<article><div class="preview"><img loading="lazy" src="{escape(item["file"],quote=True)}" alt="{row["id"]}"></div><b>{row["id"]} · {escape(item["section"])}</b><a href="{escape(item["file"],quote=True)}">{escape(Path(item["file"]).name)}</a><small>{width} × {height} · {len(data):,} bytes · {escape(item["type"])}</small></article>')
(OUT/'manifest.json').write_text(json.dumps(rows,indent=2))
with (OUT/'manifest.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
readme='''TECHINN LABS — LANDING-PAGE REPLACEMENT PACK
Captured 2026-12-03 from the currently served landing-page assets.

Open START-HERE.html to preview the images. Every card has an A### asset ID.
Send replacement files with that ID or keep the original filename. Tell us which
section each new image belongs to if the visual is ambiguous.

01-original-images: original full-size screenshots, icons, illustrations, and logos.
02-responsive-variants: browser-optimized copies. You only need to replace a source
image once; we can handle its responsive variants afterward.
03-videos: MP4/WebM files plus HLS playlists and their .ts video segments. Keep both
formats in mind; do not edit individual .ts segments as separate illustrations.
04-rive-animations: editable .riv animation files. These are Rive documents, not
screenshots. Changing an animation requires a compatible Rive workflow.
05-current-brand-and-hacker: the active Techinn icon, favicon, current client code,
Ghost-Nime model, and precomputed particle data. The icon source is logo-new.webp.
06-reference-code-and-fonts: the original browser JavaScript, CSS, fonts, and WASM.
These are references; you generally do not need to replace these files.

manifest.csv and manifest.json map each asset ID to its exact filename, section,
original URL, MIME type, size, and SHA-256 checksum. All copied files retain their
original bytes. The preview page is only an index; it does not alter any image.

Suggested starting points: hero-illustration, tasks-notes, tasks-mobile, plan-work,
plan-work-mobile, notes-mobile, teammates, teammates-mobile, calendar, collab,
collab-mobile, pm, pm-mobile, billboard, blue-pin-image, orange-pin-image, and
cta-illustration (desktop and mobile). The other SVGs are icons or decorative UI.

Some labels and faces are inside the videos and .riv animations, so replacing a
JPG alone will not change those. Original files keep their existing ownership
and licence terms. This pack does not grant new reuse rights.

This is an asset export, not the Huly application or a runnable site backup.
'''
(OUT/'README.txt').write_text(readme)
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Techinn Labs — replacement asset guide</title><style>body{margin:0;padding:32px;background:#111216;color:#eee;font:15px/1.6 system-ui}main{max-width:1400px;margin:auto}h1{font-size:30px;line-height:1.2}p{max-width:850px;color:#bbb}a{color:#fdba72;overflow-wrap:anywhere}#grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:20px;margin-top:30px}article{padding:14px;background:#1f2025;border:1px solid #393a40;border-radius:12px}article b,article a,article small{display:block;margin-top:8px;font-size:12px}.preview{height:170px;display:grid;place-items:center;background:repeating-conic-gradient(#303139 0% 25%,#25262c 0% 50%) 0 0/18px 18px;border-radius:6px;overflow:hidden}.preview img{max-width:100%;max-height:170px;object-fit:contain}small{color:#aaa}</style><main><h1>Techinn Labs · replacement asset guide</h1><p>These are the current files, copied without alteration. Use the A### number or original filename when sending replacements. Start with the screenshots and illustrations. Responsive variants, videos, Rive files, and reference code are listed in the manifest.</p><p><a href="README.txt">Instructions</a> · <a href="manifest.csv">CSV asset list</a> · <a href="manifest.json">JSON manifest</a></p><div id="grid">'''+''.join(gallery)+'</div></main></html>'
(OUT/'START-HERE.html').write_text(html)
archive=ROOT/'downloads'/'techinn-assets-2026-12-03.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    for file in sorted(OUT.rglob('*')):
        if file.is_file():z.write(file,arcname=OUT.name+'/'+str(file.relative_to(OUT)))
with zipfile.ZipFile(archive) as z:
    if z.testzip():raise RuntimeError('Archive CRC failed')
    print(json.dumps({'files':len(rows),'preview_images':len(gallery),'zip_bytes':archive.stat().st_size,'archive':str(archive),'members':len(z.infolist())}))
# Convenience subset: identical image bytes and the same asset IDs, without video/code.
image_rows=[r for r in rows if r['content_type'].startswith('image/')]
small=ROOT/'downloads'/'techinn-images-only-2026-12-03.zip'
with zipfile.ZipFile(small,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    for r in image_rows:z.write(OUT/r['file'],arcname=OUT.name+'/'+r['file'])
    z.write(OUT/'START-HERE.html',arcname=OUT.name+'/START-HERE.html')
    z.writestr(OUT.name+'/README.txt','IMAGES-ONLY SUBSET. Videos, animations, models, and code are in the full asset pack.\n\n'+readme)
    z.writestr(OUT.name+'/manifest.json',json.dumps(image_rows,indent=2))
    stream=io.StringIO();writer=csv.DictWriter(stream,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(image_rows)
    z.writestr(OUT.name+'/manifest.csv',stream.getvalue())
with zipfile.ZipFile(small) as z:
    if z.testzip():raise RuntimeError('Images archive CRC failed')
print(json.dumps({'images_only_zip_bytes':small.stat().st_size,'image_files':len(image_rows)}))
