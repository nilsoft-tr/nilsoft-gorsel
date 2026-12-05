# -*- coding: utf-8 -*-
"""nilSOFT PDKS — "PDKS seçerken bu 5 şeye bakın" sponsorlu reklam.
  python3 reklam3.py kare 1.2 4 7 10 13.5 17 20     -> video kontrol kareleri
  python3 reklam3.py video                           -> reklam_5_sey.mp4 (1080x1920, 30 fps, 22 sn, sesli)
  python3 reklam3.py sabit                           -> sabit_gonderi.png (4:5) + sabit_hikaye.png (9:16)"""
import os, sys, subprocess, wave
import numpy as np
import qrcode
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
F = "/tmp/fonts2"
LOGO_W = "/home/claude/nilsoft-gorsel/sablon/logo_white.png"
LOGO_N = "/home/claude/nilsoft-gorsel/sablon/logo_navy.png"
W, H, FPS, DUR = 1080, 1920, 30, 22.0

INK, PAPER, LIME = "#0F172A", "#F4F1EA", "#A3E635"
BLUE, ORANGE, GREEN, PURPLE = "#1D4ED8", "#EA580C", "#15803D", "#6D28D9"

def qr_svg(size, data, fg="#0B0D12", bg="#fff", quiet=2):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(data); q.make()
    m = q.get_matrix(); n = len(m)
    r = "".join(f'<rect x="{x}" y="{y}" width="1.03" height="1.03"/>' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg viewBox="{-quiet} {-quiet} {n+2*quiet} {n+2*quiet}" width="{size}" height="{size}" shape-rendering="crispEdges" style="display:block">'
            f'<rect x="{-quiet}" y="{-quiet}" width="{n+2*quiet}" height="{n+2*quiet}" fill="{bg}"/><g fill="{fg}">{r}</g></svg>')

def ic(name, col, s=40, w=2.2):
    P = {"check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
         "shield": '<path d="M12 3l7.5 2.8v5.4c0 4.6-3.1 8-7.5 9.8-4.4-1.8-7.5-5.2-7.5-9.8V5.8L12 3z"/><path d="M8.6 12.2l2.4 2.4 4.4-4.6"/>',
         "table": '<rect x="3.5" y="4.5" width="17" height="15" rx="2.2"/><path d="M3.5 9.5h17M3.5 14.5h17M9.5 9.5v10"/>',
         "bell": '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.6 2H4.4L6 16.5z"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/>',
         "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2.2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
         "search": '<circle cx="10.5" cy="10.5" r="6.2"/><path d="M15.2 15.2 20 20"/>',
         "user": '<circle cx="12" cy="8.4" r="3.6"/><path d="M4.8 20c.8-3.6 3.6-5.6 7.2-5.6s6.4 2 7.2 5.6"/>',
         "cal": '<rect x="4" y="5.5" width="16" height="14.5" rx="2.4"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
         "box": '<path d="M4 8l8-4 8 4v8l-8 4-8-4z"/><path d="M4 8l8 4 8-4M12 12v8"/>',
         "arrow": '<path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/>',
         "server": '<rect x="4" y="4" width="16" height="7" rx="1.6"/><rect x="4" y="13" width="16" height="7" rx="1.6"/><path d="M7.5 7.5h.01M7.5 16.5h.01"/>',
         "finger": '<path d="M8 20c1.5-2 2-4.5 2-8a2 2 0 0 1 4 0c0 3-.4 5.6-1.6 8M5.5 16.5c.8-1.6 1-3 1-4.5a5.5 5.5 0 0 1 11 0c0 1.4-.1 2.7-.3 4"/><path d="M4 4l16 16"/>'}
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

QA = "https://nilyazilim.com.tr/?q=a"
QB = "https://nilyazilim.com.tr/?q=b-yenilendi"

