#!/usr/bin/env python3
"""Картинки примеров мебели (img/mebel/*.webp, og-*.jpg) — тем же движком, что на сайте. Запуск: python3 nashdekor-build/mebel/render.py [код …]. Нужны playwright, Pillow."""
import base64, io, os, sys, json
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "..", "0f7s1eez", "img", "mebel"); os.makedirs(OUT, exist_ok=True)
ns = {}; t = open(os.path.join(HERE, "mebel.py"), encoding="utf-8").read(); exec(t[t.index("EX = ["):t.index("def model")], ns)
want = sys.argv[1:]; VIEW = {"s-nisha": {"open": .9, "az": .12}, "s-kupe": {"open": .55, "az": .3}, "t-oreh": {"ev": 1}, "k-grafit": {"az": -.32}, "k-studiya": {"az": -.3}, "g-stena": {"az": .28}, "kp-grafit": {"open": .6, "az": .2}, "p-uzkaya": {"open": .9, "az": .13}, "p-otkr": {"az": .25}, "v-potolok": {"open": .75, "az": .2}, "u-sinyaya": {"az": -.72}, "w-dub": {"open": .85, "only": [1, 2], "az": .33, "dx": 260, "z": .92}, "w-belyy": {"az": .4, "dx": 300, "z": .92}}
JS = """([q,o,W,H,n])=>{ if(!window.V||V.opt.w!==W){ const c=document.createElement('canvas'); document.body.replaceChildren(c); window.V=new NDView(c,{manual:true,keep:true,w:W,h:H,dpr:1}); }
 const u=new URLSearchParams(q),s=Object.assign({},NDModel.DEF[u.get('t')]); for(const[k,v]of u)s[k]=v!==''&&isFinite(+v)?+v:v; const b=NDModel.build(s,{rate:{},slat:{}}); V.keyx=b.B?(s.mir?-.5:.5):s.t==="wc"?.5:-.62; V.setScene(b.scene); V.evening=o.ev||0; const z=b.B||600;
 const f=V.fit([0,0,0,b.W,b.info.h,b.B||620],W/H>1.6?.80:.86,{az:o.az??(b.B?.72:.36),el:b.B?.15:.08,my:W/H>1.6?.98:1}); if(o.z)f.dist*=o.z; if(o.dx)f.tgt[0]+=o.dx; Object.assign(V,f); V.bounds={c:[b.W/2,b.info.h*.5,z*.5],r:Math.hypot(b.W/2+520,b.info.h/2+260,z*.5+250)};
 if(o.open){V.groups.forEach((g,i)=>{if(g.k!=='z'&&(!o.only||o.only.includes(i)))g.t=g.to=o.open;});V.upload(1,V.dyn);} V.still(n); return V.cv.toDataURL('image/png')}"""
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]); pg = b.new_page(); pg.set_content("<body></body>")
    pg.on("pageerror", lambda e: print("ERR", e))
    for f in ("engine.js", "model.js"): pg.add_script_tag(path=os.path.join(HERE, f))
    def shot(q, o, W, H): return Image.open(io.BytesIO(base64.b64decode(pg.evaluate(JS, [q, o, W, H, 40]).split(",")[1]))).convert("RGB")
    for c, q, n in ns["EX"]:
        if want and c not in want: continue
        shot(q, VIEW.get(c, {}), 1200, 900).save(os.path.join(OUT, c + ".webp"), quality=82, method=6); print(c, os.path.getsize(os.path.join(OUT, c + ".webp")) // 1024, "КБ", flush=True)
    if not want or "og" in want:
        for t, c in (("kitchen", "k-shalfey"), ("wardrobe", "s-nisha"), ("closet", "g-ugol"), ("tv", "t-dub"), ("wc", "w-dub")):
            shot(next(q for k, q, _ in ns["EX"] if k == c), VIEW.get(c, {}), 1200, 630).save(os.path.join(OUT, "og-%s.jpg" % t), quality=86); print("og", t, flush=True)
    b.close()
