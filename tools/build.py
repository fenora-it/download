#!/usr/bin/env python3
"""Genera, dai dati in index.html: pagine di condivisione c/<id>/, immagini anteprima og/, indirizzi brevi in firebase.json.
Uso: python3 tools/build.py (dalla cartella del sito). Richiede Pillow."""
import json, re, os, html, hashlib
from PIL import Image, ImageFilter, ImageEnhance
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NIGHT=(14,0,27)
s=open(os.path.join(ROOT,'index.html'),encoding='utf-8').read()
DATA=json.loads(re.search(r'<script id="catalogo" type="application/json">(.*?)</script>',s,re.S).group(1))
os.makedirs(os.path.join(ROOT,'og'),exist_ok=True)

def og_for_cover(cover,out,notte=NIGHT):
    W,H=1200,630
    c=Image.open(cover).convert('RGB')
    bg=c.resize((W,int(W*c.height/c.width))).crop((0,0,W,H)) if c.width/c.height>W/H else c.resize((int(H*c.width/c.height)*2,H*2)).resize((W,H))
    bg=bg.filter(ImageFilter.GaussianBlur(40)); bg=ImageEnhance.Brightness(bg).enhance(0.35)
    ov=Image.new('RGB',(W,H),notte); bg=Image.blend(bg,ov,0.35)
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

TEMA={
 'CrazyBit':dict(host='download.crazybit.net',sito='https://crazybit.net',nome='crazybit.net',logo='logo-crazybit.svg',ico='crazybit',notte='#0E001B',alone='rgba(138,1,244,.35)',eti='#38F691',btn='#38F691',btnt='#0E001B',txt='#B9AFC9',h=30),
 'Fenora':dict(host='download.fenora.it',sito='https://fenora.it',nome='fenora.it',logo='logo-fenora.svg',ico='fenora',notte='#170E2B',alone='rgba(126,100,255,.32)',eti='#A796FF',btn='#6B45E8',btnt='#FFFFFF',txt='#CFC8E2',h=46),
}
def impronta(f):
    return hashlib.md5(open(os.path.join(ROOT,f),'rb').read()).hexdigest()[:8]

def page(d,kit=False):
    e=html.escape; T=TEMA[d['brand']]; H='https://'+T['host']
    t=f"{d['titolo']} · {d['brand']}"; desc=d['descrizione']; url=f"{H}/{d['link']}"
    img=f"{H}/og/{d['id']}.jpg?v={impronta('og/'+d['id']+'.jpg')}"
    f=f"kit/{d['id']}.zip" if kit else f"pdf/{d['id']}.pdf"
    href=f"/{f}?v={impronta(f)}"
    if kit:
        mb=os.path.getsize(os.path.join(ROOT,f))/1e6
        fatti=f"{d['formato']} · zip da {mb:.0f} MB"
        az=f'<a class="p" href="{href}" download>Scarica lo zip</a>'
    else:
        fatti=f"{d['formato']} · {d['pagine']} {'pagina' if d['pagine']==1 else 'pagine'}"
        az=f'<a class="p" href="{href}" target="_blank" rel="noopener">Sfoglia il PDF</a><a class="s" href="{href}" download>Scarica</a>'
    return f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(desc)}"><meta name="theme-color" content="{T['notte']}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:site_name" content="{e(d['brand'])}"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
