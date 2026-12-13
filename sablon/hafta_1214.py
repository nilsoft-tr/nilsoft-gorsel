# -*- coding: utf-8 -*-
"""Hafta 14–18.12.2026 kartları (v3 kampanya tarzı), her biri ayrı renk dünyası ve yerleşim:
K1 Pzt 14.12  Görevli mesai / yol yardımı — kobalt + limon sarısı, "önce → sonra" akışı (görev kaydı → 4 ayrı kalem)
K2 Çar 16.12  İK ipucu: yıllık izin kaç gün? — açık kum + petrol yeşili/mercan, dev rakam merdiveni (14/20/26)
K3 Cum 18.12  Cihaz + çoklu lokasyon       — gece moru + magenta→turuncu, merkez şeması (3 adres → tek ekran)
Yazılan özellikler yalnız bellekte doğrulanmış olanlar (görevli 4 kalem, yıllık izin yaş/kıdem hesabı + bakiye + önceki
çalışma dönemleri, ZKTeco uyumu, çoklu lokasyon her pakette / ek işyeri ücreti yok, Transfer otomatik okuma).
Çalıştırma: python3 sablon/hafta_1214.py  → sablon/out/*.png   (yardımcılar hafta_1207.py'den)
"""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hafta_1207 import BASE, CHECK, ARROW, SPARK, ICON, ic, html, underline, tag, cta, logo, chips, D, ROOT, OUT

ICON.update({
 "brief": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="7.5" width="17" height="12" rx="2"/><path d="M9 7.5V5.5h6v2M3.5 12.5h17"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5.5" width="16" height="15" rx="2"/><path d="M8 3.5v4M16 3.5v4M4 10.5h16"/></svg>',
 "plug": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3v5M15 3v5M6.5 8h11v3a5.5 5.5 0 0 1-11 0z"/><path d="M12 16.5V21"/></svg>',
 "sync": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 11a8 8 0 0 0-14.5-4.5M4 13a8 8 0 0 0 14.5 4.5"/><path d="M5 3v4h4M19 21v-4h-4"/></svg>',
 "hist": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.5-5.8"/><path d="M4 4v4h4M12 8v4l3 2"/></svg>',
})

# =====================================================================
# K1 — GÖREVLİ MESAİ / YOL YARDIMI · kobalt + limon
# =====================================================================
C1 = """
.kb { background:
  radial-gradient(700px 520px at 92% 62%, rgba(255,228,77,.24), transparent 62%),
  radial-gradient(620px 620px at 0% 0%, rgba(120,170,255,.22), transparent 60%),
  radial-gradient(rgba(255,255,255,.10) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(160deg,#2547E0 0%,#1733B0 48%,#0C1D6E 100%); color:#fff; }
.g1 { background-image:linear-gradient(90deg,#FFE44D 0%,#F6FF7A 55%,#FFFFFF 100%); }
.paper { background:#fff; color:#15204A; border-radius:22px; box-shadow:0 40px 80px rgba(0,0,0,.45); overflow:hidden; }
.paper .h { display:flex; align-items:center; gap:12px; padding:18px 22px; background:#FFF7C2; font-weight:700; }
.paper .h i { width:40px; height:40px; border-radius:12px; background:#FFE44D; display:grid; place-items:center; }
.paper .h i svg { width:24px; height:24px; }
.paper .r { display:flex; justify-content:space-between; gap:14px; padding:0 22px; border-top:1px solid #EEF0F6; align-items:center; }
.paper .r span:first-child { color:#5B6585; }
.paper .r span:last-child { font-weight:600; white-space:nowrap; }
.paper .r .m { font-family:"PlexMono"; }
.tile { border-radius:24px; overflow:hidden; }
.tile.a { background:#FFE44D; color:#14205A; }
.tile.b { background:#fff; color:#14205A; }
.tile.c { background:rgba(255,255,255,.12); border:2px solid rgba(255,255,255,.35); color:#fff; }
.tile .k { font-weight:700; letter-spacing:.1em; opacity:.75; }
.tile .v { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:.9; }
.tile .n { font-weight:600; line-height:1.15; }
.chk1 { background:rgba(255,255,255,.10); border:2px solid rgba(255,228,77,.6); color:#fff; }
"""