BASE = f"""
@font-face {{ font-family:"Brico"; src:url("file://{F}/Bricolage.ttf"); font-weight:200 800; font-stretch:75% 100%; }}
@font-face {{ font-family:"Plex"; src:url("file://{F}/PlexSans.ttf"); font-weight:100 700; font-stretch:85% 100%; }}
@font-face {{ font-family:"PlexMono"; src:url("file://{F}/PlexMono-SemiBold.ttf"); font-weight:600; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
html,body {{ background:{PAPER}; overflow:hidden; font-family:"Plex",sans-serif; color:{INK}; }}
.abs {{ position:absolute; }}
.hd {{ font-family:"Brico"; font-weight:800; font-stretch:75%; letter-spacing:-.012em; line-height:.92; white-space:nowrap; color:{INK}; }}
.paper {{ background:radial-gradient(rgba(15,23,42,.08) 1.3px, transparent 1.6px) 0 0/24px 24px, {PAPER}; }}
.stage {{ position:absolute; width:960px; height:800px; border-radius:48px; overflow:hidden; box-shadow:0 40px 80px rgba(15,23,42,.22); }}
.stage::before {{ content:""; position:absolute; inset:0; background:radial-gradient(rgba(255,255,255,.12) 1.3px, transparent 1.6px) 0 0/22px 22px; }}
.stage > * {{ position:absolute; }}
/* tablet */
.tb {{ background:#0B0B0F; border-radius:34px; padding:14px; box-shadow:0 40px 70px rgba(0,0,0,.5), inset 0 0 0 2px rgba(255,255,255,.12); }}
.tb-s {{ display:flex; width:100%; height:100%; border-radius:22px; overflow:hidden; }}
.tb-q {{ position:relative; flex:none; width:55%; background:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:12px; }}
.tb-q .cap {{ font-size:14px; font-weight:700; letter-spacing:.14em; color:{INK}; }}
.qw {{ position:relative; width:236px; height:236px; }} .qw > div {{ position:absolute; inset:0; }}
.tb-p {{ flex:1; background:linear-gradient(160deg,#1E293B,#0F172A); color:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }}
.tb-p .f {{ font-size:19px; font-weight:700; letter-spacing:.06em; }} .tb-p .l {{ font-size:14px; color:#9FB0C8; font-weight:600; margin-top:2px; }}
.tb-p .c {{ font-family:"PlexMono"; font-size:36px; margin-top:12px; }}
.tb-p .who {{ margin-top:14px; display:inline-flex; align-items:center; gap:7px; background:rgba(163,230,53,.16); color:{LIME}; border-radius:999px; padding:7px 13px; font-size:14px; font-weight:700; white-space:nowrap; }}
/* telefon */
.ph {{ width:400px; height:820px; border-radius:60px; background:#06080E; padding:13px; box-shadow:0 50px 90px rgba(0,0,0,.5), inset 0 0 0 2px rgba(255,255,255,.14); }}
.ph-s {{ position:relative; width:100%; height:100%; border-radius:48px; overflow:hidden; background:radial-gradient(420px 380px at 50% 38%, #2A3138, #0C0F13 70%); color:#fff; }}
.ph-n {{ position:absolute; top:25px; left:50%; transform:translateX(-50%); width:108px; height:30px; border-radius:15px; background:#06080E; z-index:5; }}
.vf {{ position:absolute; left:69px; top:150px; width:236px; height:236px; display:grid; place-items:center; }}
.vf i {{ position:absolute; width:44px; height:44px; border:6px solid {LIME}; }}
.vf .a {{ left:0; top:0; border-right:0; border-bottom:0; border-radius:14px 0 0 0; }} .vf .b {{ right:0; top:0; border-left:0; border-bottom:0; border-radius:0 14px 0 0; }}
.vf .c {{ left:0; bottom:0; border-right:0; border-top:0; border-radius:0 0 0 14px; }} .vf .d {{ right:0; bottom:0; border-left:0; border-top:0; border-radius:0 0 14px 0; }}
.laser {{ position:absolute; left:16px; right:16px; height:3px; background:{LIME}; box-shadow:0 0 18px 4px rgba(163,230,53,.7); border-radius:2px; }}
.toast {{ position:absolute; left:22px; right:22px; top:460px; background:#fff; color:{INK}; border-radius:22px; padding:18px; display:flex; gap:14px; align-items:center; box-shadow:0 18px 40px rgba(0,0,0,.45); }}
.toast .o {{ flex:none; width:54px; height:54px; border-radius:50%; background:#16A34A; display:grid; place-items:center; }}
.toast b {{ display:block; font-size:22px; line-height:1.2; }} .toast span {{ font-size:16px; color:#5B6770; font-weight:600; }}
.bdg {{ display:inline-flex; align-items:center; gap:12px; border-radius:999px; font-weight:700; white-space:nowrap; font-size:29px; padding:14px 26px 14px 18px; }}
/* beyaz panel */
.pn {{ background:#fff; color:{INK}; border-radius:28px; overflow:hidden; box-shadow:0 30px 60px rgba(0,0,0,.22); }}
.pn-h {{ display:flex; align-items:center; justify-content:space-between; height:84px; padding:0 28px; border-bottom:2px solid #EEF0F4; }}
.pn-h b {{ font-size:30px; font-weight:700; white-space:nowrap; }} .pn-h b span {{ font-weight:500; color:#64748B; font-size:24px; }}
.btn {{ background:{BLUE}; color:#fff; border-radius:12px; padding:10px 18px; font-size:21px; font-weight:700; white-space:nowrap; }}
.tr {{ display:grid; grid-template-columns:190px repeat(5,1fr) 104px 74px; align-items:center; padding:0 24px; height:74px; border-bottom:1px solid #EEF0F4; font-size:25px; }}
.tr.h {{ height:48px; font-size:15px; letter-spacing:.1em; font-weight:700; color:#64748B; background:#F8FAFC; }}
.tr.h span {{ text-align:center; }} .tr.h span:first-child {{ text-align:left; }}
.tr b {{ font-weight:700; white-space:nowrap; font-size:24px; }}
.cl {{ margin:0 4px; height:46px; border-radius:10px; display:grid; place-items:center; font-family:"PlexMono"; font-size:22px; background:#EFF4FF; color:{BLUE}; }}
.cl.i {{ background:#FEF3C7; color:#92400E; font-family:"Plex"; font-weight:700; }} .cl.r {{ background:#FEE2E2; color:#B91C1C; font-family:"Plex"; font-weight:700; }}
.tot {{ text-align:center; font-family:"PlexMono"; font-size:26px; color:{INK}; }} .tot.fm {{ color:{BLUE}; }}
.pf {{ display:flex; align-items:center; gap:12px; height:64px; padding:0 28px; background:#F8FAFC; font-size:22px; font-weight:700; color:#15803D; }}
.chp {{ display:inline-flex; align-items:center; gap:10px; border-radius:999px; font-weight:700; font-size:25px; padding:12px 22px 12px 16px; background:rgba(255,255,255,.16); border:2px solid rgba(255,255,255,.4); color:#fff; white-space:nowrap; }}
/* bildirim */
.nt {{ position:absolute; left:40px; right:40px; height:138px; background:#fff; border-radius:26px; display:flex; align-items:center; gap:22px; padding:0 28px 0 0; overflow:hidden; box-shadow:0 22px 46px rgba(80,20,0,.28); }}
.nt .bar {{ flex:none; width:14px; height:100%; }}
.nt .dt {{ flex:none; width:60px; height:60px; border-radius:18px; display:grid; place-items:center; }}
.nt b {{ display:block; font-size:30px; line-height:1.15; color:{INK}; white-space:nowrap; }} .nt span {{ display:block; font-size:22px; color:#64748B; font-weight:600; margin-top:4px; white-space:nowrap; }}
.nt .act {{ margin-left:auto; flex:none; border-radius:12px; padding:10px 16px; font-size:20px; font-weight:700; white-space:nowrap; }}
/* kapanış */
.kr {{ display:flex; align-items:center; gap:22px; height:80px; padding:0 30px; border-bottom:1px solid #EEF0F4; }}
.kr .n {{ flex:none; width:50px; height:50px; border-radius:50%; display:grid; place-items:center; font-family:"PlexMono"; font-size:22px; background:#F1F5F9; color:#64748B; position:relative; }}
.kr .n svg {{ position:absolute; }}
.kr b {{ font-size:28px; font-weight:600; white-space:nowrap; }}
.kr em {{ margin-left:auto; font-style:normal; font-size:20px; font-weight:700; color:#94A3B8; white-space:nowrap; }}
.ban {{ position:absolute; left:28px; right:28px; height:84px; border-radius:20px; background:#16A34A; color:#fff; display:flex; align-items:center; gap:16px; padding:0 26px; font-size:30px; font-weight:700; white-space:nowrap; }}
.ban .lk {{ margin-left:auto; display:inline-flex; align-items:center; gap:10px; font-size:22px; background:rgba(255,255,255,.18); padding:8px 14px; border-radius:12px; }}
/* arama */
.sb {{ display:flex; align-items:center; gap:16px; height:92px; margin:26px 26px 10px; padding:0 22px; border-radius:20px; border:3px solid {PURPLE}; box-shadow:0 0 0 7px rgba(109,40,217,.14); font-size:34px; font-weight:600; }}
.sb .kb {{ margin-left:auto; font-family:"PlexMono"; font-size:20px; color:#64748B; border:2px solid #CBD5E1; border-radius:10px; padding:5px 10px; }}
.caret {{ display:inline-block; width:3px; height:38px; background:{PURPLE}; vertical-align:-6px; margin-left:2px; }}
.rs {{ display:flex; align-items:center; gap:18px; height:84px; margin:0 26px; padding:0 18px; border-radius:16px; font-size:27px; }}
.rs .ri {{ flex:none; width:52px; height:52px; border-radius:14px; display:grid; place-items:center; background:#F1F5F9; }}
.rs b {{ font-weight:700; }} .rs span {{ color:#64748B; font-weight:500; }}
.rs.on {{ background:#F3E8FF; }}
.rip {{ position:absolute; width:90px; height:90px; border-radius:50%; border:5px solid {PURPLE}; }}
/* son kart */
.ck {{ display:flex; align-items:center; gap:22px; font-size:40px; font-weight:700; color:#fff; white-space:nowrap; }}
.ck i {{ flex:none; width:58px; height:58px; border-radius:50%; background:{LIME}; display:grid; place-items:center; }}
.cta {{ position:absolute; left:60px; right:60px; height:132px; border-radius:38px; background:{LIME}; color:{INK}; display:flex; align-items:center; justify-content:space-between; padding:0 24px 0 42px; }}
.cta .t {{ font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:64px; line-height:1; }}
.cta .s {{ font-size:24px; font-weight:700; margin-top:6px; white-space:nowrap; }}
.cta .go {{ width:88px; height:88px; border-radius:50%; background:{INK}; display:grid; place-items:center; }}
"""

