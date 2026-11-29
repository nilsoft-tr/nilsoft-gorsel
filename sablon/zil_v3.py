# -*- coding: utf-8 -*-
"""Uyarı Zili kartı (02.12.2026) — gece mavisi + turuncu/pembe alarm ışığı.
Arketip: dev nesne (3B zil + rozet rakamı) + sağda kademeli bildirim yığını.
Yazılan uyarılar yalnız programda olduğu bilinenler: devamsızlık + tutanak, deneme süresi,
18 yaş altı gece vardiyası, yıllık 270 saat FM sınırı, eski kart → kıdeme ekle, izin dönüşü gelmedi.
"""
import os, sys
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "out"); os.makedirs(OUT, exist_ok=True)
F = "/tmp/fonts2"

BASE = f"""
@font-face {{ font-family:"Brico"; src:url("file://{F}/Bricolage.ttf"); font-weight:200 800; font-stretch:75% 100%; }}
@font-face {{ font-family:"Plex"; src:url("file://{F}/PlexSans.ttf"); font-weight:100 700; font-stretch:85% 100%; }}
@font-face {{ font-family:"PlexMono"; src:url("file://{F}/PlexMono-SemiBold.ttf"); font-weight:600; }}
@font-face {{ font-family:"Kaushan"; src:url("file://{F}/KaushanScript.ttf"); }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
html,body {{ background:#000; }}
.cv {{ position:relative; overflow:hidden; width:1080px; font-family:"Plex",sans-serif; }}
.abs {{ position:absolute; }}
.hd {{ font-family:"Brico"; font-weight:800; font-stretch:75%; letter-spacing:-0.01em; line-height:.9; }}
.grad {{ -webkit-background-clip:text; background-clip:text; color:transparent; }}
.pill {{ display:inline-flex; align-items:center; gap:12px; border-radius:999px; font-weight:600; letter-spacing:.12em; }}
.chk {{ display:inline-flex; align-items:center; gap:12px; border-radius:999px; font-weight:600; white-space:nowrap; }}
.chk svg {{ width:24px; height:24px; flex:none; }}
.mono {{ font-family:"PlexMono"; font-weight:600; }}
"""

CHECK = lambda col: f'<svg viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ARROW_DOWN = lambda col: f'<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg>'
SPARK = lambda col, s=28: f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" aria-hidden="true"><path d="M12 1.5c.6 5.3 3.2 7.9 8.5 8.5-5.3.6-7.9 3.2-8.5 8.5-.6-5.3-3.2-7.9-8.5-8.5 5.3-.6 7.9-3.2 8.5-8.5z" fill="{col}"/></svg>'

def html(css, body, w, h):
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body><div class="cv" style="height:{h}px">{body}</div></body></html>'

def underline(w, c1, c2, sw=9):
    return (f'<svg viewBox="0 0 {w} 40" width="{w}" height="40" aria-hidden="true"><defs><linearGradient id="ug" x1="0" x2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<path d="M6,24 C{w*.25:.0f},12 {w*.6:.0f},8 {w-8},16" fill="none" stroke="url(#ug)" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<path d="M{w*.12:.0f},33 C{w*.4:.0f},25 {w*.7:.0f},23 {w*.9:.0f},27" fill="none" stroke="url(#ug)" stroke-width="{sw*.55:.1f}" stroke-linecap="round" opacity=".8"/></svg>')

CSS = """
.nz { background:
   radial-gradient(620px 620px at 22% 58%, rgba(255,122,61,.32), transparent 62%),
   radial-gradient(760px 520px at 100% 0%, rgba(255,77,128,.20), transparent 60%),
   radial-gradient(600px 600px at 100% 100%, rgba(98,92,255,.22), transparent 60%),
   radial-gradient(rgba(255,255,255,.09) 1.3px, transparent 1.6px) 0 0/24px 24px,
   linear-gradient(170deg,#141A4A 0%,#0C1135 50%,#070A22 100%); color:#fff; }
.gZ { background-image:linear-gradient(90deg,#FFB547 0%,#FF7A3D 45%,#FF4D80 100%); }
.nt { background:#fff; color:#151A3A; border-radius:22px; display:flex; align-items:center; gap:18px;
      box-shadow:0 26px 50px rgba(0,0,0,.45), 0 0 0 1px rgba(255,255,255,.4); }
.nt .ic { flex:none; border-radius:16px; display:grid; place-items:center; font-family:"Brico"; font-weight:800; color:#fff; }
.nt .tx { min-width:0; flex:1; }
.nt .tt { font-weight:700; line-height:1.15; }
.nt .sb { color:#5A6082; line-height:1.25; margin-top:3px; }
.nt .bt { flex:none; border-radius:999px; font-weight:700; white-space:nowrap; }
.nt .tm { flex:none; font-family:"PlexMono"; color:#8D92AE; }
.chkZ { background:rgba(255,255,255,.07); border:2px solid rgba(255,181,71,.45); color:#fff; }
.ctaZ { border-radius:34px; background:linear-gradient(95deg,#FFB547 0%,#FF7A3D 50%,#FF4D80 100%); color:#1A0B1E;
        display:flex; align-items:center; justify-content:space-between; box-shadow:0 22px 56px rgba(255,90,90,.35); }
.ctaZ .t { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:1; }
.ctaZ .s { font-weight:600; }
.ctaZ .go { border-radius:50%; background:#0C1135; display:grid; place-items:center; flex:none; }
"""

