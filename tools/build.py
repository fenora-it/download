#!/usr/bin/env python3
"""Genera, dai dati in index.html: pagine di condivisione c/<id>/, immagini anteprima og/, favicon.
Uso: python3 tools/build.py (dalla cartella del sito). Richiede Pillow e Playwright."""
import json, re, os, html, base64, sys
from PIL import Image, ImageFilter, ImageEnhance
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE="https://download.fenora.it"
NIGHT=(14,0,27)
s=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
DATA=json.loads(re.search(r'<script id="catalogo" type="application/json">(.*?)</script>',s,re.S).group(1))
os.makedirs(os.path.join(ROOT,'og'),exist_ok=True)

def og_for_cover(cover,out):
    W,H=1200,630
    c=Image.open(cover).convert('RGB')
    bg=c.resize((W,int(W*c.height/c.width))).crop((0,0,W,H)) if c.width/c.height>W/H else c.resize((int(H*c.width/c.height)*2,H*2)).resize((W,H))
    bg=bg.filter(ImageFilter.GaussianBlur(40)); bg=ImageEnhance.Brightness(bg).enhance(0.35)
    ov=Image.new('RGB',(W,H),NIGHT); bg=Image.blend(bg,ov,0.35)
    h=560; w=int(h*c.width/c.height)
    if w>1100: w=1100; h=int(w*c.height/c.width)
    if w>H and c.width>c.height:  # landscape: keep centred square visible
        pass
    fg=c.resize((w,h),Image.LANCZOS)
    sh=Image.new('RGBA',(w+80,h+80),(0,0,0,0)); 
    from PIL import ImageDraw
    d=ImageDraw.Draw(sh); d.rectangle((40,50,w+40,h+50),fill=(0,0,0,170)); sh=sh.filter(ImageFilter.GaussianBlur(18))
    x=(W-w)//2; y=(H-h)//2
    bg.paste(sh,(x-40,y-40),sh); bg.paste(fg,(x,y))
    bg.save(out,quality=82,optimize=True)

def page(d):
    t=f"{d['titolo']} · {d['brand']}"; desc=d['descrizione']; img=f"{BASE}/og/{d['id']}.jpg"
    e=html.escape
    return f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Download Center CrazyBit e Fenora">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
<link rel="icon" href="/favicon-crazybit.png" id="fav"><link rel="apple-touch-icon" href="/apple-touch-icon-crazybit.png" id="fav2">
<script>if(location.hostname.includes('fenora')){{document.getElementById('fav').href='/favicon-fenora.png';document.getElementById('fav2').href='/apple-touch-icon-fenora.png'}}</script>
<style>@font-face{{font-family:"Neue Machina";src:url(/assets/NeueMachina-Ultrabold.woff2) format("woff2");font-weight:800}}@font-face{{font-family:Urbanist;src:url(/assets/Urbanist-Regular.ttf);font-weight:400}}@font-face{{font-family:Urbanist;src:url(/assets/Urbanist-Bold.ttf);font-weight:700}}
*{{box-sizing:border-box;margin:0}}body{{min-height:100vh;background:radial-gradient(900px 500px at 80% -10%,rgba(138,1,244,.35),transparent 60%),#0E001B;color:#fff;font-family:Urbanist,sans-serif;display:flex;align-items:center;justify-content:center;padding:32px 22px}}
.w{{max-width:980px;width:100%;display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center}}img.c{{width:100%;border-radius:8px;box-shadow:0 30px 60px rgba(0,0,0,.6)}}
.b{{font-size:13px;letter-spacing:.16em;font-weight:700;color:#38F691}}h1{{font-family:"Neue Machina",Urbanist,sans-serif;font-size:clamp(34px,5vw,56px);line-height:1;margin:12px 0 18px}}p{{color:#B9AFC9;font-size:18px;line-height:1.5}}
.f{{color:#B9AFC9;font-size:14px;margin-top:14px}}.a{{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px}}.a a{{font-weight:700;padding:15px 24px;border-radius:10px;text-decoration:none}}
.p{{background:#38F691;color:#0E001B}}.s{{border:1px solid rgba(255,255,255,.25);color:#fff}}.back{{display:inline-block;margin-top:26px;color:#B9AFC9;font-size:15px}}
@media(max-width:760px){{.w{{grid-template-columns:1fr;gap:28px}}}}</style></head>
<body><div class="w"><img class="c" src="/cover/{d['id']}.jpg" alt="{e(d['titolo'])}"><div>
<div class="b">{e(d['brand'].upper())}</div><h1>{e(d['titolo'])}</h1><p>{e(desc)}</p>
<div class="f">{e(d['formato'])} · {d['pagine']} {'pagina' if d['pagine']==1 else 'pagine'}</div>
<div class="a"><a class="p" href="/pdf/{d['id']}.pdf" target="_blank" rel="noopener">Sfoglia il PDF</a><a class="s" href="/pdf/{d['id']}.pdf" download>Scarica</a></div>
<a class="back" href="/">Tutti i documenti del Download Center</a></div></div></body></html>
'''

for d in DATA['documenti']:
    og_for_cover(os.path.join(ROOT,'cover',d['id']+'.jpg'),os.path.join(ROOT,'og',d['id']+'.jpg'))
    os.makedirs(os.path.join(ROOT,'c',d['id']),exist_ok=True)
    open(os.path.join(ROOT,'c',d['id'],'index.html'),'w',encoding='utf-8').write(page(d))
print('ok',len(DATA['documenti']))