# ------------------------------------------------------------------ bileşenler (sahne içerikleri, 960x800 sahne koordinatı)
def s_qr():
    tb = (f'<div id="tab" class="tb" style="left:46px;top:70px;width:600px;height:400px;transform:rotate(-3deg)"><div class="tb-s">'
          f'<div class="tb-q"><div class="qw"><div id="qa">{qr_svg(236, QA)}</div><div id="qb" style="opacity:0">{qr_svg(236, QB)}</div></div><div class="cap">GİRİŞ – ÇIKIŞ İÇİN OKUTUN</div></div>'
          f'<div class="tb-p"><img src="file://{LOGO_W}" style="width:58px;margin-bottom:8px"><div class="f">DEMO TEKSTİL</div><div class="l">Ana Kapı</div>'
          f'<div id="clk" class="c">08:02:37</div><div id="who" class="who" style="opacity:0">{ic("check", LIME, 18, 3.2)}Son okutan: Ayşe K.</div></div></div></div>')
    ph = (f'<div id="phw" style="left:612px;top:96px;zoom:.6"><div class="ph" style="transform:rotate(6deg)"><div class="ph-n"></div><div class="ph-s">'
          f'<div style="text-align:center;margin-top:84px;font-size:19px;font-weight:600;color:#DCE4DF">QR kodu çerçeveye getirin</div>'
          f'<div class="vf"><i class="a"></i><i class="b"></i><i class="c"></i><i class="d"></i>{qr_svg(180, QA)}<div id="las" class="laser" style="top:50%"></div></div>'
          f'<div id="tst" class="toast" style="opacity:0"><span class="o">{ic("check", "#fff", 30, 3.4)}</span><div><b>Giriş kaydedildi</b><span>08:02 · Ana Kapı</span></div></div>'
          f'</div></div></div>')
    bd = (f'<div style="left:44px;right:40px;top:560px;display:flex;flex-wrap:wrap;gap:16px">'
          f'<span id="bd1" class="bdg" style="background:{LIME};color:{INK}">{ic("shield", INK, 34, 2.4)}KVKK uyumlu</span>'
          f'<span id="bd2" class="bdg" style="background:rgba(255,255,255,.12);color:#fff;border:2px solid rgba(255,255,255,.3)">{ic("finger", LIME, 32, 2.2)}Biyometrik veri tutulmaz</span>'
          f'<span id="bd3" class="bdg" style="background:rgba(255,255,255,.12);color:#fff;border:2px solid rgba(255,255,255,.3)">{ic("server", LIME, 32, 2.2)}Veriler kendi sunucunuzda</span></div>')
    return tb + ph + bd

ROWS = [("Ayşe K.", ["8", "8", "8", "İ", "8"], 32, 0), ("Mehmet D.", ["8", "9", "8", "8", "10"], 40, 3), ("Fatma Ş.", ["8", "8", "R", "R", "8"], 24, 0),
        ("Hasan Ç.", ["8", "8", "8", "8", "8"], 40, 0), ("Zeynep A.", ["8", "8", "9", "8", "8"], 40, 1)]
def s_puantaj(final=False):
    hd = '<div class="tr h"><span>PERSONEL</span>' + "".join(f"<span>{d}</span>" for d in ["PZT", "SAL", "ÇAR", "PER", "CUM"]) + '<span>NORMAL</span><span>FM</span></div>'
    rows = ""
    for n, cs, nm, fm in ROWS:
        cells = "".join(f'<div class="cl pc{" i" if c == "İ" else " r" if c == "R" else ""}"{"" if final else " style=\"opacity:0\""}>{c}</div>' for c in cs)
        rows += (f'<div class="tr"><b>{n}</b>{cells}<div class="tot ct" data-v="{nm}">{nm if final else 0}</div>'
                 f'<div class="tot fm ct" data-v="{fm}">{fm if final else 0}</div></div>')
    pn = (f'<div id="ppn" class="pn" style="left:40px;top:44px;width:880px"><div class="pn-h"><b>Aylık Puantaj <span>· Kasım 2026</span></b><span class="btn">Hesapla</span></div>'
          f'{hd}{rows}<div id="pft" class="pf"{"" if final else " style=\"opacity:0\""}>{ic("check", "#15803D", 28, 3)}Hesaplandı: normal saat, fazla mesai, izin ve rapor</div></div>')
    ch = "".join(f'<span class="chp pch"{"" if final else " style=\"opacity:0\""}>{ic("check", "#fff", 24, 3)}{t}</span>' for t in ["Vardiya", "Gece vardiyası", "Tolerans", "Fazla mesai", "Tatiller"])
    return pn + f'<div style="left:40px;right:30px;top:640px;display:flex;flex-wrap:wrap;gap:12px">{ch}</div>'

