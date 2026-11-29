# -*- coding: utf-8 -*-
"""nilSOFT PDKS — modül hikâye serisi (1080x1920). Her kare ayrı renk dünyası ve düzen.
Çalıştır: python3 seri.py [s1 s2 ...]   (boş bırakılırsa hepsi)
Gerçek görüntüler: patron_ekrani.png, servis_harita.png. Telefon / tablet / çizelge ekranları temsilî çizimdir."""
import os, sys, math, re, importlib.util, contextlib, io
import qrcode
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "out"); os.makedirs(OUT, exist_ok=True)
F = "/tmp/fonts2"
TOP, BOT = 196, 1590          # hikâye güvenli alanı

BASE = """
@font-face { font-family:"Brico"; src:url("file://{F}/Bricolage.ttf"); font-weight:200 800; font-stretch:75% 100%; }
@font-face { font-family:"Plex"; src:url("file://{F}/PlexSans.ttf"); font-weight:100 700; font-stretch:85% 100%; }
@font-face { font-family:"PlexMono"; src:url("file://{F}/PlexMono-SemiBold.ttf"); font-weight:600; }
@font-face { font-family:"Kaushan"; src:url("file://{F}/KaushanScript.ttf"); }
* { box-sizing:border-box; margin:0; padding:0; }
html,body { background:#000; }
.cv { position:relative; overflow:hidden; width:1080px; height:1920px; font-family:"Plex",sans-serif; }
.abs { position:absolute; }
.hd { font-family:"Brico"; font-weight:800; font-stretch:75%; letter-spacing:-0.01em; line-height:.9; white-space:nowrap; }
.br { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:1; white-space:nowrap; }
.kau { font-family:"Kaushan"; white-space:nowrap; }
.mono { font-family:"PlexMono"; }
.tag { display:inline-flex; align-items:center; gap:12px; border-radius:999px; font-weight:700; letter-spacing:.12em; white-space:nowrap; font-size:19px; padding:11px 22px; }
.sub { font-weight:500; line-height:1.34; }
.sub b { font-weight:700; }
.chips { display:flex; flex-wrap:wrap; gap:14px; }
.chk { display:inline-flex; align-items:center; gap:11px; border-radius:999px; font-weight:600; white-space:nowrap; font-size:25px; padding:13px 22px; }
.chk svg { flex:none; }
.cta { position:absolute; left:56px; right:56px; top:1478px; height:106px; border-radius:34px; display:flex; align-items:center; justify-content:space-between; padding:0 20px 0 38px; }
.cta .t { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:1; font-size:54px; }
.cta .s { font-weight:600; white-space:nowrap; font-size:21px; margin-top:4px; }
.cta .go { border-radius:50%; display:grid; place-items:center; flex:none; width:74px; height:74px; }
/* telefon (400 px tasarım genişliği; zoom ile ölçeklenir) */
.ph { position:relative; width:400px; height:820px; border-radius:60px; background:#06080E; padding:13px; box-shadow:0 50px 90px rgba(0,0,0,.45), inset 0 0 0 2px rgba(255,255,255,.14); }
.ph-s { position:relative; width:100%; height:100%; border-radius:48px; overflow:hidden; }
.ph-n { position:absolute; top:25px; left:50%; transform:translateX(-50%); width:108px; height:30px; border-radius:15px; background:#06080E; z-index:5; }
.stb { display:flex; justify-content:space-between; align-items:center; padding:22px 30px 0; font-size:15px; font-weight:700; }
.stb i { display:inline-block; width:24px; height:11px; border-radius:3px; border:1.5px solid currentColor; position:relative; opacity:.9; }
.stb i::after { content:""; position:absolute; left:1.5px; top:1.5px; bottom:1.5px; width:14px; border-radius:1px; background:currentColor; }
""".replace("{F}", F)

