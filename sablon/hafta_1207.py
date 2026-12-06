# -*- coding: utf-8 -*-
"""Hafta 07–11.12.2026 kartları (v3 kampanya tarzı), her biri ayrı renk dünyası ve yerleşim:
K1 Pzt 07.12  Ay sonu kapanışı   — petrol + mercan, sihirbaz penceresi + 6/6 halkası (adım akışı)
K2 Çar 09.12  Mobil QR + konum   — antrasit + neon yeşil, tek telefon kahraman + yüzen etiketler
K3 Cum 11.12  Yönetici Ekranı    — bordo + altın, 3B TV (gerçek ekran) + dev rakam
Yazılan özellikler yalnız doğrulanmış olanlar (README: reklam3 ay sonu 6 adımı, hikaye_seri QR/GPS/saat, seri2 Patron Ekranı).
Çalıştırma: python3 sablon/hafta_1207.py  → sablon/out/*.png
"""
import os, sys, io, base64
import qrcode
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)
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
.hd {{ font-family:"Brico"; font-weight:800; font-stretch:75%; letter-spacing:-0.01em; line-height:.9; white-space:nowrap; }}
.grad {{ -webkit-background-clip:text; background-clip:text; color:transparent; }}
.pill {{ display:inline-flex; align-items:center; gap:12px; border-radius:999px; font-weight:600; letter-spacing:.12em; white-space:nowrap; }}
.chk {{ display:inline-flex; align-items:center; gap:12px; border-radius:999px; font-weight:600; white-space:nowrap; }}
.chk svg {{ width:24px; height:24px; flex:none; }}
.mono {{ font-family:"PlexMono"; font-weight:600; }}
.kau {{ font-family:"Kaushan"; white-space:nowrap; }}
.cta {{ border-radius:34px; display:flex; align-items:center; justify-content:space-between; }}
.cta .t {{ font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:1; }}
.cta .s {{ font-weight:600; }}
.cta .go {{ border-radius:50%; display:grid; place-items:center; flex:none; }}
.tag {{ background:#fff; border-radius:18px; display:flex; align-items:center; gap:14px; font-weight:600; box-shadow:0 22px 44px rgba(0,0,0,.38); }}
.tag .ic {{ width:46px; height:46px; border-radius:14px; display:grid; place-items:center; flex:none; }}
.tag .ic svg {{ width:26px; height:26px; }}
.tag small {{ display:block; font-weight:500; opacity:.7; margin-top:2px; }}
"""

CHECK = lambda col: f'<svg viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ARROW = lambda col: f'<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="{col}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M12.5 5.5 19 12l-6.5 6.5"/></svg>'
SPARK = lambda col, s=22: f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" aria-hidden="true"><path d="M12 1.5c.6 5.3 3.2 7.9 8.5 8.5-5.3.6-7.9 3.2-8.5 8.5-.6-5.3-3.2-7.9-8.5-8.5 5.3-.6 7.9-3.2 8.5-8.5z" fill="{col}"/></svg>'
ICON = {
 "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="4.5" y="10.5" width="15" height="10" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></svg>',
 "send": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h12M12 6l6 6-6 6"/><path d="M20 5v14"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.2-7.5 9.5-4.3-1.3-7.5-4.9-7.5-9.5V6z"/><path d="M12 8.5v4M12 15.5v.01"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
 "qr": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="6" height="6" rx="1"/><rect x="14" y="4" width="6" height="6" rx="1"/><rect x="4" y="14" width="6" height="6" rx="1"/><path d="M14 14h2v2M20 14v6h-6M17 17v3"/></svg>',
 "trend": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l5-5 4 3 7-8"/><path d="M15 7h5v5"/></svg>',
 "tv": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="12" rx="2"/><path d="M9 21h6M12 17v4"/></svg>',
}
ic = lambda k, c: ICON[k].replace("{c}", c)

def html(css, body, h):
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body><div class="cv" style="height:{h}px">{body}</div></body></html>'

def underline(w, c1, c2, uid, sw=9):
    return (f'<svg viewBox="0 0 {w} 40" width="{w}" height="40" aria-hidden="true"><defs><linearGradient id="{uid}" x1="0" x2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<path d="M6,24 C{w*.25:.0f},12 {w*.6:.0f},8 {w-8},16" fill="none" stroke="url(#{uid})" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<path d="M{w*.12:.0f},33 C{w*.4:.0f},25 {w*.7:.0f},23 {w*.9:.0f},27" fill="none" stroke="url(#{uid})" stroke-width="{sw*.55:.1f}" stroke-linecap="round" opacity=".8"/></svg>')

def tag(x, y, icon, icbg, iccol, title, sub, fs=20, rot=0, extra=""):
    s = f'<small style="font-size:{fs-4}px">{sub}</small>' if sub else ""
    return (f'<div class="abs tag" style="left:{x}px;top:{y}px;padding:14px 22px 14px 14px;font-size:{fs}px;color:#14161A;transform:rotate({rot}deg);{extra}">'
            f'<span class="ic" style="background:{icbg}">{ic(icon, iccol)}</span><div>{title}{s}</div></div>')

def cta(css_bg, txt, gobg, gocol, x, y, w, h, big=True):
    ts, ss, gs = (54, 21, 74) if big else (48, 19, 66)
    return (f'<div class="abs cta" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:0 18px 0 36px;background:{css_bg};color:{txt}">'
            f'<div><div class="t" style="font-size:{ts}px">Ücretsiz demo</div><div class="s" style="font-size:{ss}px;margin-top:5px">Kendi verinizle canlı gösterim · 0 541 796 58 10</div></div>'
            f'<div class="go" style="width:{gs}px;height:{gs}px;background:{gobg}">{ARROW(gocol)}</div></div>')

def logo(kind, top, w=140):
    return f'<div class="abs" style="right:64px;top:{top-6}px"><img src="file://{D}/logo_{kind}.png" style="width:{w}px"></div>'

def chips(items, x0, y, cls, col, fs, gap=14, maxw=960, rowh=72):
    """items: [(text, width)] — alt satıra kendisi geçer."""
    out, x = "", x0
    for t, w in items:
        if x + w > x0 + maxw:
            x = x0; y += rowh
        out += f'<div class="abs chk {cls}" style="left:{x}px;top:{y}px;padding:12px 22px;font-size:{fs}px">{CHECK(col)}{t}</div>'
        x += w + gap
    return out

# =====================================================================
# K1 — AY SONU KAPANIŞI · petrol + mercan
# =====================================================================
C1 = """
.pt { background:
  radial-gradient(760px 560px at 95% 30%, rgba(255,122,102,.26), transparent 62%),
  radial-gradient(640px 640px at 0% 100%, rgba(94,234,212,.16), transparent 60%),
  radial-gradient(rgba(255,255,255,.09) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(160deg,#105A63 0%,#0B3F48 48%,#072A31 100%); color:#fff; }
.g1 { background-image:linear-gradient(90deg,#FF7A66 0%,#FFA98F 50%,#FFE0B8 100%); }
.wz { background:#fff; color:#0E2A30; border-radius:24px; overflow:hidden; box-shadow:0 50px 90px rgba(0,0,0,.5), 0 0 0 1px rgba(255,255,255,.2), 0 0 120px rgba(255,122,102,.18); }
.wz .bar { display:flex; justify-content:space-between; align-items:center; padding:18px 24px; border-bottom:1px solid #E2EAEA; }
.wz .bar b { font-size:21px; } .wz .bar span { font-size:16px; color:#5F7479; font-weight:600; }
.wz .pg { height:10px; background:#E4EEEE; margin:0 24px; border-radius:6px; overflow:hidden; margin-top:14px; }
.wz .pg i { display:block; height:100%; width:100%; background:linear-gradient(90deg,#2BB59A,#5EEAD4); }
.st { display:flex; align-items:center; gap:16px; padding:0 24px; border-bottom:1px solid #EEF3F3; }
.st .n { flex:none; width:38px; height:38px; border-radius:50%; background:#E5F7F1; display:grid; place-items:center; }
.st .n svg { width:22px; height:22px; }
.st b { font-weight:600; } .st em { margin-left:auto; font-style:normal; font-family:"PlexMono"; color:#3F6E6A; white-space:nowrap; }
.st.lk .n { background:#FFE9E4; }
.done { display:flex; align-items:center; gap:12px; background:#E7F8F1; color:#13805F; font-weight:700; padding:0 24px; }
.done svg { width:26px; height:26px; }
.ring { position:relative; border-radius:50%; display:grid; place-items:center; text-align:center;
  background: radial-gradient(circle, #0B3F48 58%, transparent 59%), conic-gradient(#FF7A66 0deg, #FFE0B8 360deg);
  box-shadow:0 30px 60px rgba(0,0,0,.4), 0 0 0 10px rgba(255,255,255,.06); }
.ring .v { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:.9; color:#fff; }
.ring .l { font-weight:600; letter-spacing:.14em; color:#FFC9B5; }
.chk1 { background:rgba(255,255,255,.08); border:2px solid rgba(255,169,143,.5); color:#fff; }
"""

def wizard(w, sc=1.0):
    rows = [("Eksik hareketler", "0 eksik", False), ("Vardiya kontrolü", "tamam", False), ("Hesaplanmamış günler", "0 gün", False),
            ("Kontrol raporu", "hazır", False), ("Dönemi kilitle", "kilitli", True), ("Bordroya aktar", "aktarıldı", False)]
    rh = int(62 * sc)
    r = "".join(f'<div class="st{" lk" if lk else ""}" style="height:{rh}px;font-size:{int(19*sc)}px"><span class="n">'
                f'{ic("lock", "#E2553F") if lk else CHECK("#13805F")}</span><b>{i+1}. {t}</b><em style="font-size:{int(16*sc)}px">{d}</em></div>'
                for i, (t, d, lk) in enumerate(rows))
    return (f'<div class="wz" style="width:{w}px"><div class="bar"><div><b>Ay sonu kapanışı</b></div><span>Kasım 2026 · 6/6</span></div>'
            f'<div class="pg"><i></i></div><div style="height:10px"></div>{r}'
            f'<div class="done" style="height:{int(64*sc)}px;font-size:{int(20*sc)}px">{CHECK("#13805F")}Kasım 2026 kapandı · bordroya gönderildi</div></div>')

def ring(d, vs, ls):
    return (f'<div class="ring" style="width:{d}px;height:{d}px"><div><div class="v" style="font-size:{vs}px">6/6</div>'
            f'<div class="l" style="font-size:{ls}px;margin-top:6px">ADIM</div></div></div>')

def card1(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("white", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(255,122,102,.16);border:2px solid rgba(255,169,143,.55);color:#FFD9CC;font-size:{20 if story else 18}px">{SPARK("#FFE0B8")}AY SONU KAPANIŞ SİHİRBAZI</div>'
    hs = 132 if story else 116
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Kasım puantajı</div><div class="g1 grad" style="padding-bottom:.06em">6 adımda kapandı.</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(600 if story else 540, "#FF7A66", "#FFE0B8", "u1")}</div>'
    if not story:
        b += f'<div class="abs" style="left:372px;top:420px;transform:perspective(1700px) rotateY(-12deg) rotateX(4deg);transform-origin:right center">{wizard(640)}</div>'
        b += f'<div class="abs" style="left:58px;top:440px">{ring(270, 104, 20)}</div>'
        b += '<div class="abs kau" style="left:70px;top:740px;font-size:50px;color:#FFE0B8;transform:rotate(-7deg)">bu ay tamam!</div>'
        b += tag(48, 850, "lock", "#FFE9E4", "#E2553F", "Kilitlenen ay", "sonradan değiştirilemez", 20, -2)
        b += tag(64, 980, "send", "#E5F7F1", "#13805F", "Tüm bordro programlarına", "puantaj aktarımı", 20, 1.5)
        b += chips([("Eksik hareket kontrolü", 316), ("Kontrol raporu", 230), ("Dönem kilidi", 196)], 64, 1132, "chk1", "#FFA98F", 21)
        b += cta("linear-gradient(95deg,#FF7A66 0%,#FFA98F 55%,#FFE0B8 100%)", "#2A0F0A", "#0B3F48", "#FFA98F", 56, 1220, 968, 100, False)
    else:
        b += '<div class="abs kau" style="left:700px;top:592px;font-size:56px;color:#FFE0B8;transform:rotate(-6deg)">bu ay tamam!</div>'
        b += f'<div class="abs" style="left:150px;top:680px;transform:perspective(1700px) rotateY(-10deg) rotateX(4deg);transform-origin:right center">{wizard(870, 1.05)}</div>'
        b += f'<div class="abs" style="left:820px;top:1262px">{ring(190, 74, 15)}</div>'
        b += tag(56, 1266, "lock", "#FFE9E4", "#E2553F", "Kilitlenen ay", "sonradan değiştirilemez", 22, -2)
        b += tag(56, 1376, "send", "#E5F7F1", "#13805F", "Tüm bordro programlarına puantaj aktarımı", "", 22, 1)
        b += chips([("Eksik hareket kontrolü", 340), ("Kontrol raporu", 246)], 64, 1456, "chk1", "#FFA98F", 23)
        b += cta("linear-gradient(95deg,#FF7A66 0%,#FFA98F 55%,#FFE0B8 100%)", "#2A0F0A", "#0B3F48", "#FFA98F", 56, 1522, 968, 110)
    return html(C1, f'<div class="pt" style="position:absolute;inset:0">{b}</div>', H)

# =====================================================================
# K2 — MOBİL QR + KONUM · antrasit + neon yeşil
# =====================================================================
C2 = """
.an { background:
  radial-gradient(620px 620px at 78% 48%, rgba(198,255,61,.20), transparent 62%),
  radial-gradient(560px 460px at 0% 0%, rgba(61,245,224,.12), transparent 60%),
  radial-gradient(rgba(255,255,255,.08) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(170deg,#24272C 0%,#17191D 50%,#0D0E10 100%); color:#fff; }
.g2 { background-image:linear-gradient(90deg,#C6FF3D 0%,#7DFFA0 50%,#3DF5E0 100%); }
.phone { border-radius:58px; background:#050607; padding:14px; box-shadow:0 60px 100px rgba(0,0,0,.6), 0 0 0 2px rgba(255,255,255,.16) inset, 0 0 140px rgba(198,255,61,.18); }
.scr { border-radius:46px; overflow:hidden; height:100%; position:relative; background:#101214; }
.notch { position:absolute; top:14px; left:50%; transform:translateX(-50%); width:120px; height:32px; border-radius:18px; background:#050607; z-index:3; }
.cam { position:absolute; inset:0; background:
  radial-gradient(400px 300px at 50% 35%, rgba(255,255,255,.10), transparent 70%),
  linear-gradient(180deg,#3A3F45 0%,#2A2E33 55%,#1A1C1F 100%); }
.qrbox { position:absolute; left:50%; transform:translateX(-50%); background:#fff; border-radius:18px; padding:16px; }
.qrbox img { display:block; width:100%; image-rendering:pixelated; }
.br { position:absolute; width:56px; height:56px; border-color:#C6FF3D; border-style:solid; }
.scan { position:absolute; left:14%; right:14%; height:4px; background:#C6FF3D; box-shadow:0 0 24px 6px rgba(198,255,61,.6); border-radius:4px; }
.sheet { position:absolute; left:0; right:0; bottom:0; background:#fff; color:#14161A; border-radius:28px 28px 0 0; padding:24px 26px 30px; }
.sheet .ok { display:flex; align-items:center; gap:14px; }
.sheet .ok i { flex:none; width:52px; height:52px; border-radius:50%; background:#C6FF3D; display:grid; place-items:center; }
.sheet .ok i svg { width:30px; height:30px; }
.sheet b { font-family:"Brico"; font-weight:800; font-stretch:85%; }
.sheet .row { display:flex; justify-content:space-between; border-top:1px solid #ECEEF0; padding-top:12px; margin-top:12px; color:#4C525B; }
.sheet .row span:last-child { font-family:"PlexMono"; color:#14161A; }
.top { position:absolute; top:62px; left:0; right:0; text-align:center; color:#fff; font-weight:600; letter-spacing:.08em; z-index:2; }
.chk2 { background:rgba(198,255,61,.08); border:2px solid rgba(198,255,61,.45); color:#fff; }
"""

def qr_data_uri():
    q = qrcode.QRCode(border=0, box_size=10)
    q.add_data("nilSOFT PDKS · ornek QR · Merkez Fabrika"); q.make(fit=True)
    im = q.make_image(fill_color="#0D0E10", back_color="white")
    bio = io.BytesIO(); im.save(bio, format="PNG")
    return "data:image/png;base64," + base64.b64encode(bio.getvalue()).decode()

QR = qr_data_uri()

def phone(w, h, sc=1.0):
    q = int(250 * sc); qt = int(170 * sc)
    bw = q + int(80 * sc); bl = (w - 28 - bw) // 2
    brs = (f'<div class="br" style="left:{bl}px;top:{qt-26}px;border-width:6px 0 0 6px;border-radius:14px 0 0 0"></div>'
           f'<div class="br" style="right:{bl}px;top:{qt-26}px;border-width:6px 6px 0 0;border-radius:0 14px 0 0"></div>'
           f'<div class="br" style="left:{bl}px;top:{qt+q+6}px;border-width:0 0 6px 6px;border-radius:0 0 0 14px"></div>'
           f'<div class="br" style="right:{bl}px;top:{qt+q+6}px;border-width:0 6px 6px 0;border-radius:0 0 14px 0"></div>')
    fs = int(18 * sc)
    sheet = (f'<div class="sheet" style="font-size:{fs}px"><div class="ok"><i>{CHECK("#14161A")}</i><div>'
             f'<b style="font-size:{int(30*sc)}px">Giriş kaydedildi</b><div style="color:#4C525B;font-size:{fs}px">Merkez Fabrika · Dokuma</div></div></div>'
             f'<div class="row"><span>Saat</span><span>08:02:41</span></div>'
             f'<div class="row"><span>Konum</span><span style="color:#2E8B2E">✓ doğrulandı</span></div></div>')
    return (f'<div class="phone" style="width:{w}px;height:{h}px"><div class="scr"><div class="notch"></div><div class="cam"></div>'
            f'<div class="top" style="font-size:{int(17*sc)}px">KAPIDAKİ QR KODU OKUTUN</div>'
            f'<div class="qrbox" style="top:{qt}px;width:{q}px">{"<img src=" + chr(34) + QR + chr(34) + ">"}</div>{brs}'
            f'<div class="scan" style="top:{qt + int(q*0.55)}px"></div>{sheet}</div></div>')

def card2(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("white", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(198,255,61,.12);border:2px solid rgba(198,255,61,.5);color:#E4FFA8;font-size:{20 if story else 18}px">{SPARK("#C6FF3D")}PERSONEL MOBİL · QR + KONUM</div>'
    hs = 132 if story else 120
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Giriş-çıkış</div><div class="g2 grad" style="padding-bottom:.06em">artık cepte.</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(520 if story else 470, "#C6FF3D", "#3DF5E0", "u2")}</div>'
    if not story:
        b += f'<div class="abs" style="left:610px;top:300px;transform:rotate(7deg)">{phone(400, 820, 1.0)}</div>'
        b += tag(56, 452, "shield", "#F1FFD6", "#4D7A00", "Sahte GPS tespiti", "şüpheli kayıt işaretlenir", 21, -2)
        b += tag(80, 590, "clock", "#E3FFFA", "#0D8C7C", "Saat sunucudan alınır", "telefon saati değiştirilse de", 21, 1.5)
        b += tag(56, 728, "qr", "#F1FFD6", "#4D7A00", "Dinamik QR", "kod 10 saniyede bir yenilenir", 21, -1.5)
        b += '<div class="abs kau" style="left:96px;top:880px;font-size:52px;color:#C6FF3D;transform:rotate(-6deg)">kart sırası yok!</div>'
        b += chips([("Android", 160), ("iOS", 112)], 64, 1020, "chk2", "#C6FF3D", 21, maxw=520)
        b += chips([("Konum kontrolü", 236)], 64, 1092, "chk2", "#C6FF3D", 21, maxw=520)
        b += cta("linear-gradient(95deg,#C6FF3D 0%,#7DFFA0 55%,#3DF5E0 100%)", "#0D0E10", "#0D0E10", "#C6FF3D", 56, 1220, 968, 100, False)
    else:
        b += f'<div class="abs" style="left:540px;top:560px;transform:rotate(6deg)">{phone(440, 900, 1.08)}</div>'
        b += tag(56, 640, "shield", "#F1FFD6", "#4D7A00", "Sahte GPS tespiti", "şüpheli kayıt işaretlenir", 23, -2)
        b += tag(76, 800, "clock", "#E3FFFA", "#0D8C7C", "Saat sunucudan alınır", "telefon saati değiştirilse de", 23, 1.5)
        b += tag(56, 960, "qr", "#F1FFD6", "#4D7A00", "Dinamik QR", "10 saniyede bir yenilenir", 23, -1.5)
        b += '<div class="abs kau" style="left:80px;top:1150px;font-size:60px;color:#C6FF3D;transform:rotate(-6deg)">kart sırası yok!</div>'
        b += chips([("Android", 170), ("iOS", 118)], 64, 1300, "chk2", "#C6FF3D", 23, maxw=440)
        b += chips([("Konum kontrolü", 250)], 64, 1380, "chk2", "#C6FF3D", 23, maxw=440)
        b += cta("linear-gradient(95deg,#C6FF3D 0%,#7DFFA0 55%,#3DF5E0 100%)", "#0D0E10", "#0D0E10", "#C6FF3D", 56, 1522, 968, 110)
    return html(C2, f'<div class="an" style="position:absolute;inset:0">{b}</div>', H)

# =====================================================================
# K3 — YÖNETİCİ EKRANI · bordo + altın (gerçek ekran görüntüsü)
# =====================================================================
C3 = """
.bd { background:
  radial-gradient(800px 520px at 60% 42%, rgba(233,180,76,.22), transparent 62%),
  radial-gradient(600px 600px at 0% 100%, rgba(255,120,120,.12), transparent 60%),
  radial-gradient(rgba(255,230,180,.10) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(165deg,#5A1226 0%,#3E0B1A 50%,#250610 100%); color:#fff; }
.g3 { background-image:linear-gradient(90deg,#FFE7A8 0%,#F2C25A 50%,#E39A3B 100%); }
.tv { background:#0A0A0C; border-radius:18px; padding:14px; box-shadow:0 60px 110px rgba(0,0,0,.6), 0 0 0 2px #2A2A30 inset, 0 0 160px rgba(242,194,90,.22); position:relative; }
.tv img { display:block; width:100%; border-radius:6px; }
.tv .led { position:absolute; bottom:4px; left:50%; width:8px; height:4px; margin-left:-4px; border-radius:2px; background:#3BE07A; }
.stand { position:absolute; left:50%; transform:translateX(-50%); width:200px; height:14px; border-radius:7px; background:linear-gradient(#3A3A40,#1A1A1E); }
.neck { position:absolute; left:50%; transform:translateX(-50%); width:44px; background:linear-gradient(90deg,#26262B,#3A3A40,#26262B); }
.big { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:.8; letter-spacing:-0.02em; }
.live { display:inline-flex; align-items:center; gap:10px; font-weight:700; letter-spacing:.14em; color:#FFE7A8; }
.live i { width:14px; height:14px; border-radius:50%; background:#3BE07A; box-shadow:0 0 0 6px rgba(59,224,122,.22); }
.chk3 { background:rgba(255,231,168,.08); border:2px solid rgba(242,194,90,.5); color:#fff; }
"""

def tv(w):
    return (f'<div class="tv" style="width:{w}px"><img src="file://{ROOT}/ekran/patron_ekrani.png"><span class="led"></span></div>')

def card3(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("white", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(242,194,90,.14);border:2px solid rgba(242,194,90,.55);color:#FFE7A8;font-size:{20 if story else 18}px">{SPARK("#F2C25A")}YÖNETİCİ EKRANI · TV PANOSU</div>'
    hs = 132 if story else 118
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Fabrikanın nabzı</div><div class="g3 grad" style="padding-bottom:.06em">duvarda.</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(400 if story else 360, "#FFE7A8", "#E39A3B", "u3")}</div>'
    if not story:
        tw = 860; tx = 150; tyy = 420
        b += f'<div class="abs kau" style="left:520px;top:300px;font-size:50px;color:#FFE7A8;transform:rotate(-6deg)">tek bakışta!</div>'
        b += f'<div class="abs" style="left:{tx}px;top:{tyy}px;transform:perspective(1800px) rotateY(-13deg) rotateX(3deg);transform-origin:left center">{tv(tw)}</div>'
        b += tag(40, 470, "trend", "#FFF3D6", "#B5761A", "Düne göre ▲▼", "değişim okları", 20, -3)
        b += tag(720, 860, "tv", "#FFF3D6", "#B5761A", "Ana menü açılmadan", "doğrudan TV'de", 20, 2)
        b += '<div class="abs big g3 grad" style="left:56px;top:950px;font-size:220px;padding-bottom:10px">%97</div>'
        b += '<div class="abs" style="left:420px;top:968px"><div class="live" style="font-size:18px"><i></i>CANLI</div><div style="font-size:26px;font-weight:600;margin-top:8px;line-height:1.25">bugünkü katılım,<br>bölüm bölüm</div></div>'
        b += chips([("Şu an içeride", 214), ("Geç gelen", 172), ("İzinli", 128)], 420, 1100, "chk3", "#F2C25A", 20, gap=12, maxw=620)
        b += cta("linear-gradient(95deg,#FFE7A8 0%,#F2C25A 55%,#E39A3B 100%)", "#2A0712", "#3E0B1A", "#F2C25A", 56, 1220, 968, 100, False)
    else:
        b += f'<div class="abs kau" style="left:560px;top:520px;font-size:58px;color:#FFE7A8;transform:rotate(-6deg)">tek bakışta!</div>'
        b += f'<div class="abs" style="left:96px;top:660px;transform:perspective(1800px) rotateY(-12deg) rotateX(3deg);transform-origin:left center">{tv(850)}</div>'
        b += tag(40, 700, "trend", "#FFF3D6", "#B5761A", "Düne göre ▲▼", "değişim okları", 22, -3)
        b += tag(640, 1120, "tv", "#FFF3D6", "#B5761A", "Ana menü açılmadan", "doğrudan TV'de", 22, 2)
        b += '<div class="abs big g3 grad" style="left:56px;top:1196px;font-size:240px;padding-bottom:10px">%97</div>'
        b += '<div class="abs" style="left:460px;top:1222px"><div class="live" style="font-size:20px"><i></i>CANLI</div><div style="font-size:30px;font-weight:600;margin-top:8px;line-height:1.25">bugünkü katılım,<br>bölüm bölüm</div></div>'
        b += chips([("Şu an içeride", 230), ("Geç gelen", 184), ("İzinli", 136), ("Bölüm doluluğu", 256)], 64, 1426, "chk3", "#F2C25A", 22, gap=14)
        b += cta("linear-gradient(95deg,#FFE7A8 0%,#F2C25A 55%,#E39A3B 100%)", "#2A0712", "#3E0B1A", "#F2C25A", 56, 1522, 968, 110)
    return html(C3, f'<div class="bd" style="position:absolute;inset:0">{b}</div>', H)

JOBS = [("2026-12-07_ay_sonu_kapanis", card1(False), 1350), ("2026-12-07_ay_sonu_kapanis_story", card1(True), 1920),
        ("2026-12-09_mobil_qr", card2(False), 1350), ("2026-12-09_mobil_qr_story", card2(True), 1920),
        ("2026-12-11_yonetici_ekrani", card3(False), 1350), ("2026-12-11_yonetici_ekrani_story", card3(True), 1920)]

if __name__ == "__main__":
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(device_scale_factor=1)
        for name, h, H in JOBS:
            if only and not any(o in name for o in only): continue
            path = os.path.join(OUT, name + ".html"); open(path, "w", encoding="utf-8").write(h)
            pg.set_viewport_size({"width": 1080, "height": H}); pg.goto("file://" + path)
            pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            fams = pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family)")
            pg.screenshot(path=os.path.join(OUT, name + ".png"), clip={"x": 0, "y": 0, "width": 1080, "height": H})
            print(name, sorted(set(fams)))
        br.close()
