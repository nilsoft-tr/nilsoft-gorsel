# -*- coding: utf-8 -*-
"""Hafta 21–25.12.2026 kartları (v3 kampanya tarzı), her biri ayrı renk dünyası ve yerleşim:
K1 Pzt 21.12  İK ipucu: yasal çalışma sınırları — domates kırmızısı + krem, karo ızgarası (5 dev rakam + nilSOFT karosu)
K2 Çar 23.12  PDKS değiştirmek zor değil        — koyu zeytin + şeftali, Excel kâğıdı → eşleştirme penceresi akışı
K3 Cum 25.12  Personel kartı: ısı haritası + zaman çizelgesi + Ctrl+K — açık lavanta + indigo/mercan, 3B eğik tek ekran
Yazılan özellikler yalnız bellekte doğrulanmış olanlar: Yasal Uyum sekmesi eşikleri (11/45/270/7,5), 11 saatten az dinlenen
personel raporu, uyarı zili 270 saat; Excel'den personel/hareket aktarımı (sütun eşleştirme), veri taşıma + uzaktan kurulum-eğitim
her pakette; personel kartında ay ısı haritası, zaman çizelgesi, kişi araçları (puantaj, PDF fişi, işe geri al), Ctrl+K.
Çalıştırma: python3 sablon/hafta_1221.py  → sablon/out/*.png   (yardımcılar hafta_1207.py'den)
"""
import os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hafta_1207 import BASE, CHECK, ARROW, SPARK, ICON, ic, html, underline, tag, cta, logo, chips, D, ROOT, OUT

ICON.update({
 "law": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M7 21h10M5 7h14"/><path d="M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z"/></svg>',
 "moon": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>',
 "xls": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3.5" width="16" height="17" rx="2"/><path d="M8.5 8.5l7 7M15.5 8.5l-7 7"/></svg>',
 "head": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/></svg>',
 "pdf": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3.5H7a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8.5z"/><path d="M14 3.5v5h5M9 13h6M9 16.5h4"/></svg>',
 "undo": '<svg viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/></svg>',
})

# =====================================================================
# K1 — İK İPUCU: YASAL ÇALIŞMA SINIRLARI · domates kırmızısı + krem
# =====================================================================
C1 = """
.rd { background:
  radial-gradient(700px 560px at 100% 8%, rgba(255,200,120,.30), transparent 62%),
  radial-gradient(640px 600px at 0% 100%, rgba(255,90,140,.22), transparent 60%),
  radial-gradient(rgba(255,243,226,.13) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(160deg,#E8472E 0%,#C42C1B 50%,#8A170E 100%); color:#FFF3E2; }
.g1 { background-image:linear-gradient(90deg,#FFF3E2 0%,#FFD9A8 55%,#FFB37A 100%); }
.lt { position:absolute; border-radius:26px; overflow:hidden; }
.lt.c { background:#FFF3E2; color:#8A170E; box-shadow:0 26px 50px rgba(60,5,0,.35); }
.lt.o { background:rgba(255,243,226,.10); border:2px solid rgba(255,243,226,.45); color:#FFF3E2; }
.lt.k { background:#1C0B08; color:#FFF3E2; box-shadow:0 30px 60px rgba(30,0,0,.5); }
.lt .art { font-weight:700; letter-spacing:.1em; opacity:.7; }
.lt .v { font-family:"Brico"; font-weight:800; font-stretch:75%; line-height:.82; letter-spacing:-0.02em; display:flex; align-items:baseline; gap:10px; }
.lt .v small { font-family:"Plex"; font-weight:700; letter-spacing:.06em; font-stretch:100%; }
.lt .d { font-weight:600; line-height:1.18; position:absolute; }
.lt .ico { position:absolute; border-radius:14px; display:grid; place-items:center; }
.lt.k ul { list-style:none; }
.lt.k li { display:flex; gap:10px; align-items:flex-start; font-weight:600; line-height:1.2; }
.lt.k li svg { flex:none; }
.chk1 { background:rgba(28,11,8,.28); border:2px solid rgba(255,217,168,.6); color:#FFF3E2; }
"""