def gorev_paper(w, sc=1.0):
    rh = int(58 * sc); fs = int(19 * sc)
    rows = [("Personel", "Ahmet Y.", ""), ("Görev", "İzmir · müşteri kurulumu", ""), ("Çıkış", "07:30", "m"),
            ("Dönüş", "21:15", "m"), ("Tür", "Yol / dış görev", "")]
    r = "".join(f'<div class="r" style="height:{rh}px;font-size:{fs}px"><span>{a}</span><span class="{m}">{b}</span></div>' for a, b, m in rows)
    return (f'<div class="paper" style="width:{w}px"><div class="h" style="font-size:{int(21*sc)}px"><i>{ic("brief", "#14205A")}</i>Görev kaydı</div>{r}</div>')

def tiles(x, y, w, h, gap, sc=1.0):
    data = [("a", "NORMAL", "46:30", "Görevli normal<br>çalışma"), ("b", "FAZLA MESAİ", "12:00", "Görevli fazla<br>mesai"),
            ("b", "HAFTA TATİLİ", "9:00", "Görevli hafta<br>tatili"), ("c", "GENEL TATİL", "4:30", "Görevli genel<br>tatil")]
    out = ""
    for i, (cls, k, v, n) in enumerate(data):
        tx = x + (i % 2) * (w + gap); ty = y + (i // 2) * (h + gap)
        out += (f'<div class="abs tile {cls}" style="left:{tx}px;top:{ty}px;width:{w}px;height:{h}px;padding:{int(20*sc)}px {int(22*sc)}px">'
                f'<div class="k" style="font-size:{int(14*sc)}px">{i+1} · {k}</div>'
                f'<div class="v" style="font-size:{int(76*sc)}px;margin-top:{int(10*sc)}px">{v}</div>'
                f'<div class="n" style="font-size:{int(18*sc)}px;margin-top:{int(8*sc)}px">{n}</div></div>')
    return out

def dash_arrow(x, y, w, h, col, down=False):
    if down:
        d = f"M{w/2},4 C{w*0.1},{h*0.4} {w*0.9},{h*0.6} {w/2},{h-14}"
        head = f"M{w/2-12},{h-26} L{w/2},{h-10} L{w/2+12},{h-26}"
    else:
        d = f"M4,{h*0.7} C{w*0.35},{h*0.05} {w*0.65},{h*0.05} {w-16},{h*0.55}"
        head = f"M{w-34},{h*0.5} L{w-12},{h*0.58} L{w-28},{h*0.76}"
    return (f'<svg class="abs" style="left:{x}px;top:{y}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="5" stroke-dasharray="12 10" stroke-linecap="round"/>'
            f'<path d="{head}" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def card1(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("white", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(255,228,77,.14);border:2px solid rgba(255,228,77,.6);color:#FFF4A8;font-size:{20 if story else 18}px">{SPARK("#FFE44D")}GÖREVLİ MESAİ · YOL YARDIMI</div>'
    hs = 132 if story else 116
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Yoldaki mesai de</div><div class="g1 grad" style="padding-bottom:.06em">puantajda.</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(470 if story else 420, "#FFE44D", "#FFFFFF", "u1")}</div>'
    if not story:
        b += f'<div class="abs" style="left:52px;top:440px;transform:rotate(-3deg)">{gorev_paper(400)}</div>'
        b += dash_arrow(462, 470, 120, 110, "#FFE44D")
        b += '<div class="abs kau" style="left:500px;top:392px;font-size:46px;color:#FFE44D;transform:rotate(-8deg)">ayrı ayrı!</div>'
        b += tiles(560, 580, 224, 196, 16, 0.92)
        b += tag(52, 860, "brief", "#FFF7C2", "#14205A", "Beyaz yaka dış görev", "eğitim, SGK, toplantı", 20, 2)
        b += tag(64, 990, "cal", "#E6ECFF", "#1733B0", "Günlük ve aylık puantajda", "4 ayrı kalem", 20, -1.5)
        b += chips([("Saha ve teknik ekipler", 298), ("Sevkiyat", 166), ("Yol yardımı", 190)], 64, 1132, "chk1", "#FFE44D", 21)
        b += cta("linear-gradient(95deg,#FFE44D 0%,#F6FF7A 60%,#FFFFFF 100%)", "#0C1D6E", "#1733B0", "#FFE44D", 56, 1220, 968, 100, False)
    else:
        b += f'<div class="abs" style="left:60px;top:610px;transform:rotate(-2.5deg)">{gorev_paper(560, 1.1)}</div>'
        b += '<div class="abs kau" style="left:690px;top:690px;font-size:60px;color:#FFE44D;transform:rotate(-8deg)">ayrı ayrı!</div>'
        b += dash_arrow(700, 790, 200, 190, "#FFE44D", down=True)
        b += tiles(64, 1010, 466, 196, 20, 1.08)
        b += tag(560, 560, "brief", "#FFF7C2", "#14205A", "Beyaz yaka dış görev", "eğitim, SGK, toplantı", 22, 3)
        b += chips([("Günlük ve aylık puantajda", 380), ("Yol yardımı", 210)], 64, 1440, "chk1", "#FFE44D", 23)
        b += cta("linear-gradient(95deg,#FFE44D 0%,#F6FF7A 60%,#FFFFFF 100%)", "#0C1D6E", "#1733B0", "#FFE44D", 56, 1522, 968, 110)
    return html(C1, f'<div class="kb" style="position:absolute;inset:0">{b}</div>', H)

# =====================================================================
# K2 — İK İPUCU: YILLIK İZİN KAÇ GÜN? · açık kum + petrol yeşili + mercan
# =====================================================================
C2 = """
.km { background:
  radial-gradient(700px 520px at 100% 0%, rgba(24,179,160,.20), transparent 62%),
  radial-gradient(640px 560px at 0% 100%, rgba(240,128,80,.18), transparent 60%),
  radial-gradient(rgba(16,48,47,.10) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(170deg,#FCF5E8 0%,#F6EAD3 60%,#F0DFC2 100%); color:#10302F; }
.g2 { background-image:linear-gradient(90deg,#0B6E66 0%,#14A08F 55%,#2CC3A6 100%); }
.step { position:absolute; border-radius:28px 28px 10px 10px; color:#fff; overflow:hidden; box-shadow:0 30px 60px rgba(16,48,47,.25); }
.step .v { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:.82; letter-spacing:-0.02em; }
.step .u { font-weight:700; letter-spacing:.14em; }
.step .d { font-weight:600; line-height:1.2; }
.s1 { background:linear-gradient(180deg,#2CC3A6,#14A08F); }
.s2 { background:linear-gradient(180deg,#14A08F,#0B6E66); }
.s3 { background:linear-gradient(180deg,#0B6E66,#073F3B); }
.note { display:flex; align-items:center; gap:14px; background:#fff; border-radius:18px; color:#10302F; font-weight:600; box-shadow:0 16px 32px rgba(16,48,47,.14); }
.note b { background:#F08050; color:#fff; border-radius:12px; padding:4px 12px; font-family:"PlexMono"; white-space:nowrap; }
.bal { background:#10302F; color:#fff; border-radius:26px; display:flex; align-items:center; justify-content:space-between; box-shadow:0 30px 60px rgba(16,48,47,.3); }
.bal .t { font-weight:600; line-height:1.25; }
.bal .t em { font-style:normal; color:#7FE6D2; }
.bal .n { text-align:center; }
.bal .n div:first-child { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:.9; }
.bal .n div:last-child { font-weight:600; letter-spacing:.1em; opacity:.7; }
.chk2 { background:rgba(255,255,255,.75); border:2px solid rgba(11,110,102,.35); color:#10302F; }
"""

def stairs(x0, base, w, gap, hs, vsz, sc=1.0):
    data = [("s1", "14", "1–5 yıl", "(5 yıl dahil)"), ("s2", "20", "5–15 yıl", "arası"), ("s3", "26", "15 yıl", "ve üstü")]
    out = ""
    for i, (cls, v, d1, d2) in enumerate(data):
        h = hs[i]; x = x0 + i * (w + gap)
        out += (f'<div class="step {cls}" style="left:{x}px;top:{base-h}px;width:{w}px;height:{h}px;padding:{int(24*sc)}px {int(24*sc)}px">'
                f'<div class="v" style="font-size:{vsz}px">{v}</div><div class="u" style="font-size:{int(20*sc)}px;margin-top:{int(6*sc)}px">GÜN</div>'
                f'<div class="d" style="position:absolute;left:{int(24*sc)}px;bottom:{int(22*sc)}px;font-size:{int(22*sc)}px">{d1}<br><span style="opacity:.75;font-size:{int(18*sc)}px">{d2}</span></div></div>')
    return out

def balance(x, y, w, h, sc=1.0):
    nums = [("48", "HAK EDİLEN"), ("36", "KULLANILAN"), ("12", "KALAN")]
    n = "".join(f'<div class="n"><div style="font-size:{int(58*sc)}px;{"color:#7FE6D2" if i==2 else ""}">{a}</div><div style="font-size:{int(13*sc)}px;margin-top:4px">{bb}</div></div>' for i, (a, bb) in enumerate(nums))
    return (f'<div class="abs bal" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:0 {int(30*sc)}px">'
            f'<div class="t" style="font-size:{int(22*sc)}px">nilSOFT PDKS<br><em>kıdem ve yaşa göre</em><br>kendisi hesaplar</div>'
            f'<div style="display:flex;gap:{int(30*sc)}px">{n}</div></div>')

def card2(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("navy", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(240,128,80,.14);border:2px solid rgba(240,128,80,.6);color:#B4441A;font-size:{20 if story else 18}px">{SPARK("#F08050")}İK İPUCU · İŞ KANUNU MD. 53</div>'
    hs = 136 if story else 124
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Yıllık izin</div><div class="g2 grad" style="padding-bottom:.06em">kaç gün?</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(440 if story else 400, "#F08050", "#F7B267", "u2")}</div>'
    if not story:
        b += '<div class="abs kau" style="left:640px;top:250px;font-size:56px;color:#E8673C;transform:rotate(-7deg)">kıdeme göre!</div>'
        b += stairs(64, 930, 302, 22, [270, 370, 470], 150)
        b += tag(60, 470, "hist", "#E0F5F1", "#0B6E66", "Önceki çalışma dönemleri", "kıdeme eklenir", 19, -2)
        b += ('<div class="abs note" style="left:64px;top:950px;padding:14px 22px 14px 14px;font-size:20px">'
              '<b>en az 20</b>18 yaş ve altı ile 50 yaş ve üstü işçilerde</div>')
        b += balance(64, 1030, 952, 150)
        b += cta("linear-gradient(95deg,#0B6E66 0%,#14A08F 55%,#2CC3A6 100%)", "#FFFFFF", "#F08050", "#FFFFFF", 56, 1220, 968, 100, False)
    else:
        b += '<div class="abs kau" style="left:600px;top:560px;font-size:64px;color:#E8673C;transform:rotate(-7deg)">kıdeme göre!</div>'
        b += stairs(64, 1190, 302, 22, [320, 430, 540], 170, 1.05)
        b += tag(60, 680, "hist", "#E0F5F1", "#0B6E66", "Önceki çalışma dönemleri", "kıdeme eklenir", 21, -2)
        b += ('<div class="abs note" style="left:64px;top:1212px;padding:14px 22px 14px 14px;font-size:22px">'
              '<b>en az 20</b>18 yaş ve altı ile 50 yaş ve üstü işçilerde</div>')
        b += balance(64, 1300, 952, 170, 1.06)
        b += cta("linear-gradient(95deg,#0B6E66 0%,#14A08F 55%,#2CC3A6 100%)", "#FFFFFF", "#F08050", "#FFFFFF", 56, 1522, 968, 110)
    return html(C2, f'<div class="km" style="position:absolute;inset:0">{b}</div>', H)

# =====================================================================
# K3 — CİHAZ ENTEGRASYONU + ÇOKLU LOKASYON · gece moru + magenta→turuncu
# =====================================================================
C3 = """
.mr { background:
  radial-gradient(720px 520px at 50% 62%, rgba(255,79,163,.22), transparent 62%),
  radial-gradient(560px 520px at 100% 0%, rgba(255,154,60,.18), transparent 60%),
  radial-gradient(rgba(255,255,255,.08) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(165deg,#2E1160 0%,#1E0A42 50%,#110526 100%); color:#fff; }
.g3 { background-image:linear-gradient(90deg,#FF5FA8 0%,#FF9A3C 55%,#FFD36B 100%); }
.dev { position:absolute; border-radius:26px; background:rgba(255,255,255,.08); border:2px solid rgba(255,255,255,.18);
  display:flex; align-items:center; gap:20px; backdrop-filter:blur(2px); }
.dev .t b { display:block; font-family:"Brico"; font-weight:800; font-stretch:85%; line-height:1; }
.dev .t span { display:block; color:#FFC7E2; font-weight:600; margin-top:6px; }
.term { flex:none; border-radius:14px; background:linear-gradient(180deg,#3B3F4A,#1C1E24); position:relative; box-shadow:0 10px 20px rgba(0,0,0,.4), inset 0 0 0 2px rgba(255,255,255,.12); }
.term .sc { position:absolute; left:10%; right:10%; top:9%; height:34%; border-radius:6px; background:linear-gradient(135deg,#5BE0FF,#2A7BFF); }
.term .fp { position:absolute; left:50%; bottom:12%; transform:translateX(-50%); border-radius:50%; border:3px solid #FF9A3C; }
.term.ph { border-radius:16px; background:#0A0A0E; }
.term.ph .sc { top:7%; bottom:7%; height:auto; background:#fff; left:8%; right:8%; display:grid; place-items:center; }
.win { background:#fff; color:#1B1530; border-radius:24px; overflow:hidden; box-shadow:0 50px 100px rgba(0,0,0,.55), 0 0 140px rgba(255,79,163,.22); }
.win .bar { display:flex; justify-content:space-between; align-items:center; padding:16px 24px; border-bottom:1px solid #ECE8F3; }
.win .bar b { font-size:21px; } .win .bar span { color:#6E6585; font-weight:600; font-size:16px; display:flex; align-items:center; gap:8px; }
.win .bar span i { width:10px; height:10px; border-radius:50%; background:#22C55E; }
.win .hrow, .win .row { display:grid; grid-template-columns: 90px 1.2fr 1.5fr 70px; align-items:center; padding:0 24px; }
.win .hrow { color:#8A82A0; font-weight:700; letter-spacing:.08em; background:#F7F5FB; }
.win .row { border-top:1px solid #F0EDF5; }
.win .row .m { font-family:"PlexMono"; }
.win .loc { display:inline-flex; align-items:center; gap:8px; font-weight:600; white-space:nowrap; }
.win .loc i { width:12px; height:12px; border-radius:4px; }
.win .gc { justify-self:end; font-family:"PlexMono"; font-weight:600; border-radius:8px; padding:2px 10px; background:#E8F9EF; color:#15803D; }
.chk3 { background:rgba(255,95,168,.10); border:2px solid rgba(255,154,60,.55); color:#fff; }
"""

LOCS = [("Fabrika · Gerzele", "Kart + parmak izi", "#FF5FA8", "fp"), ("Depo · Kınıklı", "Kart okuyucu", "#FF9A3C", "card"),
        ("Mağaza · Çamlaraltı", "Mobil QR", "#FFD36B", "ph")]

def term(kind, s):
    if kind == "ph":
        q = ic("qr", "#1B1530").replace("<svg ", f'<svg width="{int(s*.36)}" height="{int(s*.36)}" ')
        return f'<div class="term ph" style="width:{int(s*.56)}px;height:{s}px"><div class="sc">{q}</div></div>'
    fp = f'<div class="fp" style="width:{int(s*.3)}px;height:{int(s*.3)}px"></div>' if kind == "fp" else \
         f'<div class="fp" style="width:{int(s*.42)}px;height:{int(s*.2)}px;border-radius:6px;border-color:#FF9A3C"></div>'
    return f'<div class="term" style="width:{int(s*.72)}px;height:{s}px"><div class="sc"></div>{fp}</div>'

def device_tiles(y, w, h, gap, sc=1.0, x0=56):
    out = ""
    for i, (a, bb, col, k) in enumerate(LOCS):
        x = x0 + i * (w + gap)
        out += (f'<div class="dev" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:0 {int(20*sc)}px;border-color:{col}66">'
                f'{term(k, int(104*sc))}<div class="t"><b style="font-size:{int(25*sc)}px">{a.split(" · ")[0]}</b>'
                f'<span style="font-size:{int(18*sc)}px">{a.split(" · ")[1]}</span>'
                f'<span style="font-size:{int(15*sc)}px;color:#fff;opacity:.7;margin-top:4px">{bb}</span></div></div>')
    return out

def lines(y1, y2, xs, xe, cols):
    w = 1080; h = y2 - y1
    p = "".join(f'<path d="M{x},2 C{x},{h*0.55} {xe},{h*0.45} {xe},{h-2}" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="10 9" stroke-linecap="round"/>'
                f'<circle cx="{x}" cy="4" r="7" fill="{c}"/>' for x, c in zip(xs, cols))
    return f'<svg class="abs" style="left:0;top:{y1}px" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">{p}</svg>'

def window(w, sc=1.0, n=5):
    rows = [("08:02", "Elif K.", 0, "G"), ("08:04", "Murat T.", 1, "G"), ("08:05", "Selin A.", 2, "G"),
            ("08:07", "Hakan D.", 0, "G"), ("08:09", "Zeynep Ö.", 1, "G")]
    rows = rows[:n]; rh = int(54 * sc); fs = int(18 * sc)
    r = "".join(f'<div class="row" style="height:{rh}px;font-size:{fs}px"><span class="m">{t}</span><span>{n}</span>'
                f'<span class="loc"><i style="background:{LOCS[l][2]}"></i>{LOCS[l][0].split(" · ")[1]}</span><span class="gc">{g}</span></div>'
                for t, n, l, g in rows)
    return (f'<div class="win" style="width:{w}px"><div class="bar"><b>Son okutmalar · 3 lokasyon</b><span><i></i>otomatik okuma açık</span></div>'
            f'<div class="hrow" style="height:{int(40*sc)}px;font-size:{int(13*sc)}px"><span>SAAT</span><span>PERSONEL</span><span>LOKASYON</span><span style="justify-self:end">YÖN</span></div>{r}</div>')

def card3(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("white", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(255,95,168,.14);border:2px solid rgba(255,95,168,.55);color:#FFD0E6;font-size:{20 if story else 18}px">{SPARK("#FF9A3C")}CİHAZ ENTEGRASYONU · ÇOKLU LOKASYON</div>'
    hs = 132 if story else 118
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Üç adres,</div><div class="g3 grad" style="padding-bottom:.06em">tek puantaj.</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(560 if story else 520, "#FF5FA8", "#FFD36B", "u3")}</div>'
    cols = [l[2] for l in LOCS]
    if not story:
        b += '<div class="abs kau" style="left:450px;top:172px;font-size:48px;color:#FFD36B;transform:rotate(-7deg)">hepsi tek ekranda!</div>'
        b += device_tiles(430, 310, 170, 19, 0.95)
        b += lines(600, 712, [211, 540, 869], 540, cols)
        b += f'<div class="abs" style="left:150px;top:712px">{window(780, 0.95, 4)}</div>'
        b += tag(40, 1016, "plug", "#FFE6F2", "#C2185B", "ZKTeco uyumlu", "kart ve parmak izi cihazları", 19, -2)
        b += tag(690, 1020, "sync", "#FFF0DE", "#C2620A", "Otomatik okuma", "belli aralıkla çekilir", 19, 2)
        b += chips([("Çoklu lokasyon her pakette", 380), ("Ek işyeri ücreti yok", 300)], 64, 1132, "chk3", "#FF9A3C", 21)
        b += cta("linear-gradient(95deg,#FF5FA8 0%,#FF9A3C 55%,#FFD36B 100%)", "#2A0A2E", "#1E0A42", "#FF9A3C", 56, 1220, 968, 100, False)
    else:
        b += '<div class="abs kau" style="left:470px;top:560px;font-size:60px;color:#FFD36B;transform:rotate(-7deg)">hepsi tek ekranda!</div>'
        b += device_tiles(680, 310, 190, 19, 1.0)
        b += lines(870, 990, [211, 540, 869], 540, cols)
        b += f'<div class="abs" style="left:90px;top:990px">{window(900, 1.05, 4)}</div>'
        b += tag(560, 1316, "sync", "#FFF0DE", "#C2620A", "Otomatik okuma", "belli aralıkla çekilir", 21, 2.5)
        b += tag(40, 1316, "plug", "#FFE6F2", "#C2185B", "ZKTeco uyumlu", "kart ve parmak izi", 21, -2.5)
        b += chips([("Çoklu lokasyon her pakette", 400), ("Ek işyeri ücreti yok", 316)], 64, 1446, "chk3", "#FF9A3C", 23)
        b += cta("linear-gradient(95deg,#FF5FA8 0%,#FF9A3C 55%,#FFD36B 100%)", "#2A0A2E", "#1E0A42", "#FF9A3C", 56, 1522, 968, 110)
    return html(C3, f'<div class="mr" style="position:absolute;inset:0">{b}</div>', H)

JOBS = [("2026-12-14_gorevli_mesai", card1(False), 1350), ("2026-12-14_gorevli_mesai_story", card1(True), 1920),
        ("2026-12-16_yillik_izin_kac_gun", card2(False), 1350), ("2026-12-16_yillik_izin_kac_gun_story", card2(True), 1920),
        ("2026-12-18_cihaz_lokasyon", card3(False), 1350), ("2026-12-18_cihaz_lokasyon_story", card3(True), 1920)]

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