def bell(size):
    s = size
    return f'''<svg viewBox="0 0 400 440" width="{s}" height="{s*1.1:.0f}" aria-hidden="true">
<defs>
 <linearGradient id="bg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFD27A"/><stop offset=".45" stop-color="#FF9A3D"/><stop offset="1" stop-color="#E8462E"/></linearGradient>
 <linearGradient id="bg2" x1="0" x2="1"><stop offset="0" stop-color="#FFE3A3"/><stop offset="1" stop-color="#FF8A3D"/></linearGradient>
 <radialGradient id="hl" cx=".32" cy=".3" r=".45"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
</defs>
<g stroke="#FFB547" stroke-width="10" stroke-linecap="round" fill="none" opacity=".85">
 <path d="M48,150 C30,180 30,230 48,260"/><path d="M18,125 C-8,170 -8,240 18,285" opacity=".5"/>
 <path d="M352,150 C370,180 370,230 352,260"/><path d="M382,125 C408,170 408,240 382,285" opacity=".5"/>
</g>
<g transform="rotate(-12 200 220)">
 <circle cx="200" cy="58" r="20" fill="url(#bg2)"/>
 <path d="M200,70 C120,70 96,130 96,200 L96,268 C96,292 70,306 60,320 L340,320 C330,306 304,292 304,268 L304,200 C304,130 280,70 200,70 Z" fill="url(#bg1)"/>
 <path d="M200,70 C120,70 96,130 96,200 L96,268 C96,292 70,306 60,320 L340,320 C330,306 304,292 304,268 L304,200 C304,130 280,70 200,70 Z" fill="url(#hl)"/>
 <rect x="52" y="314" width="296" height="30" rx="15" fill="#C93A2A"/>
 <circle cx="200" cy="372" r="32" fill="url(#bg2)"/>
</g>
</svg>'''

def badge(n, d):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:#FF2E63;border:8px solid #0C1135;'
            f'display:grid;place-items:center;font-family:Brico;font-weight:800;font-stretch:75%;font-size:{int(d*.6)}px;color:#fff;'
            f'box-shadow:0 14px 34px rgba(255,46,99,.55)">{n}</div>')

NOTES = [
    ("!", "#FF2E63", "Devamsızlık", "Ahmet Y. · 2 iş günü gelmedi", ("Tutanak hazırla", "#FF2E63")),
    ("⏳", "#FF8A3D", "Deneme süresi bitiyor", "Elif K. · 5 gün kaldı", None),
    ("☾", "#7A6BFF", "18 yaş altı gece vardiyasında", "Can D. · Boyahane, 23:00–07:00", None),
    ("%", "#E8A700", "270 saat FM sınırına yaklaşıyor", "Murat S. · bu yıl 254 saat", None),
    ("↺", "#1FA97A", "Eski sicil kartı bulundu", "Zeynep A. · önceki çalışması", ("Kıdeme ekle", "#1FA97A")),
    ("→", "#2F8CFF", "İzin dönüşü gelmedi", "Hakan T. · izni dün bitti", None),
]

def note(i, w, sc=1.0):
    ic, col, tt, sb, bt = NOTES[i]
    f = lambda v: int(v * sc)
    btn = (f'<span class="bt" style="background:{bt[1]}1A;color:{bt[1]};border:2px solid {bt[1]};font-size:{f(16)}px;padding:{f(8)}px {f(14)}px">{bt[0]}</span>'
           if bt else f'<span class="tm" style="font-size:{f(15)}px">{["08:02","08:02","08:03","08:03","08:04","08:05"][i]}</span>')
    return (f'<div class="nt" style="width:{w}px;padding:{f(16)}px {f(18)}px">'
            f'<span class="ic" style="width:{f(54)}px;height:{f(54)}px;background:{col};font-size:{f(28)}px">{ic}</span>'
            f'<div class="tx"><div class="tt" style="font-size:{f(21)}px">{tt}</div><div class="sb" style="font-size:{f(17)}px">{sb}</div></div>{btn}</div>')

def panel_head(w, sc=1.0):
    f = lambda v: int(v * sc)
    return (f'<div style="width:{w}px;display:flex;align-items:center;justify-content:space-between;padding:0 6px {f(12)}px;color:#C9CCEA;'
            f'font-size:{f(17)}px;letter-spacing:.12em;font-weight:600"><span>🔔 UYARI ZİLİ · BUGÜN</span><span class="mono" style="color:#FFB547">6 YENİ</span></div>')