NOTES = [("#DC2626", "#FEE2E2", "Ayşe K. 2 gündür gelmiyor", "Devamsızlık · bugün", "Tutanak hazır", "#FEE2E2", "#B91C1C"),
         ("#D97706", "#FEF3C7", "Mehmet D. deneme süresi bitiyor", "5 gün kaldı", "Hatırlat", "#FEF3C7", "#92400E"),
         ("#2563EB", "#DBEAFE", "Hasan Ç. fazla mesai sınırında", "Yıllık 262 / 270 saat", "Görüntüle", "#DBEAFE", "#1D4ED8")]
def s_uyari(final=False):
    bell = (f'<div id="bel" style="left:44px;top:46px;display:flex;align-items:center;gap:22px">'
            f'<div style="position:relative;width:118px;height:118px;border-radius:34px;background:rgba(255,255,255,.18);display:grid;place-items:center">{ic("bell", "#fff", 78, 2)}'
            f'<span id="bnum" style="position:absolute;right:-10px;top:-10px;width:50px;height:50px;border-radius:50%;background:#DC2626;color:#fff;display:grid;place-items:center;font:800 28px Brico;box-shadow:0 0 0 5px {ORANGE}">{3 if final else 0}</span></div>'
            f'<div style="color:#fff"><div style="font:800 54px/1 Brico;font-stretch:75%">Uyarı ekranı</div><div style="font-size:24px;font-weight:600;opacity:.9;margin-top:6px">Kırmızı acil · sarı dikkat · mavi bilgi</div></div></div>')
    cards = ""
    for i, (bc, dc, a, b, act, ab, af) in enumerate(NOTES):
        cards += (f'<div id="nt{i}" class="nt" style="top:{232 + i * 160}px{"" if final else ";opacity:0"}"><span class="bar" style="background:{bc}"></span>'
                  f'<span class="dt" style="background:{dc}">{ic("bell", bc, 32, 2.4)}</span><div><b>{a}</b><span>{b}</span></div>'
                  f'<span class="act" style="background:{ab};color:{af}">{act}</span></div>')
    return bell + cards

STEPS = ["Eksik hareketler", "Vardiya kontrolü", "Hesaplanmamış günler", "Kontrol raporu", "Dönemi kilitle", "Bordroya aktar"]
def s_kapanis(final=False):
    rows = ""
    for i, s in enumerate(STEPS):
        rows += (f'<div class="kr"><span class="n" id="kn{i}"{" style=\"background:#16A34A;color:#fff\"" if final else ""}>'
                 f'<span class="kt"{" style=\"opacity:0\"" if final else ""}>{i+1}</span><span class="kc" style="position:absolute;inset:0;display:grid;place-items:center;opacity:{1 if final else 0}">{ic("check", "#fff", 28, 3.4)}</span></span>'
                 f'<b>{s}</b><em id="ke{i}"{" style=\"color:#16A34A\"" if final else ""}>{"Tamam" if final else "Bekliyor"}</em></div>')
    ring = (f'<div style="position:absolute;right:30px;top:120px;width:190px;height:190px">'
            f'<svg viewBox="0 0 100 100" width="190" height="190"><circle cx="50" cy="50" r="42" fill="none" stroke="#E2E8F0" stroke-width="10"/>'
            f'<circle id="krg" cx="50" cy="50" r="42" fill="none" stroke="#16A34A" stroke-width="10" stroke-linecap="round" stroke-dasharray="{263.9 if final else 0} 264" transform="rotate(-90 50 50)"/></svg>'
            f'<div id="kpc" style="position:absolute;inset:0;display:grid;place-items:center;font:800 46px Brico;font-stretch:80%;color:{INK}">{"6/6" if final else "0/6"}</div></div>')
    pn = (f'<div class="pn" style="left:40px;top:40px;width:880px;height:720px"><div class="pn-h"><b>Ay Sonu Kapanışı <span>· Kasım 2026</span></b></div>'
          f'<div style="width:620px">{rows}</div>{ring}'
          f'<div id="kban" class="ban" style="top:610px{"" if final else ";opacity:0"}">{ic("check", "#fff", 34, 3.2)}Kasım 2026 tamam<span class="lk">{ic("lock", "#fff", 24, 2.4)}Dönem kilitlendi</span></div></div>')
    return pn

RES = [("user", "Personel kartı"), ("table", "Aylık puantaj"), ("cal", "İzin geçmişi"), ("box", "Zimmetler")]
def s_kolay(final=False):
    rs = "".join(f'<div class="rs{" on" if (final and i == 0) else ""}" id="rs{i}"{"" if final else " style=\"opacity:0\""}><span class="ri">{ic(n, PURPLE, 28, 2.4)}</span><b>Ayşe Kaya</b><span>· {t}</span></div>' for i, (n, t) in enumerate(RES))
    win = (f'<div class="pn" style="left:40px;top:50px;width:880px;height:520px"><div class="sb">{ic("search", PURPLE, 38, 2.6)}<span id="typ">{"Ayşe Kaya" if final else ""}</span><span class="caret" id="car"></span><span class="kb">Ctrl + K</span></div>'
           f'{rs}</div>')
    cur = ('<svg id="cur" class="abs" style="left:700px;top:520px" width="56" height="56" viewBox="0 0 24 24"><path d="M5 3l14 8-6.2 1.6L10 19z" fill="#fff" stroke="#0F172A" stroke-width="1.5" stroke-linejoin="round"/></svg>'
           f'<div id="rip" class="rip" style="left:180px;top:148px;opacity:0"></div>')
    ch = (f'<div style="left:40px;right:30px;top:620px;display:flex;flex-wrap:wrap;gap:12px">'
          + "".join(f'<span class="chp kch"{"" if final else " style=\"opacity:0\""}>{ic("check", "#fff", 24, 3)}{t}</span>' for t in ["Her ekrana yazarak ulaşın", "Sade, Türkçe ekranlar"]) + '</div>')
    return win + cur + ch