def CHECK(col, s=26, w=3):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
def ARROW(col, s=40):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg>'
def SPARK(col, s=20):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" aria-hidden="true"><path d="M12 1.5c.6 5.3 3.2 7.9 8.5 8.5-5.3.6-7.9 3.2-8.5 8.5-.6-5.3-3.2-7.9-8.5-8.5 5.3-.6 7.9-3.2 8.5-8.5z" fill="{col}"/></svg>'
def ICON(name, col, s=30, w=2.4):
    P = {"pin": '<path d="M12 21s-6.5-5.6-6.5-10.4a6.5 6.5 0 1 1 13 0C18.5 15.4 12 21 12 21z"/><circle cx="12" cy="10.4" r="2.4"/>',
         "shield": '<path d="M12 3l7.5 2.8v5.4c0 4.6-3.1 8-7.5 9.8-4.4-1.8-7.5-5.2-7.5-9.8V5.8L12 3z"/><path d="M8.6 12.2l2.4 2.4 4.4-4.6"/>',
         "clock": '<circle cx="12" cy="12" r="8.6"/><path d="M12 7.2V12l3.2 2"/>',
         "user": '<circle cx="12" cy="8.4" r="3.6"/><path d="M4.8 20c.8-3.6 3.6-5.6 7.2-5.6s6.4 2 7.2 5.6"/>',
         "list": '<path d="M8.5 7h11M8.5 12h11M8.5 17h11"/><circle cx="4.6" cy="7" r="1"/><circle cx="4.6" cy="12" r="1"/><circle cx="4.6" cy="17" r="1"/>',
         "cal": '<rect x="4" y="5.5" width="16" height="14.5" rx="2.4"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
         "wallet": '<rect x="3.5" y="6.5" width="17" height="12.5" rx="2.6"/><path d="M15.5 12.8h5M3.5 10h17"/>',
         "qr": '<rect x="4" y="4" width="6.4" height="6.4" rx="1"/><rect x="13.6" y="4" width="6.4" height="6.4" rx="1"/><rect x="4" y="13.6" width="6.4" height="6.4" rx="1"/><path d="M13.6 13.6h3v3M20 13.6v6.4h-3.4M13.6 20v-1"/>',
         "bus": '<rect x="4.5" y="4.5" width="15" height="12.5" rx="2.6"/><path d="M4.5 11.5h15M8 20v-3M16 20v-3"/><circle cx="8.2" cy="14.3" r=".9"/><circle cx="15.8" cy="14.3" r=".9"/>',
         "wifi": '<path d="M4 9.5a12 12 0 0 1 16 0M7 13a7.6 7.6 0 0 1 10 0"/><circle cx="12" cy="17" r="1.2"/><path d="M4 20L20 4"/>'}
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'
def underline(w, c1, c2, uid="ug"):
    return (f'<svg viewBox="0 0 {w} 40" width="{w}" height="40" aria-hidden="true"><defs><linearGradient id="{uid}" x1="0" x2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<path d="M6,24 C{w*.25:.0f},12 {w*.6:.0f},8 {w-8},16" fill="none" stroke="url(#{uid})" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{w*.12:.0f},33 C{w*.4:.0f},25 {w*.7:.0f},23 {w*.9:.0f},27" fill="none" stroke="url(#{uid})" stroke-width="5" stroke-linecap="round" opacity=".8"/></svg>')

def qr_svg(size, fg="#0B0D12", bg="#fff", data="https://nilyazilim.com.tr", quiet=2):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(data); q.make()
    m = q.get_matrix(); n = len(m)
    r = "".join(f'<rect x="{x}" y="{y}" width="1.03" height="1.03"/>' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg viewBox="{-quiet} {-quiet} {n+2*quiet} {n+2*quiet}" width="{size}" height="{size}" shape-rendering="crispEdges" style="display:block">'
            f'<rect x="{-quiet}" y="{-quiet}" width="{n+2*quiet}" height="{n+2*quiet}" fill="{bg}"/><g fill="{fg}">{r}</g></svg>')

def logo(kind="white", top=TOP-6, right=64, w=150, extra=""):
    return f'<div class="abs" style="right:{right}px;top:{top}px"><img src="file://{D}/logo_{kind}.png" style="width:{w}px;display:block;{extra}"></div>'
def tag(txt, spark="#fff", top=TOP+10):
    return f'<div class="abs tag" style="left:64px;top:{top}px">{SPARK(spark)}{txt}</div>'
def head(l1, l2, top=TOP+100, size=132, cls2="grad"):
    return f'<div class="abs hd" style="left:60px;top:{top}px;font-size:{size}px"><div>{l1}</div><div class="{cls2}" style="display:inline-block;padding-bottom:.06em">{l2}</div></div>'
def cta(arrow, small="Kendi verinizle canlı gösterim · 0 541 796 58 10"):
    return (f'<div class="cta"><div><div class="t">Ücretsiz demo</div><div class="s">{small}</div></div>'
            f'<div class="go">{ARROW(arrow)}</div></div>')
def chips(items, top, col, left=56, right=40, cls=""):
    c = "".join(f'<span class="chk {cls}">{CHECK(col)}{t}</span>' for t in items)
    return f'<div class="abs chips" style="left:{left}px;right:{right}px;top:{top}px">{c}</div>'
def phone(screen, zoom=1.0, rot=0, style=""):
    return f'<div class="ph" style="zoom:{zoom};transform:rotate({rot}deg);{style}"><div class="ph-n"></div><div class="ph-s">{screen}</div></div>'
def page(css, body):
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body><div class="cv">{body}</div></body></html>'