LIMITS = [("c", "MD. 63", "45", "saat", "Haftalık çalışma<br>süresi", "clock"),
          ("o", "MD. 63", "11", "saat", "Günlük en fazla<br>çalışma", "clock"),
          ("c", "MD. 41", "270", "saat", "Yıllık fazla mesai<br>sınırı", "trend"),
          ("o", "MD. 69", "7,5", "saat", "Gece çalışması<br>en fazla", "moon"),
          ("c", "YÖNETMELİK", "11", "saat", "Vardiya arası<br>en az dinlenme", "clock")]

def limit_tiles(x0, y0, w, h, gap, cols, sc=1.0):
    out = ""
    for i, (cls, art, v, u, d, icn) in enumerate(LIMITS):
        x = x0 + (i % cols) * (w + gap); y = y0 + (i // cols) * (h + gap)
        icol = "#C42C1B" if cls == "c" else "#FFD9A8"
        ibg = "#FFE1C7" if cls == "c" else "rgba(255,243,226,.14)"
        p = int(22 * sc)
        out += (f'<div class="lt {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:{p}px">'
                f'<div class="art" style="font-size:{int(15*sc)}px">{art}</div>'
                f'<div class="ico" style="right:{p}px;top:{p-4}px;width:{int(46*sc)}px;height:{int(46*sc)}px;background:{ibg}">'
                f'{ic(icn, icol).replace("<svg ", f"<svg width={int(26*sc)} height={int(26*sc)} ")}</div>'
                f'<div class="v" style="font-size:{int(118*sc)}px;margin-top:{int(14*sc)}px">{v}<small style="font-size:{int(20*sc)}px">{u}</small></div>'
                f'<div class="d" style="left:{p}px;bottom:{int(20*sc)}px;font-size:{int(20*sc)}px">{d}</div></div>')
    # 6. karo: nilSOFT
    i = 5
    x = x0 + (i % cols) * (w + gap); y = y0 + (i // cols) * (h + gap)
    items = ["Yasal Uyum ekranı", "11 saatten az dinlenen raporu", "270 saate yaklaşana zil"]
    li = "".join(f'<li style="font-size:{int(19*sc)}px;margin-top:{int(10*sc)}px">{CHECK("#FFB37A").replace("<svg ", f"<svg width={int(22*sc)} height={int(22*sc)} ")}{t}</li>' for t in items)
    out += (f'<div class="lt k" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:{int(22*sc)}px">'
            f'<img src="file://{D}/logo_white.png" style="width:{int(92*sc)}px;display:block">'
            f'<div style="font-family:Brico;font-weight:800;font-stretch:80%;font-size:{int(28*sc)}px;line-height:1;margin-top:{int(10*sc)}px;color:#FFD9A8">sizin yerinize izler</div>'
            f'<ul>{li}</ul></div>')
    return out

def card1(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("white", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(28,11,8,.25);border:2px solid rgba(255,217,168,.6);color:#FFE7CC;font-size:{20 if story else 18}px">{SPARK("#FFD9A8")}İK İPUCU · İŞ KANUNU</div>'
    hs = 128 if story else 114
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Kaç saat</div><div class="g1 grad" style="padding-bottom:.06em">çalıştırabilirim?</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(560 if story else 520, "#FFD9A8", "#FFFFFF", "u1")}</div>'
    if not story:
        b += '<div class="abs kau" style="left:560px;top:166px;font-size:50px;color:#FFE7CC;transform:rotate(-7deg)">yasal sınırlar!</div>'
        b += limit_tiles(56, 436, 312, 300, 16, 3, 0.95)
        b += chips([("Kaydedin, işinize yarar", 330), ("Sınırı aşan önünüze gelir", 352)], 64, 1112, "chk1", "#FFD9A8", 21)
        b += cta("linear-gradient(95deg,#FFF3E2 0%,#FFD9A8 55%,#FFB37A 100%)", "#7A130B", "#C42C1B", "#FFF3E2", 56, 1220, 968, 100, False)
    else:
        b += '<div class="abs kau" style="left:480px;top:300px;font-size:60px;color:#FFE7CC;transform:rotate(-7deg)">yasal sınırlar!</div>'
        b += limit_tiles(56, 588, 476, 264, 14, 2, 1.06)
        b += chips([("Kaydedin, işinize yarar", 350), ("Sınırı aşan önünüze gelir", 374)], 64, 1440, "chk1", "#FFD9A8", 22)
        b += cta("linear-gradient(95deg,#FFF3E2 0%,#FFD9A8 55%,#FFB37A 100%)", "#7A130B", "#C42C1B", "#FFF3E2", 56, 1522, 968, 110)
    return html(C1, f'<div class="rd" style="position:absolute;inset:0">{b}</div>', H)

# =====================================================================
# K2 — PDKS DEĞİŞTİRMEK ZOR DEĞİL · koyu zeytin + şeftali
# =====================================================================
C2 = """
.ol { background:
  radial-gradient(720px 540px at 96% 46%, rgba(255,179,138,.24), transparent 62%),
  radial-gradient(600px 600px at 0% 0%, rgba(214,232,140,.16), transparent 60%),
  radial-gradient(rgba(255,255,255,.08) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(165deg,#455428 0%,#2C3618 50%,#161C0A 100%); color:#FBF6E8; }
.g2 { background-image:linear-gradient(90deg,#FFB38A 0%,#FFD3A1 55%,#F4F1B0 100%); }
.xl { background:#fff; color:#1D2410; border-radius:18px; overflow:hidden; box-shadow:0 40px 80px rgba(0,0,0,.5); }
.xl .t { display:flex; align-items:center; gap:10px; padding:12px 16px; background:#1E7A45; color:#fff; font-weight:700; }
.xl table { border-collapse:collapse; width:100%; }
.xl td, .xl th { border:1px solid #DCE3D5; padding:0 10px; text-align:left; white-space:nowrap; }
.xl th { background:#EEF4EA; color:#4A5A3C; font-weight:700; }
.xl td.m { font-family:"PlexMono"; }
.xl th.cn { background:#F6F8F3; color:#8A9680; text-align:center; font-weight:600; }
.mp { background:#FBF6E8; color:#1D2410; border-radius:24px; overflow:hidden; box-shadow:0 50px 100px rgba(0,0,0,.55), 0 0 120px rgba(255,179,138,.2); }
.mp .bar { display:flex; justify-content:space-between; align-items:center; padding:16px 22px; background:#fff; border-bottom:1px solid #E8E2D0; }
.mp .bar b { font-weight:700; } .mp .bar span { color:#7A7560; font-weight:600; }
.mp .hr, .mp .r { display:grid; grid-template-columns: 1fr 44px 1fr; align-items:center; padding:0 22px; }
.mp .hr { color:#8A8468; font-weight:700; letter-spacing:.08em; }
.mp .r { border-top:1px solid #EEE7D4; }
.mp .x { display:inline-flex; align-items:center; gap:8px; background:#E5F2E9; color:#1E7A45; border-radius:10px; padding:5px 12px; font-weight:600; white-space:nowrap; justify-self:start; }
.mp .p { display:inline-flex; align-items:center; gap:8px; background:#FFE6D6; color:#A3461A; border-radius:10px; padding:5px 12px; font-weight:700; white-space:nowrap; justify-self:start; }
.mp .ar { color:#C9B98F; font-weight:800; text-align:center; }
.mp .ok { display:flex; align-items:center; gap:12px; justify-content:space-between; background:#2C3618; color:#fff; padding:0 22px; font-weight:700; }
.mp .ok em { font-style:normal; color:#FFD3A1; font-family:"PlexMono"; }
.mp .btn { background:linear-gradient(95deg,#FFB38A,#FFD3A1); color:#2C3618; border-radius:12px; padding:8px 18px; font-weight:800; }
.stp { display:flex; align-items:center; gap:14px; border-radius:999px; background:rgba(251,246,232,.08); border:2px solid rgba(255,211,161,.45); font-weight:600; white-space:nowrap; }
.stp i { font-style:normal; border-radius:50%; background:linear-gradient(135deg,#FFB38A,#FFD3A1); color:#2C3618; display:grid; place-items:center; font-family:"Brico"; font-weight:800; flex:none; }
.chk2 { background:rgba(251,246,232,.08); border:2px solid rgba(244,241,176,.45); color:#FBF6E8; }
"""

def excel(w, sc=1.0):
    rh = int(40 * sc); fs = int(16 * sc)
    rows = [("1001", "Ayşe Yılmaz", "Dokuma", "03.02.2019"), ("1002", "Mehmet Kaya", "Boyahane", "11.06.2021"),
            ("1003", "Elif Demir", "Konfeksiyon", "02.09.2022"), ("1004", "Can Öztürk", "Depo", "15.01.2024"),
            ("1005", "Zeynep Ak", "Kalite", "08.04.2025")]
    head = "".join(f'<th style="height:{rh}px;font-size:{fs}px">{h}</th>' for h in ["Sicil", "Ad Soyad", "Bölüm", "Giriş"])
    cn = "".join(f'<th class="cn" style="height:{int(28*sc)}px;font-size:{int(13*sc)}px">{c}</th>' for c in "ABCD")
    body = "".join(f'<tr>{"".join(f"<td class={chr(34)}{"m" if j in (0,3) else ""}{chr(34)} style={chr(34)}height:{rh}px;font-size:{fs}px{chr(34)}>{v}</td>" for j, v in enumerate(r))}</tr>' for r in rows)
    return (f'<div class="xl" style="width:{w}px"><div class="t" style="font-size:{int(18*sc)}px">{ic("xls", "#fff").replace("<svg ", f"<svg width={int(22*sc)} height={int(22*sc)} ")}personel_listesi.xlsx</div>'
            f'<table><tr>{cn}</tr><tr>{head}</tr>{body}</table></div>')

def mapper(w, sc=1.0):
    rh = int(56 * sc); fs = int(18 * sc)
    rows = [("Sicil", "Sicil No"), ("Ad Soyad", "Adı Soyadı"), ("Bölüm", "Bölüm"), ("Giriş", "İşe Giriş Tarihi")]
    r = "".join(f'<div class="r" style="height:{rh}px;font-size:{fs}px"><span class="x">{a}</span><span class="ar" style="font-size:{int(26*sc)}px">→</span><span class="p">{b}</span></div>' for a, b in rows)
    return (f'<div class="mp" style="width:{w}px"><div class="bar" style="font-size:{int(20*sc)}px"><b>Excel\'den Aktarım · Personel Kartları</b></div>'
            f'<div class="hr" style="height:{int(40*sc)}px;font-size:{int(13*sc)}px"><span>EXCEL SÜTUNU</span><span></span><span>nilSOFT PDKS ALANI</span></div>{r}'
            f'<div class="ok" style="height:{int(70*sc)}px;font-size:{int(19*sc)}px"><span>Hazır: <em>5 personel</em></span><span class="btn" style="font-size:{int(19*sc)}px">Aktar</span></div></div>')

def steps(x, y, items, fs, sc=1.0, gap=14):
    out, cx = "", x
    for n, (t, w) in enumerate(items, 1):
        out += (f'<div class="abs stp" style="left:{cx}px;top:{y}px;width:{w}px;padding:8px 20px 8px 8px;font-size:{fs}px">'
                f'<i style="width:{int(46*sc)}px;height:{int(46*sc)}px;font-size:{int(26*sc)}px">{n}</i>{t}</div>')
        cx += w + gap
    return out

def card2(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("white", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(255,179,138,.12);border:2px solid rgba(255,179,138,.6);color:#FFD9C2;font-size:{20 if story else 18}px">{SPARK("#FFB38A")}KOLAY GEÇİŞ · VERİ TAŞIMA</div>'
    hs = 130 if story else 116
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>PDKS değiştirmek</div><div class="g2 grad" style="padding-bottom:.06em">zor değil.</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(420 if story else 380, "#FFB38A", "#F4F1B0", "u2")}</div>'
    if not story:
        b += '<div class="abs kau" style="left:500px;top:286px;font-size:46px;color:#FFD3A1;transform:rotate(-6deg)">verileriniz taşınır!</div>'
        b += f'<div class="abs" style="left:44px;top:440px;transform:rotate(-4deg)">{excel(470, 0.92)}</div>'
        b += f'<div class="abs" style="left:430px;top:560px;transform:rotate(2.5deg)">{mapper(600, 0.98)}</div>'
        b += steps(56, 1000, [("Excel'i seçin", 250), ("Sütunları eşleştirin", 330), ("Aktarın", 190)], 21)
        b += tag(64, 880, "head", "#FFE6D6", "#A3461A", "Uzaktan kurulum ve eğitim", "her pakette dahil", 19, -2)
        b += chips([("Veri taşıma her pakette dahil", 386), ("Personel ve hareket aktarımı", 384)], 64, 1112, "chk2", "#FFD3A1", 21)
        b += cta("linear-gradient(95deg,#FFB38A 0%,#FFD3A1 55%,#F4F1B0 100%)", "#2C3618", "#2C3618", "#FFD3A1", 56, 1220, 968, 100, False)
    else:
        b += '<div class="abs kau" style="left:520px;top:560px;font-size:58px;color:#FFD3A1;transform:rotate(-6deg)">verileriniz taşınır!</div>'
        b += f'<div class="abs" style="left:46px;top:660px;transform:rotate(-3.5deg)">{excel(540, 1.02)}</div>'
        b += f'<div class="abs" style="left:230px;top:990px;transform:rotate(2deg)">{mapper(780, 1.02)}</div>'
        b += tag(640, 760, "head", "#FFE6D6", "#A3461A", "Uzaktan kurulum", "ve eğitim dahil", 20, 3)
        b += steps(64, 1424, [("Excel'i seçin", 262), ("Sütunları eşleştirin", 348), ("Aktarın", 200)], 22, 1.05)
        b += cta("linear-gradient(95deg,#FFB38A 0%,#FFD3A1 55%,#F4F1B0 100%)", "#2C3618", "#2C3618", "#FFD3A1", 56, 1522, 968, 110)
    return html(C2, f'<div class="ol" style="position:absolute;inset:0">{b}</div>', H)

# =====================================================================
# K3 — PERSONEL KARTI: ISI HARİTASI + ZAMAN ÇİZELGESİ + Ctrl+K · lavanta + indigo/mercan
# =====================================================================
C3 = """
.lv { background:
  radial-gradient(720px 560px at 100% 60%, rgba(255,92,122,.20), transparent 62%),
  radial-gradient(640px 600px at 0% 10%, rgba(91,75,255,.18), transparent 60%),
  radial-gradient(rgba(34,22,94,.10) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(170deg,#F5F1FF 0%,#E8DFFF 60%,#DACDFF 100%); color:#22165E; }
.g3 { background-image:linear-gradient(90deg,#3B2BB8 0%,#8A3FD1 50%,#FF5C7A 100%); }
.pk { background:#fff; border-radius:26px; overflow:hidden; color:#22165E;
  box-shadow:0 60px 110px rgba(34,22,94,.35), 0 0 0 1px rgba(34,22,94,.06); }
.pk .top { display:flex; align-items:center; gap:18px; padding:20px 26px; background:linear-gradient(95deg,#2A1C7A,#4A2FB0); color:#fff; }
.pk .av { border-radius:50%; background:linear-gradient(135deg,#FF8FA3,#FF5C7A); display:grid; place-items:center; font-family:"Brico"; font-weight:800; flex:none; }
.pk .top b { display:block; font-family:"Brico"; font-weight:800; font-stretch:85%; line-height:1; }
.pk .top span { display:block; color:#CFC6FF; font-weight:600; margin-top:6px; }
.pk .tabs { display:flex; gap:6px; padding:12px 22px 0; border-bottom:1px solid #ECE8F7; }
.pk .tabs div { padding:8px 14px; border-radius:10px 10px 0 0; font-weight:600; color:#7C74A6; white-space:nowrap; }
.pk .tabs div.on { background:#F2EEFF; color:#3B2BB8; box-shadow:inset 0 -3px 0 #3B2BB8; }
.pk .bd { display:grid; grid-template-columns: 1.05fr 1fr; gap:22px; padding:20px 24px 24px; }
.pk h4 { font-weight:700; letter-spacing:.1em; color:#8C84B4; }
.hm { display:grid; grid-template-columns:repeat(7,1fr); }
.hm div { border-radius:7px; }
.hm .w { font-weight:700; color:#A39CC7; text-align:center; background:none; }
.lg { display:flex; flex-wrap:wrap; gap:6px 14px; color:#5C5488; font-weight:600; }
.lg span { display:inline-flex; align-items:center; gap:6px; white-space:nowrap; }
.lg i { width:14px; height:14px; border-radius:4px; display:inline-block; }
.tl { position:relative; }
.tl:before { content:""; position:absolute; left:9px; top:8px; bottom:8px; width:3px; background:#E6E0FA; border-radius:2px; }
.tl .e { position:relative; display:flex; gap:14px; align-items:flex-start; }
.tl .e i { flex:none; width:21px; height:21px; border-radius:50%; border:4px solid #fff; box-shadow:0 0 0 2px currentColor; margin-top:2px; }
.tl .e b { display:block; font-weight:700; color:#22165E; line-height:1.15; }
.tl .e span { display:block; font-family:"PlexMono"; color:#8C84B4; }
.ck { display:flex; align-items:center; gap:14px; background:#1B1149; color:#fff; border-radius:20px; box-shadow:0 30px 60px rgba(27,17,73,.45); white-space:nowrap; }
.ck .k { display:inline-flex; gap:6px; }
.ck .k span { background:#3A2D85; border:1px solid #5A4BB8; border-bottom-width:3px; border-radius:8px; padding:3px 10px; font-family:"PlexMono"; color:#CFC6FF; }
.ck .q { font-family:"PlexMono"; color:#fff; }
.ck .q em { font-style:normal; color:#FF8FA3; }
.ck .cur { width:3px; background:#FF5C7A; }
.ck .res { color:#CFC6FF; font-weight:600; }
.chk3 { background:rgba(255,255,255,.7); border:2px solid rgba(59,43,184,.3); color:#22165E; }
"""

# Aralık 2026: 1 Aralık Salı. N=normal, G=geç, I=izin, D=devamsız, T=tatil/hafta sonu, B=boş(henüz)
HM = "-NNNNTT" "NNGNNTT" "NNNIITT" "NNNNNTT" "NNDNBTT" "BBB----"
HMC = {"N": "#7BD88F", "G": "#FFC34D", "I": "#7FA8FF", "D": "#FF5C7A", "T": "#E3DEF3", "B": "#F4F2FA", "-": "transparent"}

def heatmap(cell, gap, sc=1.0):
    w = "".join(f'<div class="w" style="font-size:{int(12*sc)}px">{d}</div>' for d in ["Pt", "Sa", "Ça", "Pe", "Cu", "Ct", "Pz"])
    c = "".join(f'<div style="height:{cell}px;background:{HMC[k]}"></div>' for k in HM)
    lg = "".join(f'<span><i style="background:{HMC[k]}"></i>{t}</span>' for k, t in [("N", "Normal"), ("G", "Geç"), ("I", "İzin"), ("D", "Devamsız")])
    return (f'<div><h4 style="font-size:{int(13*sc)}px;margin-bottom:{int(10*sc)}px">ARALIK 2026 · ISI HARİTASI</h4>'
            f'<div class="hm" style="gap:{gap}px">{w}{c}</div><div class="lg" style="font-size:{int(13*sc)}px;margin-top:{int(12*sc)}px">{lg}</div></div>')

def timeline(sc=1.0):
    ev = [("#3B2BB8", "İşe giriş", "03.02.2019"), ("#22A06B", "Forklift sertifikası", "14.05.2022"),
          ("#E58A00", "Zimmet: iş ayakkabısı", "09.01.2024"), ("#7FA8FF", "Yıllık izin · 14 gün", "07.07.2025"),
          ("#FF5C7A", "KVKK evrakı yüklendi", "02.03.2026")]
    e = "".join(f'<div class="e" style="color:{c};margin-top:{int(13*sc) if i else 0}px"><i></i><div><b style="font-size:{int(16*sc)}px">{t}</b><span style="font-size:{int(13*sc)}px">{d}</span></div></div>' for i, (c, t, d) in enumerate(ev))
    return f'<div><h4 style="font-size:{int(13*sc)}px;margin-bottom:{int(12*sc)}px">ZAMAN ÇİZELGESİ</h4><div class="tl">{e}</div></div>'

def pkart(w, cell, sc=1.0):
    tabs = "".join(f'<div class="{"on" if t == "Zaman çizelgesi" else ""}" style="font-size:{int(15*sc)}px">{t}</div>' for t in ["Genel", "Puantaj", "İzin", "Zaman çizelgesi"])
    return (f'<div class="pk" style="width:{w}px"><div class="top"><div class="av" style="width:{int(64*sc)}px;height:{int(64*sc)}px;font-size:{int(28*sc)}px">AY</div>'
            f'<div><b style="font-size:{int(28*sc)}px">Ayşe Yılmaz</b><span style="font-size:{int(16*sc)}px">Dokuma · Sicil 1001 · kıdem 7 yıl 10 ay</span></div></div>'
            f'<div class="tabs">{tabs}</div><div class="bd">{heatmap(cell, int(6*sc), sc)}{timeline(sc)}</div></div>')

def ctrlk(x, y, sc=1.0, rot=-3):
    return (f'<div class="abs ck" style="left:{x}px;top:{y}px;padding:{int(14*sc)}px {int(22*sc)}px;font-size:{int(20*sc)}px;transform:rotate({rot}deg)">'
            f'<span class="k"><span>Ctrl</span><span>K</span></span><span class="q">ayşe <em>izin</em></span><span class="cur" style="height:{int(24*sc)}px"></span>'
            f'<span class="res">→ İzin girişi açılır</span></div>')

def card3(story):
    H = 1920 if story else 1350
    top = 190 if story else 64
    b = logo("navy", top, 150 if story else 136)
    b += f'<div class="abs pill" style="left:64px;top:{top+10}px;padding:10px 20px;background:rgba(255,92,122,.12);border:2px solid rgba(255,92,122,.5);color:#C2264A;font-size:{20 if story else 18}px">{SPARK("#FF5C7A")}PERSONEL KARTI</div>'
    hs = 132 if story else 120
    ty = top + (100 if story else 86)
    b += f'<div class="abs hd" style="left:60px;top:{ty}px;font-size:{hs}px"><div>Tüm geçmişi</div><div class="g3 grad" style="padding-bottom:.06em">tek kartta.</div></div>'
    b += f'<div class="abs" style="left:70px;top:{ty + int(hs*1.84)}px">{underline(480 if story else 440, "#3B2BB8", "#FF5C7A", "u3")}</div>'
    persp = "transform:perspective(1900px) rotateY(-11deg) rotateX(5deg) rotate(-1deg);transform-origin:50% 50%"
    if not story:
        b += '<div class="abs kau" style="left:640px;top:254px;font-size:52px;color:#E23E62;transform:rotate(-7deg)">tek bakışta!</div>'
        b += f'<div class="abs" style="left:70px;top:470px;{persp}">{pkart(900, 30, 0.95)}</div>'
        b += ctrlk(330, 408, 0.95, -2.5)
        b += tag(40, 1000, "pdf", "#FFE3E9", "#C2264A", "Puantaj fişi PDF", "tek tıkla", 19, -2.5)
        b += tag(720, 990, "undo", "#ECE8FF", "#3B2BB8", "İşe geri al", "aynı kartla devam", 19, 2.5)
        b += chips([("Ay ısı haritası", 232), ("Zaman çizelgesi", 240), ("Ctrl+K hızlı arama", 272)], 64, 1112, "chk3", "#3B2BB8", 21)
        b += cta("linear-gradient(95deg,#3B2BB8 0%,#8A3FD1 50%,#FF5C7A 100%)", "#FFFFFF", "#FFFFFF", "#3B2BB8", 56, 1220, 968, 100, False)
    else:
        b += '<div class="abs kau" style="left:620px;top:600px;font-size:60px;color:#E23E62;transform:rotate(-7deg)">tek bakışta!</div>'
        b += ctrlk(64, 690, 1.05, -2.5)
        b += f'<div class="abs" style="left:46px;top:790px;{persp}">{pkart(988, 32, 1.04)}</div>'
        b += tag(40, 1322, "pdf", "#FFE3E9", "#C2264A", "Puantaj fişi PDF", "tek tıkla", 21, -2.5)
        b += tag(660, 1322, "undo", "#ECE8FF", "#3B2BB8", "İşe geri al", "aynı kartla devam", 21, 2.5)
        b += chips([("Ay ısı haritası", 246), ("Zaman çizelgesi", 254), ("Ctrl+K hızlı arama", 290)], 64, 1432, "chk3", "#3B2BB8", 22)
        b += cta("linear-gradient(95deg,#3B2BB8 0%,#8A3FD1 50%,#FF5C7A 100%)", "#FFFFFF", "#FFFFFF", "#3B2BB8", 56, 1522, 968, 110)
    return html(C3, f'<div class="lv" style="position:absolute;inset:0">{b}</div>', H)

JOBS = [("2026-12-21_yasal_sinirlar", card1(False), 1350), ("2026-12-21_yasal_sinirlar_story", card1(True), 1920),
        ("2026-12-23_kolay_gecis", card2(False), 1350), ("2026-12-23_kolay_gecis_story", card2(True), 1920),
        ("2026-12-25_personel_karti", card3(False), 1350), ("2026-12-25_personel_karti_story", card3(True), 1920)]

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