SCN = [  # id, renk, başlangıç, bitiş, etiket, başlık1, başlık2, alt yazı, içerik
    ("s1", INK, 2.5, 5.6, "1 / 5 · QR KOD EKRANI", "QR ile giriş-çıkış,", "KVKK uyumlu.", "Kapıdaki ekranı okutun, giriş-çıkış kaydedilsin.", s_qr),
    ("s2", BLUE, 5.6, 8.7, "2 / 5 · PUANTAJ HESAPLAMA", "Puantaj kendiliğinden", "hesaplanır.", "Hareketlerden normal saat, fazla mesai ve izin çıkar.", s_puantaj),
    ("s3", ORANGE, 8.7, 11.8, "3 / 5 · UYARI EKRANI", "Gözden kaçan", "hiçbir şey kalmaz.", "Devamsızlık, deneme süresi, fazla mesai sınırı…", s_uyari),
    ("s4", GREEN, 11.8, 15.3, "4 / 5 · AY SONU KAPANIŞ KONTROLÜ", "Ay sonu 6 adımda", "kapanır.", "Hepsi yeşilse ay tamam; kapanan ay kilitlenir.", s_kapanis),
    ("s5", PURPLE, 15.3, 99, "5 / 5 · KOLAY KULLANIM", "Ne ararsanız", "bir yazışta önünüzde.", "Ctrl + K: her ekrana ve her kişiye yazarak ulaşın.", s_kolay),
]
END_T = 18.1

def video_html():
    hook = (f'<div id="hook" class="abs" style="left:0;top:0;width:1080px;height:1920px">'
            f'<div id="h1" class="abs hd" style="left:60px;top:600px;font-size:120px">PDKS programı</div>'
            f'<div id="h2" class="abs hd" style="left:60px;top:716px;font-size:120px">seçerken</div>'
            f'<div id="h3" class="abs hd" style="left:60px;top:860px;font-size:120px;display:flex;align-items:center;gap:26px">bu'
            f'<span id="h5" style="display:inline-grid;place-items:center;width:168px;height:168px;border-radius:50%;background:{INK};color:{LIME};font-size:128px;line-height:1">5</span>şeye bakın.</div>'
            f'<div class="abs" style="left:64px;top:1110px;display:flex;gap:18px">'
            + "".join(f'<span class="hdot" style="width:84px;height:20px;border-radius:10px;background:{c};opacity:0"></span>' for c in [INK, BLUE, ORANGE, GREEN, PURPLE])
            + '</div></div>')
    scs = ""
    for sid, col, a, b, k, t1, t2, cap, fn in SCN:
        scs += (f'<div id="{sid}" class="abs" style="left:0;top:0;width:1080px;height:1920px;visibility:hidden">'
                f'<div class="abs" style="left:60px;top:328px;display:inline-flex;align-items:center;border-radius:999px;background:{col};color:#fff;font-size:22px;font-weight:700;letter-spacing:.12em;padding:12px 24px;white-space:nowrap">{k}</div>'
                f'<div class="abs hd" style="left:58px;top:404px;font-size:104px"><div>{t1}</div><div style="color:{col if col != INK else GREEN}">{t2}</div></div>'
                f'<div class="stage" style="left:60px;top:636px;background:{col}">{fn()}</div>'
                f'<div class="abs" style="left:62px;top:1470px;width:960px;font-size:32px;font-weight:600;color:#475569;line-height:1.3">{cap}</div></div>')
    checks = "".join(f'<div class="ck abs" id="ek{i}" style="left:64px;top:{780 + i * 92}px;opacity:0"><i>{ic("check", INK, 34, 3.4)}</i>{t}</div>'
                     for i, t in enumerate(["QR kod ekranı · KVKK uyumlu", "Puantaj hesaplama", "Uyarı ekranı", "Ay sonu kapanış kontrolü", "Kolay kullanım"]))
    end = (f'<div id="end" class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{INK};clip-path:inset(100% 0 0 0)">'
           f'<div class="abs" style="inset:0;background:radial-gradient(900px 700px at 100% 0%, rgba(163,230,53,.20), transparent 60%),radial-gradient(rgba(255,255,255,.07) 1.3px, transparent 1.6px) 0 0/24px 24px"></div>'
           f'<div id="e0" class="abs" style="left:64px;top:240px;opacity:0"><img src="file://{LOGO_W}" style="width:150px"></div>'
           f'<div id="e1" class="abs hd" style="left:60px;top:470px;font-size:124px;color:#fff;opacity:0">nilSOFT PDKS’de</div>'
           f'<div id="e2" class="abs hd" style="left:60px;top:590px;font-size:124px;color:{LIME};opacity:0">beşi de var.</div>{checks}'
           f'<div id="ecta" class="cta" style="top:1290px;opacity:0"><div><div class="t">Ücretsiz demo</div><div class="s">Kendi verinizle canlı gösterim · 0 541 796 58 10</div></div>'
           f'<div id="ego" class="go">{ic("arrow", LIME, 44, 2.6)}</div></div>'
           f'<div id="eurl" class="abs" style="left:64px;top:1462px;font-size:40px;font-weight:700;color:#fff;opacity:0">nilyazilim.com.tr</div></div>')
    logo = f'<div id="lg" class="abs" style="left:60px;top:200px"><img src="file://{LOGO_N}" style="width:112px;display:block"></div>'
    js = JS.replace("__SCN__", str([[s[0], s[2], s[3]] for s in SCN])).replace("__END__", str(END_T))
    return (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{BASE}</style></head><body>'
            f'<div id="cv" class="paper" style="position:relative;width:1080px;height:1920px;overflow:hidden">{hook}{scs}{logo}{end}</div><script>{js}</script></body></html>')