# ============================================================== S1 — QR ile giriş-çıkış (antrasit + neon yeşil)
def s1():
    css = """
.cv { color:#fff; background:
  radial-gradient(760px 620px at 0% 8%, rgba(198,255,61,.22), transparent 62%),
  radial-gradient(820px 760px at 100% 78%, rgba(60,220,160,.16), transparent 62%),
  linear-gradient(rgba(255,255,255,.045) 1px, transparent 1px) 0 0/54px 54px,
  linear-gradient(90deg, rgba(255,255,255,.045) 1px, transparent 1px) 0 0/54px 54px,
  linear-gradient(180deg,#14171B,#0B0D10); }
.grad { color:#C6FF3D; }
.tag { background:rgba(198,255,61,.12); border:2px solid rgba(198,255,61,.55); color:#E9FFB0; }
.sub { color:#C9D1CC; } .sub b { color:#fff; }
.scan { width:100%; height:100%; background:radial-gradient(420px 380px at 50% 40%, #2A3138, #0C0F13 70%); color:#fff; }
.scan .t { text-align:center; margin-top:52px; font-size:19px; font-weight:600; color:#DCE4DF; }
.vf { position:relative; width:262px; height:262px; margin:26px auto 0; display:grid; place-items:center; }
.vf i { position:absolute; width:46px; height:46px; border:6px solid #C6FF3D; }
.vf .tl { left:0; top:0; border-right:0; border-bottom:0; border-radius:16px 0 0 0; }
.vf .tr { right:0; top:0; border-left:0; border-bottom:0; border-radius:0 16px 0 0; }
.vf .bl { left:0; bottom:0; border-right:0; border-top:0; border-radius:0 0 0 16px; }
.vf .brc { right:0; bottom:0; border-left:0; border-top:0; border-radius:0 0 16px 0; }
.vf .qr { border-radius:12px; overflow:hidden; box-shadow:0 12px 30px rgba(0,0,0,.5); }
.laser { position:absolute; left:14px; right:14px; top:54%; height:3px; background:#C6FF3D; box-shadow:0 0 18px 4px rgba(198,255,61,.7); border-radius:2px; }
.okc { margin:34px 22px 0; background:#fff; color:#10151A; border-radius:22px; padding:18px 18px; display:flex; align-items:center; gap:14px; box-shadow:0 18px 40px rgba(0,0,0,.45); }
.okc .ic { flex:none; width:52px; height:52px; border-radius:50%; background:#1DB954; display:grid; place-items:center; }
.okc b { display:block; font-size:21px; line-height:1.2; }
.okc span { font-size:15.5px; color:#5B6770; font-weight:600; }
.mini { margin:14px 22px 0; display:flex; gap:10px; }
.mini div { flex:1; background:rgba(255,255,255,.09); border:1px solid rgba(255,255,255,.14); border-radius:16px; padding:12px 0; text-align:center; font-size:14px; font-weight:700; color:#DCE4DF; }
.mini div.on { background:#C6FF3D; color:#10151A; border-color:#C6FF3D; }
.hr { margin:12px 22px 0; background:rgba(255,255,255,.07); border:1px solid rgba(255,255,255,.12); border-radius:16px; padding:13px 16px; display:flex; justify-content:space-between; align-items:center; font-size:15px; font-weight:600; color:#DCE4DF; }
.hr em { font-style:normal; font-family:"PlexMono"; color:#C6FF3D; font-size:15px; }
.hr.t { background:none; border:0; padding:6px 6px 0; font-size:13px; letter-spacing:.14em; color:#8E9A93; font-weight:700; }
.fc { position:absolute; display:flex; align-items:center; gap:16px; background:#fff; color:#10151A; border-radius:24px; padding:18px 24px 18px 18px; box-shadow:0 30px 60px rgba(0,0,0,.5); white-space:nowrap; }
.fc .ic { flex:none; width:62px; height:62px; border-radius:18px; background:#10151A; display:grid; place-items:center; }
.fc b { display:block; font-size:27px; line-height:1.15; font-weight:700; }
.fc span { font-size:19px; color:#5B6770; font-weight:600; }
.fc em { position:absolute; right:-12px; top:-12px; width:38px; height:38px; border-radius:50%; background:#C6FF3D; display:grid; place-items:center; box-shadow:0 6px 14px rgba(0,0,0,.3); }
.cta { background:#C6FF3D; color:#10151A; box-shadow:0 20px 50px rgba(198,255,61,.25); } .cta .go { background:#10151A; }
"""
    scr = (f'<div class="scan"><div class="stb"><span>08:02</span><i></i></div><div class="t">QR kodu çerçeveye getirin</div>'
           f'<div class="vf"><i class="tl"></i><i class="tr"></i><i class="bl"></i><i class="brc"></i><div class="qr">{qr_svg(204)}</div><div class="laser"></div></div>'
           f'<div class="okc"><span class="ic">{CHECK("#fff", 30, 3.4)}</span><div><b>Giriş kaydedildi</b><span>08:02 · Ana Kapı</span></div></div>'
           f'<div class="mini"><div class="on">QR</div><div>Buton</div><div>Saha</div></div>'
           f'<div class="hr t">BUGÜN</div><div class="hr"><span>Giriş · Ana Kapı</span><em>08:02</em></div><div class="hr"><span>Çıkış</span><em style="color:#8E9A93">—</em></div></div>')
    def fc(x, y, icon, a, b, rot):
        side = f'left:{x}px' if x >= 0 else f'right:{-x}px'
        return (f'<div class="fc" style="{side};top:{y}px;transform:rotate({rot}deg)"><span class="ic">{ICON(icon, "#C6FF3D", 34)}</span>'
                f'<div><b>{a}</b><span>{b}</span></div><em>{CHECK("#10151A", 22, 3.6)}</em></div>')
    b = logo("white") + tag("PERSONEL MOBİL · QR İLE GİRİŞ-ÇIKIŞ", "#C6FF3D")
    b += head("QR’ı okut,", "mesai başlasın.")
    b += f'<div class="abs sub" style="left:64px;top:{TOP+366}px;width:900px;font-size:29px"><b>QR kod ile giriş-çıkış.</b> Konum, sahte GPS ve saat değiştirme kontrolü kaydın yanında.</div>'
    b += f'<div class="abs" style="left:356px;top:690px">{phone(scr, zoom=0.92, rot=3)}</div>'
    b += fc(40, 760, "pin", "Konum doğrulama", "İşyerinde mi? Kontrol edilir", -4)
    b += fc(-40, 1010, "shield", "Sahte GPS tespiti", "Şüpheli kayıt işaretlenir", 4)
    b += fc(40, 1296, "clock", "Saat değiştirme kontrolü", "Saat sunucudan alınır", -3)
    b += cta("#C6FF3D")
    return page(css, b)