def card(story):
    W, H = 1080, (1920 if story else 1350)
    top = 190 if story else 64
    hs = 134 if story else 116
    b = f'<div class="abs" style="right:64px;top:{top-6}px"><img src="file://{D}/logo_white.png" style="width:{150 if story else 136}px"></div>'
    b += (f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(255,122,61,.14);'
          f'border:2px solid rgba(255,181,71,.55);color:#FFD9A8;font-size:{20 if story else 18}px">{SPARK("#FFB547",22)}UYARI ZİLİ · nilSOFT PDKS</div>')
    ty = top + (96 if story else 84)
    b += f'''<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px">
<div>Gözden kaçan</div><div class="gZ grad" style="padding-bottom:.06em">hiçbir şey</div><div>kalmasın.</div></div>'''
    b += f'<div class="abs" style="left:66px;top:{ty + int(hs*2.66)}px">{underline(420 if story else 360, "#FFB547", "#FF4D80")}</div>'
    if not story:
        b += f'<div class="abs" style="left:44px;top:575px">{bell(320)}</div>'
        b += f'<div class="abs" style="left:262px;top:565px">{badge(6, 116)}</div>'
        b += '<div class="abs" style="left:52px;top:972px;font-family:Kaushan;font-size:44px;color:#FFB547;transform:rotate(-6deg);white-space:nowrap">siz sormadan!</div>'
        x0, y0, w = 420, 500, 610
        b += f'<div class="abs" style="left:{x0}px;top:{y0}px">{panel_head(w)}</div>'
        y = y0 + 40
        for i in range(6):
            b += f'<div class="abs" style="left:{x0 + (i%2)*-14}px;top:{y}px;transform:rotate({[-1.2,.8,-.6,1,-.8,.6][i]}deg)">{note(i, w)}</div>'
            y += 92
        chips = [("Tek tıkla tutanak", 268), ("İş Kanunu sınırları", 290), ("Sabah özeti e-postası", 318)]
        x = 64
        for t, cw in chips:
            b += f'<div class="abs chk chkZ" style="left:{x}px;top:1100px;padding:12px 20px;font-size:21px">{CHECK("#FFB547")}{t}</div>'
            x += cw + 14
        b += f'''<div class="abs ctaZ" style="left:56px;right:56px;top:1196px;height:100px;padding:0 18px 0 34px">
<div><div class="t" style="font-size:50px">Ücretsiz demo</div><div class="s" style="font-size:19px;margin-top:4px">Kendi verinizle canlı gösterim · 0 541 796 58 10</div></div>
<div class="go" style="width:68px;height:68px">{ARROW_DOWN("#FFB547")}</div></div>'''
    else:
        b += f'<div class="abs" style="left:560px;top:520px">{bell(400)}</div>'
        b += f'<div class="abs" style="left:860px;top:520px">{badge(6, 140)}</div>'
        b += '<div class="abs" style="left:76px;top:745px;font-family:Kaushan;font-size:62px;color:#FFB547;transform:rotate(-6deg);white-space:nowrap">siz sormadan!</div>'
        x0, y0, w = 64, 930, 952
        b += f'<div class="abs" style="left:{x0}px;top:{y0}px">{panel_head(w, 1.15)}</div>'
        y = y0 + 46
        for k, i in enumerate([0, 1, 2, 4]):
            b += f'<div class="abs" style="left:{x0 + (k%2)*12}px;top:{y}px;transform:rotate({[-1,.7,-.5,.8][k]}deg)">{note(i, w-12, 1.15)}</div>'
            y += 104
        chips = [("Tek tıkla tutanak", 290), ("İş Kanunu sınırları", 314)]
        x = 64
        for t, cw in chips:
            b += f'<div class="abs chk chkZ" style="left:{x}px;top:1424px;padding:12px 22px;font-size:23px">{CHECK("#FFB547")}{t}</div>'
            x += cw + 16
        b += f'''<div class="abs ctaZ" style="left:56px;right:56px;top:1516px;height:100px;padding:0 20px 0 38px">
<div><div class="t" style="font-size:50px">Ücretsiz demo</div><div class="s" style="font-size:20px;margin-top:4px">Kendi verinizle canlı gösterim · 0 541 796 58 10</div></div>
<div class="go" style="width:70px;height:70px">{ARROW_DOWN("#FFB547")}</div></div>'''
    return html(CSS, f'<div class="nz" style="position:absolute;inset:0">{b}</div>', W, H)

JOBS = [("2026-12-02_uyari_zili", card(False), 1350), ("2026-12-02_uyari_zili_story", card(True), 1920)]

if __name__ == "__main__":
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(device_scale_factor=1)
        for name, h, H in JOBS:
            path = os.path.join(OUT, name + ".html"); open(path, "w", encoding="utf-8").write(h)
            pg.set_viewport_size({"width": 1080, "height": H}); pg.goto("file://" + path)
            pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            fams = pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family)")
            pg.screenshot(path=os.path.join(OUT, name + ".png"), clip={"x": 0, "y": 0, "width": 1080, "height": H})
            print(name, sorted(set(fams)))
        br.close()