JS = r"""
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), P=(t,a,b)=>C((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eb=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id), $$=s=>[...document.querySelectorAll(s)];
const SCN=__SCN__, END=__END__;
function pop(e,t,a,dur=.32,from=.6,dy=30){const p=P(t,a,a+dur);e.style.opacity=C(p*3);e.style.transform=`translateY(${(1-eo(p))*dy}px) scale(${from+(1-from)*eb(p)})`;}
function rise(e,t,a,dur=.45,dy=70){const p=eo(P(t,a,a+dur));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*dy}px)`;}
function pad(n){return String(n).padStart(2,'0')}
function render(t){
  // açılış
  const ho=eio(P(t,2.15,2.5)); $('hook').style.transform=`translateX(${-1080*ho}px)`; $('hook').style.visibility=t>2.55?'hidden':'visible';
  rise($('h1'),t,.05,.45,90); rise($('h2'),t,.25,.45,90); rise($('h3'),t,.5,.45,90); pop($('h5'),t,.75,.4,.3,0);
  $$('.hdot').forEach((d,i)=>pop(d,t,1.05+i*.12,.3,.3,0));
  // sahne kaydırma
  SCN.forEach(([id,a,b])=>{const e=$(id);const pin=eio(P(t,a-.35,a)),pout=eio(P(t,b-.35,b));
    e.style.transform=`translateX(${(1-pin)*1080-pout*1080}px)`; e.style.visibility=(t<a-.36||t>b+.02)?'hidden':'visible';});
  // S1 QR
  let a=SCN[0][1];
  rise($('tab'),t,a,.5,140); const pw=eo(P(t,a+.25,a+.7)); $('phw').style.opacity=pw; $('phw').style.transform=`translateX(${(1-pw)*420}px)`;
  $('las').style.top=(50+42*Math.sin((t-a)*5.5))+'%';
  pop($('tst'),t,a+1.25,.32,.7,20); pop($('who'),t,a+1.4,.3,.7,8);
  [1,2,3].forEach(i=>pop($('bd'+i),t,a+1.55+i*.16,.32,.6,20));
  const S=a+2.3, f=P(t,S,S+.3); if(f<.5){$('qa').style.opacity=1;$('qa').style.transform=`scaleX(${1-2*f})`;$('qb').style.opacity=0;}
  else{$('qa').style.opacity=0;$('qb').style.opacity=1;$('qb').style.transform=`scaleX(${2*f-1})`;}
  const sec=8*3600+2*60+37+Math.max(0,Math.floor(t-a)); $('clk').textContent=`${pad(Math.floor(sec/3600))}:${pad(Math.floor(sec/60)%60)}:${pad(sec%60)}`;
  // S2 puantaj
  a=SCN[1][1]; rise($('ppn'),t,a,.45,120);
  $$('.pc').forEach((c,i)=>{const p=P(t,a+.45+i*.045,a+.6+i*.045);c.style.opacity=p;c.style.transform=`scale(${.6+.4*eb(p)})`;});
  $$('.ct').forEach(c=>{const v=+c.dataset.v;c.textContent=Math.round(v*eo(P(t,a+.6,a+1.75)));});
  pop($('pft'),t,a+1.85,.3,.9,10); $$('.pch').forEach((c,i)=>pop(c,t,a+2.0+i*.09,.28,.6,16));
  // S3 uyarı
  a=SCN[2][1]; pop($('bel'),t,a+.05,.35,.7,30);
  const sh=t>a+.35?Math.sin((t-a)*34)*16*(1-P(t,a+.35,a+1.1)):0; $('bel').firstElementChild.style.transform=`rotate(${sh}deg)`;
  let n=0; [0,1,2].forEach(i=>{const s0=a+.5+i*.38;const p=eo(P(t,s0,s0+.4));const e=$('nt'+i);e.style.opacity=C(p*2);e.style.transform=`translateY(${-70*(1-p)}px)`; if(t>=s0) n++;});
  $('bnum').textContent=n; $('bnum').style.transform=`scale(${n?1+.25*(1-P(t,a+.5+(n-1)*.38,a+.75+(n-1)*.38)):0})`;
  // S4 kapanış
  a=SCN[3][1]; let k=0;
  [0,1,2,3,4,5].forEach(i=>{const s0=a+.5+i*.3;const on=t>=s0;const p=P(t,s0,s0+.2); if(on)k++;
    const nn=$('kn'+i); nn.style.background=on?'#16A34A':'#F1F5F9'; nn.style.color=on?'#fff':'#64748B'; nn.style.transform=`scale(${on?1+.25*(1-p):1})`;
    nn.querySelector('.kt').style.opacity=on?0:1; nn.querySelector('.kc').style.opacity=on?1:0;
    const e=$('ke'+i); e.textContent=on?'Tamam':'Bekliyor'; e.style.color=on?'#16A34A':'#94A3B8';});
  const kf=C((t-(a+.5))/(6*.3)); $('krg').setAttribute('stroke-dasharray',`${(263.9*Math.min(1,eo(kf))).toFixed(1)} 264`); $('kpc').textContent=`${k}/6`;
  pop($('kban'),t,a+2.45,.4,.7,20);
  // S5 kolay
  a=SCN[4][1]; const txt='Ayşe Kaya'; const nc=Math.max(0,Math.min(txt.length,Math.floor((t-(a+.4))/.07)+1)); $('typ').textContent=t<a+.4?'':txt.slice(0,nc);
  $('car').style.opacity=(Math.floor(t*3)%2)?1:.15;
  [0,1,2,3].forEach(i=>pop($('rs'+i),t,a+1.1+i*.07,.25,.9,12));
  const cm=eio(P(t,a+1.35,a+1.85)); $('cur').style.left=(700+(205-700)*cm)+'px'; $('cur').style.top=(520+(165-520)*cm)+'px';
  const cl=P(t,a+1.9,a+2.4); $('rip').style.opacity=t>=a+1.9?(1-cl):0; $('rip').style.transform=`scale(${.3+1.4*cl})`;
  $('rs0').classList.toggle('on',t>=a+1.9); $$('.kch').forEach((c,i)=>pop(c,t,a+2.0+i*.12,.28,.6,16));
  // son kart
  const w=eio(P(t,END-.35,END+.1)); $('end').style.clipPath=`inset(${(100*(1-w)).toFixed(2)}% 0 0 0)`; $('lg').style.opacity=1-P(t,END-.3,END-.1);
  rise($('e0'),t,END+.15,.4,30); rise($('e1'),t,END+.3,.5,100); rise($('e2'),t,END+.5,.5,100);
  [0,1,2,3,4].forEach(i=>pop($('ek'+i),t,END+.85+i*.14,.3,.7,20));
  pop($('ecta'),t,END+1.65,.4,.85,40); rise($('eurl'),t,END+1.9,.4,30);
  const pu=t>END+2.2?1+.08*Math.sin((t-END-2.2)*6.2):1; $('ego').style.transform=`scale(${pu})`;
}
"""