# ============================================================== S2 — Saha Personeli Modu (petrol + mercan)
def s2():
    css = """
.cv { color:#fff; background:
  radial-gradient(820px 660px at 100% 0%, rgba(255,120,96,.34), transparent 62%),
  radial-gradient(800px 760px at 0% 100%, rgba(40,220,200,.22), transparent 62%),
  radial-gradient(rgba(255,255,255,.09) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(165deg,#0B5560 0%,#073F49 50%,#052B33 100%); }
.grad { background-image:linear-gradient(90deg,#FFB199,#FF6B5E); -webkit-background-clip:text; background-clip:text; color:transparent; }
.tag { background:rgba(255,140,120,.14); border:2px solid rgba(255,150,130,.6); color:#FFE1D8; }
.sub { color:#CFE6E4; } .sub b { color:#fff; }
.map { position:absolute; border-radius:34px; overflow:hidden; border:7px solid #fff; box-shadow:0 46px 90px rgba(0,16,20,.6); background:#E9F1EC; }
.lb { position:absolute; background:#fff; color:#0C2A30; border-radius:18px; padding:12px 18px 12px 14px; box-shadow:0 16px 34px rgba(0,30,36,.32); display:flex; align-items:center; gap:12px; white-space:nowrap; }
.lb .tm { font-family:"PlexMono"; font-size:21px; background:#0C2A30; color:#fff; border-radius:10px; padding:6px 10px; }
.lb b { display:block; font-size:22px; line-height:1.15; }
.lb span { font-size:16.5px; color:#4C6A6E; font-weight:600; }
.lb.out .tm { background:#FF6B5E; }
.chk { background:rgba(255,255,255,.10); border:2px solid rgba(255,255,255,.26); }
.cta { background:linear-gradient(95deg,#FFB199,#FF6B5E); color:#052B33; box-shadow:0 20px 50px rgba(255,107,94,.3); } .cta .go { background:#052B33; }
"""
    W, H = 954, 600
    roads = ["M-20,150 C200,120 420,190 640,150 S900,90 990,130", "M-20,360 C180,330 380,400 600,372 S860,330 990,350", "M-20,520 C240,500 520,560 990,500",
             "M170,-20 C190,160 140,330 180,620", "M470,-20 C440,180 500,360 460,620", "M760,-20 C790,170 730,380 780,620",
             "M-20,40 C300,260 620,300 990,580"]
    rd = "".join(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{26 if i<6 else 34}" stroke-linecap="round"/>' for i, d in enumerate(roads))
    rd += "".join(f'<path d="{d}" fill="none" stroke="#D5DED8" stroke-width="2" stroke-dasharray="{"0" if i<6 else "14 12"}"/>' for i, d in enumerate(roads))
    parks = '<path d="M520,40 q110,-30 190,30 q30,70 -60,90 q-130,30 -150,-40 z" fill="#CDE8C9"/><path d="M40,410 q70,-40 120,10 q20,60 -50,70 q-80,0 -70,-80 z" fill="#CDE8C9"/>'
    river = '<path d="M-20,270 C140,230 260,300 400,262 S660,200 990,250" fill="none" stroke="#B9DDF2" stroke-width="30" stroke-linecap="round"/>'
    blocks = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#DDE6DF"/>' for x, y, w, h in
                     [(230, 60, 150, 60), (230, 190, 180, 50), (560, 190, 130, 44), (220, 410, 190, 70), (540, 410, 170, 60), (820, 180, 110, 130), (820, 400, 110, 60), (40, 60, 90, 60), (40, 190, 90, 110)])
    pts = [(180, 150), (470, 372), (780, 500)]
    route = f'<path d="M{pts[0][0]},{pts[0][1]} C300,190 380,330 {pts[1][0]},{pts[1][1]} S700,430 {pts[2][0]},{pts[2][1]}" fill="none" stroke="#FF6B5E" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 18"/>'
    pins = "".join(f'<g transform="translate({x},{y})"><circle r="30" fill="rgba(255,107,94,.22)"/><path d="M0,-46 C-19,-46 -30,-32 -30,-17 C-30,4 0,26 0,26 C0,26 30,4 30,-17 C30,-32 19,-46 0,-46z" fill="#FF6B5E" stroke="#fff" stroke-width="5"/><circle cy="-18" r="10" fill="#fff"/></g>' for x, y in pts)
    svg = f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="display:block" aria-hidden="true"><rect width="{W}" height="{H}" fill="#E9F1EC"/>{parks}{blocks}{river}{rd}{route}{pins}</svg>'
    mx, my = 56, 770
    def lb(x, y, tm, a, bb, cls=""):
        return f'<div class="lb {cls}" style="left:{x}px;top:{y}px"><span class="tm">{tm}</span><div><b>{a}</b><span>{bb}</span></div></div>'
    b = logo("white") + tag("PERSONEL MOBİL · SAHA PERSONELİ MODU", "#FF8F7E")
    b += head("Sahadaki ekip", "nerede giriş yaptı?", size=124)
    b += f'<div class="abs sub" style="left:64px;top:{TOP+352}px;width:940px;font-size:29px">Saha personeli bulunduğu yerden giriş-çıkış yapar; <b>konumun adı kayda otomatik eklenir.</b></div>'
    b += f'<div class="map" style="left:{mx}px;top:{my}px;width:{W+14}px;height:{H+14}px;transform:rotate(-1.6deg)">{svg}</div>'
    b += lb(mx + 232, my + 44, "09:12", "Giriş · Organize Sanayi", "Honaz / Denizli")
    b += lb(mx + 96, my + 282, "12:40", "Ziyaret · Bayramyeri", "Merkezefendi / Denizli")
    b += lb(mx + 420, my + 520, "17:05", "Çıkış · Çarşı Mah.", "Sarayköy / Denizli", "out")
    b += chips(["Her yerden giriş-çıkış", "Adresiyle birlikte kayıt", "Mesafe sınırı yok"], 1412, "#FF8F7E", right=30)
    b += cta("#FF8F7E")
    return page(css, b)