<link rel="icon" href="/favicon-{T['ico']}.png"><link rel="apple-touch-icon" href="/apple-touch-icon-{T['ico']}.png">
<style>@font-face{{font-family:"Neue Machina";src:url(/assets/NeueMachina-Ultrabold.woff2) format("woff2");font-weight:800}}@font-face{{font-family:Urbanist;src:url(/assets/Urbanist-Regular.ttf);font-weight:400}}@font-face{{font-family:Urbanist;src:url(/assets/Urbanist-Bold.ttf);font-weight:700}}
*{{box-sizing:border-box;margin:0}}body{{min-height:100vh;background:radial-gradient(900px 500px at 80% -10%,{T['alone']},transparent 60%),{T['notte']};color:#fff;font-family:Urbanist,sans-serif;display:flex;flex-direction:column;align-items:center;padding:0 22px}}
header,main,footer{{max-width:1080px;width:100%}}header{{padding:30px 0;display:flex;align-items:center;gap:22px}}.i{{flex:none;width:46px;height:46px;border-radius:50%;border:1px solid rgba(255,255,255,.3);display:flex!important;align-items:center;justify-content:center;transition:background .2s}}.i:hover{{background:rgba(255,255,255,.12)}}header img{{height:{T['h']}px;display:block}}header a{{display:inline-block}}
main{{flex:1;display:grid;grid-template-columns:1.1fr 1fr;gap:56px;align-content:center;align-items:center;padding:16px 0 40px}}img.c{{display:block;max-width:100%;max-height:max(300px,calc(100vh - 250px));margin:0 auto;border-radius:8px;box-shadow:0 0 0 1px rgba(255,255,255,.1),0 30px 60px rgba(0,0,0,.6)}}
.b{{font-size:13px;letter-spacing:.16em;font-weight:700;color:{T['eti']}}}h1{{font-family:"Neue Machina",Urbanist,sans-serif;font-weight:800;font-size:clamp(34px,5vw,56px);line-height:1;margin:12px 0 18px}}p{{color:{T['txt']};font-size:18px;line-height:1.5}}
.f{{color:{T['txt']};font-size:14px;margin-top:14px}}.a{{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px}}.a a,.a button{{font:700 17px Urbanist,sans-serif;padding:15px 24px;border-radius:10px;text-decoration:none;cursor:pointer}}.a button{{display:flex;align-items:center;gap:10px;background:none}}
.p{{background:{T['btn']};color:{T['btnt']}}}.s{{border:1px solid rgba(255,255,255,.3);color:#fff}}a:focus-visible,button:focus-visible{{outline:2px solid #fff;outline-offset:3px}}
footer{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px 24px;border-top:1px solid rgba(255,255,255,.14);padding:22px 0 30px;font-size:15px}}footer a{{color:{T['txt']};text-decoration:none}}footer a:hover{{color:#fff}}
@media(max-width:760px){{header{{padding:24px 0}}main{{grid-template-columns:1fr;gap:28px;align-content:start}}img.c{{max-height:52vh}}}}</style></head>
<body><header><a class="i" id="indietro" href="/" aria-label="Torna indietro" title="Torna indietro"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H4"/><path d="M11 5l-7 7 7 7"/></svg></a><a href="{T['sito']}"><img src="/assets/{T['logo']}" alt="{e(d['brand'])}"></a></header>
<main><img class="c" src="/cover/{d['id']}.jpg?v={impronta('cover/'+d['id']+'.jpg')}" alt="Copertina: {e(t)}"><div>
<div class="b">{e(d['brand'].upper())}</div><h1>{e(d['titolo'])}</h1><p>{e(desc)}</p>
<div class="f">{e(fatti)}</div>
<div class="a">{az}<button class="s" id="condividi" data-url="{url}" data-t="{e(t)}"><svg width="17" height="17" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="{T['eti']}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg><span aria-live="polite">Condividi</span></button></div></div></main>
<footer><a href="/">Tutti i documenti del Download Center</a><a href="{T['sito']}">{T['nome']}</a></footer>
<script>
document.getElementById('indietro').addEventListener('click',e=>{{let da='';try{{da=new URL(document.referrer).origin}}catch(_){{}}if(da===location.origin&&history.length>1){{e.preventDefault();history.back()}}}});
document.getElementById('condividi').addEventListener('click',async e=>{{const b=e.currentTarget,u=b.dataset.url;
 if(navigator.share){{try{{await navigator.share({{title:b.dataset.t,url:u}})}}catch(_){{}}return}}
 try{{await navigator.clipboard.writeText(u);const t=b.querySelector('span');t.textContent='Link copiato';setTimeout(()=>t.textContent='Condividi',1800)}}catch(_){{prompt('Copia il link',u)}}}});
</script></body></html>
'''

VOCI=[(d,False) for d in DATA['documenti']]+[(k,True) for k in DATA.get('kit',[])]
# indirizzi brevi: devono essere unici e non coincidere con cartelle del sito
link=[d['link'] for d,_ in VOCI]
assert len(set(link))==len(link),'indirizzo breve ripetuto'
for l in link:
    assert re.fullmatch(r'[a-z0-9-]+',l) and not os.path.exists(os.path.join(ROOT,l)),'indirizzo breve non valido: '+l
for d,kit in VOCI:
    og_for_cover(os.path.join(ROOT,'cover',d['id']+'.jpg'),os.path.join(ROOT,'og',d['id']+'.jpg'),NIGHT if d['brand']=='CrazyBit' else (23,14,43))
    os.makedirs(os.path.join(ROOT,'c',d['id']),exist_ok=True)
    open(os.path.join(ROOT,'c',d['id'],'index.html'),'w',encoding='utf-8').write(page(d,kit))
fb=os.path.join(ROOT,'firebase.json'); conf=json.load(open(fb,encoding='utf-8'))
conf['hosting']['rewrites']=[{'source':'/'+d['link'],'destination':f"/c/{d['id']}/index.html"} for d,_ in VOCI]
open(fb,'w',encoding='utf-8').write(json.dumps(conf,indent=2,ensure_ascii=False)+'\n')
print('ok',len(VOCI))

# versioni di copertine e PDF nella pagina principale: chi ha gia' visitato il sito vede subito i file nuovi
VERS={d['id']:{'c':impronta('cover/'+d['id']+'.jpg'),'p':impronta('pdf/'+d['id']+'.pdf')} for d in DATA['documenti']}
idx=os.path.join(ROOT,'index.html'); t=open(idx,encoding='utf-8').read()
t,n=re.subn(r'const VERS = \{.*?\};',lambda m:'const VERS = '+json.dumps(VERS)+';',t,count=1)
assert n==1,'manca VERS in index.html'
open(idx,'w',encoding='utf-8',newline='').write(t)