def synth(path):
    sr = 44100; n = int(DUR * sr); a = np.zeros(n); rng = np.random.default_rng(11)
    def add(t0, s):
        i = int(t0 * sr); j = min(n, i + len(s)); a[i:j] += s[:j - i]
    def tone(f, dur, dec, amp, f2=None):
        tt = np.arange(int(dur * sr)) / sr; fr = np.full_like(tt, f) if f2 is None else f + (f2 - f) * tt / dur
        return amp * np.sin(2 * np.pi * np.cumsum(fr) / sr) * np.exp(-dec * tt) * np.minimum(1, tt * 400)
    def whoosh(dur, amp, sm=14):
        k = int(dur * sr); x = np.convolve(rng.standard_normal(k), np.ones(sm) / sm, mode="same")
        return amp * x * np.sin(np.pi * np.arange(k) / k) ** 2
    pop = lambda f, amp=.26: tone(f, .16, 26, amp, f * .82)
    for i, ts in enumerate((.05, .25, .5)): add(ts, pop(520 + 90 * i, .22))
    add(.75, tone(330, .5, 6, .3, 495))
    for i in range(5): add(1.05 + i * .12, pop(700 + 80 * i, .14))
    for s in SCN: add(s[2] - .38, whoosh(.5, .42, 16))
    add(END_T - .4, whoosh(.6, .45, 20))
    a1 = SCN[0][2]; add(a1 + 1.25, tone(880, .25, 14, .2) + tone(1320, .25, 16, .12)); add(a1 + 2.3, pop(1100, .14))
    a2 = SCN[1][2]
    for i in range(0, 25, 2): add(a2 + .45 + i * .045, tone(2200, .025, 140, .06))
    add(a2 + 1.85, tone(660, .4, 8, .16) + tone(990, .4, 8, .1))
    a3 = SCN[2][2]; add(a3 + .35, tone(1250, 1.1, 3.5, .18) + tone(1870, 1.1, 4.5, .09))
    for i in range(3): add(a3 + .5 + i * .38, pop(620 - 60 * i, .2))
    a4 = SCN[3][2]
    for i in range(6): add(a4 + .5 + i * .3, tone(520 * (2 ** (i / 12 * 2)), .14, 20, .18))
    add(a4 + 2.45, tone(523, .9, 3.5, .17) + tone(659, .9, 3.5, .14) + tone(784, .9, 3.5, .12))
    a5 = SCN[4][2]
    for i in range(9): add(a5 + .4 + i * .07, tone(3000 + 300 * (i % 3), .02, 180, .05))
    add(a5 + 1.9, tone(1400, .05, 80, .2))
    add(END_T + .3, tone(220, .6, 5, .26, 330)); add(END_T + 1.65, tone(660, 1.0, 3.5, .18) + tone(990, 1.0, 3.5, .12) + tone(1320, 1.0, 4, .06))
    for i in range(5): add(END_T + .85 + i * .14, pop(760 + 70 * i, .14))
    a = a / max(1e-9, np.abs(a).max()) * .85
    pcm = (np.convolve(a, np.ones(3) / 3, mode="same") * 32767).astype(np.int16)
    with wave.open(path, "wb") as wv:
        wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes(pcm.tobytes())

# ------------------------------------------------------------------ sabit görseller
def feat_row(icon, col, t, s, w=430, h=106):
    return (f'<div style="display:flex;align-items:center;gap:18px;width:{w}px;height:{h}px;background:#fff;border-radius:24px;padding:0 18px;box-shadow:0 12px 26px rgba(15,23,42,.08)">'
            f'<span style="flex:none;width:70px;height:70px;border-radius:20px;background:{col};display:grid;place-items:center">{ic(icon, "#fff", 40, 2.3)}</span>'
            f'<div><div style="font-size:29px;font-weight:700;color:{INK};white-space:nowrap">{t}</div><div style="font-size:20px;font-weight:600;color:#64748B;white-space:nowrap;margin-top:2px">{s}</div></div></div>')

def strip_html(w, scale=1.0):
    ks = "".join(f'<span style="display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.18);border-radius:999px;padding:8px 14px 8px 8px;font-size:{round(21*scale)}px;font-weight:700;color:#fff;white-space:nowrap">'
                 f'<i style="width:{round(30*scale)}px;height:{round(30*scale)}px;border-radius:50%;background:#fff;display:grid;place-items:center">{ic("check", GREEN, round(20*scale), 3.4)}</i>{s}</span>' for s in STEPS)
    return (f'<div style="width:{w}px;border-radius:32px;background:{GREEN};padding:{round(24*scale)}px {round(28*scale)}px;box-shadow:0 20px 40px rgba(21,128,61,.25)">'
            f'<div style="display:flex;align-items:center;justify-content:space-between;color:#fff"><div style="font:800 {round(46*scale)}px/1 Brico;font-stretch:78%">Ay sonu kapanış kontrolü</div>'
            f'<span style="display:inline-flex;align-items:center;gap:8px;font-size:{round(21*scale)}px;font-weight:700;background:rgba(255,255,255,.18);padding:8px 14px;border-radius:12px;white-space:nowrap">{ic("lock", "#fff", 22, 2.4)}Kasım 2026 tamam</span></div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:{round(18*scale)}px">{ks}</div></div>')

def cta_static(top, h=118):
    return (f'<div class="cta" style="top:{top}px;height:{h}px;background:{INK};color:#fff"><div><div class="t" style="color:{LIME};font-size:58px">Ücretsiz demo</div>'
            f'<div class="s" style="font-size:22px">Kendi verinizle canlı gösterim · 0 541 796 58 10</div></div>'
            f'<div class="go" style="background:{LIME};width:80px;height:80px">{ic("arrow", INK, 40, 2.6)}</div></div>')

def static_post():
    hero = f'<div class="stage" style="left:0;top:0;background:{INK}">{s_qr()}</div>'
    rows = [feat_row("table", BLUE, "Puantaj hesaplama", "Normal saat, FM, izin otomatik"),
            feat_row("bell", ORANGE, "Uyarı ekranı", "Gözden kaçan kalmaz"),
            feat_row("lock", GREEN, "Ay sonu kapanış", "6 adımda kontrol ve kilit"),
            feat_row("search", PURPLE, "Kolay kullanım", "Ctrl + K ile her şeye ulaşın")]
    b = (f'<div class="abs" style="left:60px;top:56px"><img src="file://{LOGO_N}" style="width:118px"></div>'
         f'<div class="abs" style="right:60px;top:72px;border-radius:999px;background:{INK};color:#fff;font-size:18px;font-weight:700;letter-spacing:.12em;padding:11px 20px">PDKS · PUANTAJ · İK</div>'
         f'<div class="abs hd" style="left:58px;top:176px;font-size:100px"><div>QR ile giriş-çıkış,</div><div style="color:{GREEN}">KVKK uyumlu.</div></div>'
         f'<div class="abs" style="left:40px;top:410px;width:557px;height:464px;overflow:hidden;border-radius:30px"><div style="zoom:.58;position:relative;width:960px;height:800px">{hero}</div></div>'
         f'<div class="abs" style="left:614px;top:410px;display:flex;flex-direction:column;gap:13px">{"".join(rows)}</div>'
         f'<div class="abs" style="left:40px;top:906px">{strip_html(1000, .92)}</div>'
         + cta_static(1146, 104))
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{BASE}#tst,#who{{opacity:1 !important}}</style></head><body><div class="paper" style="position:relative;width:1080px;height:1350px;overflow:hidden">{b}</div></body></html>'