# ============================================================== S3 — Personel Mobil (açık mint + yeşil)
def s3():
    css = """
.cv { color:#06392A; background:
  radial-gradient(rgba(6,57,42,.10) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(180deg,#F1FFF8,#DDF7EA); }
.blob { position:absolute; border-radius:50%; background:linear-gradient(140deg,#22D18B,#0FA59A); }
.grad { background-image:linear-gradient(90deg,#0FA36B,#0C8F9A); -webkit-background-clip:text; background-clip:text; color:transparent; }
.tag { background:#06392A; color:#D9FFEE; }
.sub { color:#2C5A4B; } .sub b { color:#06392A; }
.hm { width:100%; height:100%; background:#F3F6F5; color:#10241D; }
.hm .top { background:linear-gradient(140deg,#1FCB87,#0E9F95); color:#fff; padding:0 0 26px; border-radius:0 0 34px 34px; }
.hm .top .n { padding:26px 26px 0; font-size:15px; font-weight:700; letter-spacing:.08em; opacity:.92; }
.hm .top h4 { padding:6px 26px 0; font-size:28px; line-height:1.15; font-weight:700; }
.hm .top p { padding:4px 26px 0; font-size:15.5px; opacity:.92; font-weight:500; }
.gc { display:flex; gap:12px; margin:-2px 20px 0; transform:translateY(18px); }
.gc div { flex:1; border-radius:22px; padding:18px 0 16px; text-align:center; color:#fff; font-weight:700; font-size:21px; letter-spacing:.06em; box-shadow:0 12px 24px rgba(0,0,0,.16); }
.gc .g { background:#12B76A; } .gc .c { background:#F0584B; }
.seg { margin:36px 20px 0; display:flex; background:#E3E9E7; border-radius:16px; padding:5px; }
.seg span { flex:1; text-align:center; padding:9px 0; border-radius:12px; font-size:15.5px; font-weight:700; color:#56706A; }
.seg .on { background:#fff; color:#0C7A5A; box-shadow:0 2px 8px rgba(0,0,0,.1); }
.tl2 { margin:16px 20px 0; display:grid; grid-template-columns:1fr 1fr; gap:12px; }
.tl2 div { background:#fff; border-radius:20px; padding:15px 14px; display:flex; align-items:center; gap:11px; font-size:15.5px; font-weight:700; box-shadow:0 6px 16px rgba(10,40,30,.07); }
.tl2 i { flex:none; width:40px; height:40px; border-radius:12px; display:grid; place-items:center; }
.last { margin:16px 20px 0; background:#E4F7EE; border-radius:18px; padding:14px 16px; display:flex; align-items:center; gap:10px; font-size:15px; font-weight:700; color:#0C7A5A; }
.nav { position:absolute; left:0; right:0; bottom:0; height:84px; background:#fff; border-top:1px solid #E3E9E7; display:flex; justify-content:space-around; align-items:center; padding-bottom:14px; }
.nav i { width:46px; height:46px; border-radius:14px; display:grid; place-items:center; }
.nav i.on { background:#E4F7EE; }
.bl { position:absolute; left:64px; display:flex; align-items:center; gap:18px; }
.bl .ic { flex:none; width:74px; height:74px; border-radius:22px; background:#06392A; display:grid; place-items:center; box-shadow:0 14px 28px rgba(6,57,42,.22); }
.bl b { display:block; font-size:30px; line-height:1.15; font-weight:700; white-space:nowrap; }
.bl span { font-size:20px; color:#3B6657; font-weight:600; white-space:nowrap; }
.store { display:inline-flex; align-items:center; gap:10px; background:#06392A; color:#fff; border-radius:16px; padding:12px 20px; font-size:22px; font-weight:700; white-space:nowrap; }
.cta { background:#06392A; color:#fff; box-shadow:0 20px 50px rgba(6,57,42,.3); } .cta .t { color:#7CF2BD; } .cta .go { background:#7CF2BD; }
"""
    def tile(icon, col, t): return f'<div><i style="background:{col}22">{ICON(icon, col, 24, 2.6)}</i>{t}</div>'
    scr = (f'<div class="hm"><div class="top"><div class="stb"><span>08:02</span><i></i></div><div class="n">nilSOFT PDKS MOBİL</div><h4>Günaydın, Ayşe</h4><p>30 Kasım Pazartesi · Dokuma</p>'
           f'<div class="gc"><div class="g">GİRİŞ</div><div class="c">ÇIKIŞ</div></div></div>'
           f'<div class="seg"><span class="on">QR</span><span>Buton</span><span>Saha</span></div>'
           f'<div class="tl2">{tile("list", "#2563EB", "Hareketlerim")}{tile("cal", "#7C3AED", "İzin talebi")}{tile("wallet", "#EA580C", "Avans talebi")}{tile("user", "#0C8F9A", "Profilim")}</div>'
           f'<div class="last">{CHECK("#0C7A5A", 22, 3.2)}Son hareket: Giriş 08:02 · Ana Kapı</div>'
           f'<div class="nav"><i class="on">{ICON("qr", "#0C7A5A", 26)}</i><i>{ICON("list", "#8AA39B", 26)}</i><i>{ICON("cal", "#8AA39B", 26)}</i><i>{ICON("user", "#8AA39B", 26)}</i></div></div>')
    def bl(y, icon, a, bb): return f'<div class="bl" style="top:{y}px"><span class="ic">{ICON(icon, "#7CF2BD", 40)}</span><div><b>{a}</b><span>{bb}</span></div></div>'
    b = '<div class="blob" style="width:900px;height:900px;left:540px;top:610px"></div>'
    b += logo("navy", extra="filter:brightness(0) saturate(100%) invert(16%) sepia(35%) saturate(1700%) hue-rotate(118deg)") + tag("PERSONEL MOBİL", "#7CF2BD")
    b += head("Mesai takibi", "artık cepte.")
    b += f'<div class="abs sub" style="left:64px;top:{TOP+366}px;width:560px;font-size:28px">Personel giriş-çıkışını telefonundan yapar, <b>taleplerini oradan gönderir.</b></div>'
    b += bl(770, "qr", "QR, buton ya da saha", "Üç giriş-çıkış yöntemi")
    b += bl(900, "cal", "İzin ve avans talebi", "Telefondan gönderilir")
    b += bl(1030, "list", "Hareket geçmişi", "Kendi giriş-çıkışlarını görür")
    b += bl(1160, "wifi", "İnternet yokken de", "Kaydeder, sonra iletir")
    b += f'<div class="abs" style="left:64px;top:1318px;display:flex;gap:14px"><span class="store">App Store</span><span class="store">Google Play</span></div>'
    b += f'<div class="abs" style="left:632px;top:634px">{phone(scr, zoom=1.0, rot=4)}</div>'
    b += cta("#06392A")
    return page(css, b)

# ============================================================== S4 — Yönetici Mobil (gece mavisi + camgöbeği)
def s4():
    css = """
.cv { color:#fff; background:
  linear-gradient(118deg, transparent 0 46%, rgba(34,211,238,.10) 46% 62%, transparent 62%),
  radial-gradient(820px 700px at 100% 6%, rgba(56,120,255,.42), transparent 62%),
  radial-gradient(760px 700px at 0% 96%, rgba(34,211,238,.26), transparent 62%),
  radial-gradient(rgba(255,255,255,.08) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(180deg,#0B1030,#050818); }
.grad { background-image:linear-gradient(90deg,#67E8F9,#60A5FA); -webkit-background-clip:text; background-clip:text; color:transparent; }
.tag { background:rgba(103,232,249,.12); border:2px solid rgba(103,232,249,.55); color:#D6FAFF; }
.sub { color:#C4CEEA; } .sub b { color:#fff; }
.ym { width:100%; height:100%; background:#0C1126; color:#fff; }
.ym h4 { padding:22px 24px 0; font-size:24px; font-weight:700; }
.ym p { padding:2px 24px 0; font-size:14.5px; color:#8E9BC4; font-weight:600; }
.big { margin:16px 18px 0; background:linear-gradient(140deg,#17204A,#101737); border:1px solid rgba(255,255,255,.08); border-radius:24px; padding:18px 18px; display:flex; align-items:center; justify-content:space-between; }
.big .n { font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:64px; line-height:1; }
.big .n small { font-size:28px; color:#8E9BC4; }
.big span { display:block; font-size:14.5px; color:#8E9BC4; font-weight:600; margin-top:4px; }
.dots { margin:14px 18px 0; display:grid; grid-template-columns:repeat(13,1fr); gap:6px; }
.dots i { aspect-ratio:1; border-radius:5px; background:#22C55E; }
.dots i.y { background:#FACC15; } .dots i.r { background:#F43F5E; } .dots i.b { background:#60A5FA; }
.st3 { margin:14px 18px 0; display:grid; grid-template-columns:repeat(3,1fr); gap:10px; }
.st3 div { background:#131A3C; border:1px solid rgba(255,255,255,.08); border-radius:18px; padding:12px 12px; }
.st3 b { display:block; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:34px; line-height:1; }
.st3 span { font-size:12.5px; color:#8E9BC4; font-weight:700; }
.rw { margin:10px 18px 0; background:#131A3C; border-radius:16px; padding:11px 14px; display:flex; justify-content:space-between; align-items:center; font-size:14.5px; font-weight:600; }
.rw em { font-style:normal; font-family:"PlexMono"; color:#67E8F9; font-size:14px; }
.sc { position:absolute; background:#fff; color:#0B1030; border-radius:28px; padding:22px 26px; box-shadow:0 34px 70px rgba(0,4,30,.6); white-space:nowrap; }
.sc .k { font-size:19px; font-weight:700; letter-spacing:.1em; color:#51608F; }
.sc .v { font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:104px; line-height:.95; margin-top:6px; }
.sc .v small { font-size:46px; color:#8791B5; }
.sc .d { font-size:19px; font-weight:600; color:#51608F; margin-top:2px; }
.sc.c2 { background:linear-gradient(140deg,#67E8F9,#60A5FA); }
.sc.c2 .k, .sc.c2 .d { color:#0B2A5A; }
.chk { background:rgba(255,255,255,.09); border:2px solid rgba(255,255,255,.24); }
.cta { background:linear-gradient(95deg,#67E8F9,#60A5FA); color:#050818; box-shadow:0 20px 50px rgba(96,165,250,.3); } .cta .go { background:#050818; }
"""
    dots = "".join(f'<i class="{c}"></i>' for c in (["" ] * 36 + ["y"] * 3 + [""] * 10 + ["b"] + ["r"] * 2))
    ring = ('<svg viewBox="0 0 100 100" width="96" height="96"><circle cx="50" cy="50" r="40" fill="none" stroke="#232C5C" stroke-width="12"/>'
            '<circle cx="50" cy="50" r="40" fill="none" stroke="#67E8F9" stroke-width="12" stroke-linecap="round" stroke-dasharray="236 251" transform="rotate(-90 50 50)"/>'
            '<text x="50" y="57" text-anchor="middle" font-family="Brico" font-weight="800" font-size="24" fill="#fff">%94</text></svg>')
    scr = (f'<div class="ym"><div class="stb"><span>10:15</span><i></i></div><h4>İyi günler</h4><p>Demo Tekstil · 30 Kasım Pazartesi</p>'
           f'<div class="big"><div><div class="n">49<small> / 52</small></div><span>şu an içeride</span></div>{ring}</div>'
           f'<div class="dots">{dots}</div>'
           f'<div class="st3"><div><b style="color:#FACC15">3</b><span>GEÇ GELEN</span></div><div><b style="color:#60A5FA">1</b><span>İZİNLİ</span></div><div><b style="color:#F43F5E">2</b><span>GELMEYEN</span></div></div>'
           f'<div class="rw"><span>Dokuma</span><em>21 / 22</em></div><div class="rw"><span>Konfeksiyon</span><em>17 / 18</em></div><div class="rw"><span>Boyahane</span><em>11 / 12</em></div></div>')
    b = logo("white") + tag("YÖNETİCİ MOBİL", "#67E8F9")
    b += head("Kim geldi,", "kim gelmedi?")
    b += f'<div class="abs sub" style="left:64px;top:{TOP+366}px;width:900px;font-size:29px">Günün devam durumu <b>telefonunuzda</b>; fabrikada olmasanız da.</div>'
    b += f'<div class="abs" style="left:70px;top:690px">{phone(scr, zoom=0.96, rot=-5)}</div>'
    b += '<div class="sc c2" style="left:560px;top:740px;transform:rotate(4deg)"><div class="k">ŞU AN İÇERİDE</div><div class="v">49<small> / 52</small></div><div class="d">anlık devam durumu</div></div>'
    b += '<div class="sc" style="left:600px;top:1010px;transform:rotate(-3deg)"><div class="k">GEÇ GELEN</div><div class="v" style="color:#D97706">3</div><div class="d">bugün</div></div>'
    b += '<div class="sc" style="left:812px;top:1060px;transform:rotate(5deg)"><div class="k">İZİNLİ</div><div class="v" style="color:#2563EB">1</div><div class="d">bugün</div></div>'
    b += chips(["Anlık devam durumu", "Bölüm bölüm özet", "Yöneticiye özel"], 1376, "#67E8F9", right=30)
    b += cta("#67E8F9")
    return page(css, b)