def static_story():
    hero = f'<div class="stage" style="left:0;top:0;background:{INK}">{s_qr()}</div>'
    tiles = [("table", BLUE, "Puantaj hesaplama", "Normal saat, FM, izin"), ("bell", ORANGE, "Uyarı ekranı", "Gözden kaçan kalmaz"),
             ("lock", GREEN, "Ay sonu kapanış", "6 adımda kontrol, kilit"), ("search", PURPLE, "Kolay kullanım", "Ctrl + K ile her şey")]
    tl = "".join(f'<div style="width:472px;height:148px;border-radius:30px;background:{c};padding:22px 24px;display:flex;gap:18px;align-items:center;color:#fff">'
                 f'<span style="flex:none;width:76px;height:76px;border-radius:22px;background:rgba(255,255,255,.18);display:grid;place-items:center">{ic(i, "#fff", 44, 2.3)}</span>'
                 f'<div><div style="font-size:31px;font-weight:700;white-space:nowrap">{t}</div><div style="font-size:21px;font-weight:600;opacity:.9;white-space:nowrap;margin-top:3px">{s}</div></div></div>'
                 for i, c, t, s in tiles)
    b = (f'<div class="abs" style="left:60px;top:200px"><img src="file://{LOGO_N}" style="width:124px"></div>'
         f'<div class="abs" style="right:60px;top:214px;border-radius:999px;background:{INK};color:#fff;font-size:19px;font-weight:700;letter-spacing:.12em;padding:11px 20px">PDKS · PUANTAJ · İK</div>'
         f'<div class="abs hd" style="left:58px;top:330px;font-size:112px"><div>QR ile giriş-çıkış,</div><div style="color:{GREEN}">KVKK uyumlu.</div></div>'
         f'<div class="abs" style="left:60px;top:560px;width:960px;height:800px;overflow:hidden;border-radius:48px;zoom:.84;left:91px;top:672px">{hero}</div>'
         f'<div class="abs" style="left:56px;top:1252px;display:grid;grid-template-columns:472px 472px;gap:24px 24px">{tl}</div>'
         + cta_static(1600, 0).replace('height:0px', 'height:0px;display:none'))
    return b

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "kare"
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        if mode == "sabit":
            for name, html, hh in (("sabit_gonderi", static_post(), 1350), ("sabit_hikaye", static_story_html(), 1920)):
                hp = os.path.join(D, name + ".html"); open(hp, "w", encoding="utf-8").write(html)
                pg.set_viewport_size({"width": 1080, "height": hh}); pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
                pg.screenshot(path=os.path.join(D, name + ".png"), clip={"x": 0, "y": 0, "width": 1080, "height": hh})
            br.close(); return
        hp = os.path.join(D, "video.html"); open(hp, "w", encoding="utf-8").write(video_html())
        pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        if mode == "kare":
            for ts in sys.argv[2:]:
                pg.evaluate(f"render({float(ts)})"); pg.screenshot(path=os.path.join(D, f"kare_{ts}.jpg"), type="jpeg", quality=92)
            br.close(); return
        tmp = os.path.join(D, "_v.tmp.mp4"); vid = os.path.join(D, "_v.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        for i in range(int(DUR * FPS)):
            pg.evaluate(f"render({i / FPS})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); rc = ff.wait(); br.close()
        if rc != 0: sys.exit("ffmpeg hata " + str(rc))
        os.replace(tmp, vid)
    wav = os.path.join(D, "_ses.wav"); synth(wav)
    out = os.path.join(D, "reklam_5_sey.tmp.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    os.replace(out, os.path.join(D, "reklam_5_sey.mp4"))

def static_story_html():
    hero = f'<div class="stage" style="left:0;top:0;background:{INK}">{s_qr()}</div>'
    tiles = [("table", BLUE, "Puantaj hesaplama", "Normal saat, FM, izin"), ("bell", ORANGE, "Uyarı ekranı", "Gözden kaçan kalmaz"),
             ("lock", GREEN, "Ay sonu kapanış", "6 adımda kontrol, kilit"), ("search", PURPLE, "Kolay kullanım", "Ctrl + K ile her şey")]
    tl = "".join(f'<div style="height:150px;border-radius:30px;background:{c};padding:0 22px;display:flex;gap:16px;align-items:center;color:#fff">'
                 f'<span style="flex:none;width:74px;height:74px;border-radius:22px;background:rgba(255,255,255,.18);display:grid;place-items:center">{ic(i, "#fff", 42, 2.3)}</span>'
                 f'<div><div style="font-size:29px;font-weight:700;white-space:nowrap">{t}</div><div style="font-size:20px;font-weight:600;opacity:.9;white-space:nowrap;margin-top:3px">{s}</div></div></div>'
                 for i, c, t, s in tiles)
    b = (f'<div class="abs" style="left:60px;top:200px"><img src="file://{LOGO_N}" style="width:124px"></div>'
         f'<div class="abs" style="right:60px;top:214px;border-radius:999px;background:{INK};color:#fff;font-size:19px;font-weight:700;letter-spacing:.12em;padding:11px 20px">PDKS · PUANTAJ · İK</div>'
         f'<div class="abs hd" style="left:58px;top:318px;font-size:112px"><div>QR ile giriş-çıkış,</div><div style="color:{GREEN}">KVKK uyumlu.</div></div>'
         f'<div class="abs" style="left:204px;top:566px;width:672px;height:560px;overflow:hidden;border-radius:34px"><div style="zoom:.7;position:relative;width:960px;height:800px">{hero}</div></div>'
         f'<div class="abs" style="left:60px;right:60px;top:1146px;display:grid;grid-template-columns:1fr 1fr;gap:18px">{tl}</div>'
         + cta_static(1488, 118))
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{BASE}#tst,#who{{opacity:1 !important}}</style></head><body><div class="paper" style="position:relative;width:1080px;height:1920px;overflow:hidden">{b}</div></body></html>'

if __name__ == "__main__":
    main()