# ============================================================== S5 — Dinamik QR Kod (bordo + altın)
def s5():
    css = """
.cv { color:#fff; background:
  radial-gradient(900px 700px at 50% 52%, rgba(255,205,120,.20), transparent 60%),
  radial-gradient(760px 640px at 100% 0%, rgba(255,120,120,.26), transparent 62%),
  radial-gradient(rgba(255,255,255,.08) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(165deg,#7C1730 0%,#5A0F22 50%,#3A0915 100%); }
.grad { background-image:linear-gradient(90deg,#FFE3A3,#F2B544); -webkit-background-clip:text; background-clip:text; color:transparent; }
.tag { background:rgba(255,220,150,.13); border:2px solid rgba(255,214,140,.6); color:#FFECC7; }
.sub { color:#F0D5D9; } .sub b { color:#fff; }
.tb { position:absolute; background:#0B0B0F; border-radius:40px; padding:18px; box-shadow:0 60px 110px rgba(20,0,6,.7), inset 0 0 0 2px rgba(255,255,255,.12); }
.tb-s { display:flex; width:100%; height:100%; border-radius:24px; overflow:hidden; }
.tb-q { flex:none; width:52%; background:#fff; color:#3A0915; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px; }
.tb-q .cap { font-size:19px; font-weight:700; letter-spacing:.14em; }
.tb-p { flex:1; background:linear-gradient(160deg,#7A1530,#4E0D1E); display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.tb-p .f { font-size:26px; font-weight:700; letter-spacing:.06em; }
.tb-p .l { font-size:17px; color:#EBC9CF; font-weight:600; margin-top:2px; }
.tb-p .c { font-family:"PlexMono"; font-size:58px; margin-top:18px; letter-spacing:.02em; }
.tb-p .r { margin-top:14px; }
.tb-p .n { margin-top:12px; font-size:16px; color:#EBC9CF; font-weight:600; }
.tb-p .who { margin-top:18px; display:inline-flex; align-items:center; gap:9px; background:rgba(255,255,255,.12); border-radius:999px; padding:9px 16px; font-size:17px; font-weight:700; }
.ringbg { position:absolute; border-radius:50%; border:3px dashed rgba(255,214,140,.38); }
.badge { position:absolute; width:210px; height:210px; border-radius:50%; background:linear-gradient(140deg,#FFE3A3,#F2B544); color:#3A0915; display:flex; flex-direction:column; align-items:center; justify-content:center; box-shadow:0 26px 50px rgba(20,0,6,.5); }
.badge b { font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:104px; line-height:.86; }
.badge span { font-size:22px; font-weight:700; letter-spacing:.08em; }
.chk { background:rgba(255,255,255,.10); border:2px solid rgba(255,255,255,.26); }
.cta { background:linear-gradient(95deg,#FFE3A3,#F2B544); color:#3A0915; box-shadow:0 20px 50px rgba(242,181,68,.3); } .cta .go { background:#3A0915; }
"""
    ring = ('<svg viewBox="0 0 100 100" width="118" height="118"><circle cx="50" cy="50" r="41" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="8"/>'
            '<circle cx="50" cy="50" r="41" fill="none" stroke="#FFD98A" stroke-width="8" stroke-linecap="round" stroke-dasharray="180 258" transform="rotate(-90 50 50)"/>'
            '<text x="50" y="62" text-anchor="middle" font-family="Brico" font-weight="800" font-size="38" fill="#fff">7</text></svg>')
    tb = (f'<div class="tb" style="left:66px;top:770px;width:948px;height:560px;transform:rotate(-2deg)"><div class="tb-s">'
          f'<div class="tb-q">{qr_svg(360, fg="#1A0A10")}<div class="cap">GİRİŞ – ÇIKIŞ İÇİN OKUTUN</div></div>'
          f'<div class="tb-p"><img src="file://{D}/logo_white.png" style="width:74px;margin-bottom:10px"><div class="f">DEMO TEKSTİL</div><div class="l">Ana Kapı</div>'
          f'<div class="c">08:02:41</div><div class="r">{ring}</div><div class="n">saniye sonra yeni kod</div>'
          f'<div class="who">{CHECK("#FFD98A", 20, 3.4)}Son okutan: Ayşe K.</div></div></div></div>')
    b = '<div class="ringbg" style="width:1180px;height:1180px;left:-50px;top:460px"></div>'
    b += logo("white") + tag("DİNAMİK QR KOD", "#FFD98A")
    b += head("Her 10 saniyede", "yeni bir QR kod.", size=124)
    b += f'<div class="abs sub" style="left:64px;top:{TOP+352}px;width:920px;font-size:29px">Kapıdaki ekranda kod sürekli yenilenir; <b>fotoğrafı çekilip paylaşılan eski kod işe yaramaz.</b></div>'
    b += tb
    b += '<div class="badge" style="left:826px;top:664px;transform:rotate(10deg)"><b>10</b><span>SANİYE</span></div>'
    b += chips(["Kod sürekli yenilenir", "Eski kod geçersiz", "Son okutan ekranda"], 1380, "#FFD98A", right=30)
    b += cta("#FFD98A")
    return page(css, b)

STORIES = {"s1": ("01_qr_giris_cikis", s1), "s2": ("02_saha_personeli_modu", s2), "s3": ("03_personel_mobil", s3),
           "s4": ("04_yonetici_mobil", s4), "s5": ("05_dinamik_qr", s5)}

if os.path.exists(os.path.join(D, "seri2.py")):
    spec = importlib.util.spec_from_file_location("seri2", os.path.join(D, "seri2.py"))
    m2 = importlib.util.module_from_spec(spec); m2.__dict__.update({k: v for k, v in globals().items() if not k.startswith("__")})
    spec.loader.exec_module(m2); STORIES.update(m2.STORIES2)

JS = """(()=>{const r=e=>{const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};
 const q=s=>[...document.querySelectorAll(s)].map(r);
 const all=q('.hd,.sub,.chk,.fc,.lb,.bl,.sc,.store,.tag,.st,.cl');
 return {hd:q('.hd'), sub:q('.sub'), chips:q('.chk'), cta:q('.cta'), minL:Math.min(...all.map(a=>a[0])), maxR:Math.max(...all.map(a=>a[2])), maxB:Math.max(...all.map(a=>a[3]))}})()"""
if __name__ == "__main__":
    only = sys.argv[1:] or list(STORIES)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(device_scale_factor=1)
        pg.set_viewport_size({"width": 1080, "height": 1920})
        for k in only:
            name, fn = STORIES[k]
            path = os.path.join(D, name + ".html"); open(path, "w", encoding="utf-8").write(fn())
            pg.goto("file://" + path); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            d = pg.evaluate(JS)
            print(k, "hd", d["hd"], "sub", d["sub"], "| chips", [c[1] for c in d["chips"]][:1], [c[3] for c in d["chips"]][-1:], "| minL", d["minL"], "maxR", d["maxR"], "maxB", d["maxB"])
            pg.screenshot(path=os.path.join(OUT, name + ".png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1920})
        br.close()
