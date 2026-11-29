# -*- coding: utf-8 -*-
"""nilSOFT PDKS — sponsorlu reklam konseptleri (dert sorusuyla açılan, tek mesajlı).
Her konsept 1080x1920 çizilir; önemli içerik y=341..1590 arasında tutulur, böylece 4:5 gönderi sürümü
aynı görselin (0,285)-(1080,1635) kırpımıdır.  Çalıştır: python3 reklam2.py [a1 a2 ...]"""
import os, sys, importlib.util
from PIL import Image
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "out"); os.makedirs(OUT, exist_ok=True)
S5 = os.path.join(D, "..", "ig5")
_sp = importlib.util.spec_from_file_location("seri", os.path.join(S5, "seri.py")); seri = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(seri)
CHECK, ARROW, ICON, SPARK, qr_svg, phone, page, logo = seri.CHECK, seri.ARROW, seri.ICON, seri.SPARK, seri.qr_svg, seri.phone, seri.page, seri.logo
IMG = S5
Y0 = 341

ADS = """
@font-face { font-family:"Caveat"; src:url("file:///tmp/fonts2/Caveat.ttf"); font-weight:400 700; }
.hook { position:absolute; left:58px; font-family:"Brico"; font-weight:800; font-stretch:75%; letter-spacing:-.012em; line-height:.9; white-space:nowrap; }
.cta { top:1474px; }
.grain { position:absolute; left:0; top:0; width:1080px; height:1920px; mix-blend-mode:overlay; opacity:.22; pointer-events:none; }
.hw { font-family:"Caveat"; font-weight:700; white-space:nowrap; line-height:1; }
"""
GRAIN = ('<svg class="grain" aria-hidden="true"><filter id="nz"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>'
         '<feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#nz)"/></svg>')
def tag(txt, spark):
    return f'<div class="abs tag" style="left:60px;top:{Y0+14}px">{SPARK(spark)}{txt}</div>'
def cta(arrow, small="Kendi verinizle canlı gösterim · 0 541 796 58 10"):
    return (f'<div class="cta"><div><div class="t">Ücretsiz demo</div><div class="s">{small}</div></div><div class="go">{ARROW(arrow)}</div></div>')
def ad(css, body):
    return page(ADS + css, body + GRAIN)

# ===================================================================== A1 — "QR'ın fotoğrafını atsana" (Dinamik QR)
def a1():
    css = """
.cv { color:#fff; background:
  radial-gradient(900px 760px at -5% 30%, rgba(34,197,94,.28), transparent 60%),
  radial-gradient(900px 760px at 105% 72%, rgba(239,68,68,.26), transparent 60%),
  linear-gradient(180deg,#12161B,#07090B); }
.tag { background:rgba(255,255,255,.08); border:2px solid rgba(255,255,255,.35); color:#fff; }
.bb { position:absolute; border-radius:38px; padding:22px 32px 16px; font-size:41px; line-height:1.2; font-weight:600; box-shadow:0 26px 54px rgba(0,0,0,.5); white-space:nowrap; }
.bb small { display:block; text-align:right; font-size:20px; font-weight:600; opacity:.55; margin-top:4px; }
.bb.in { left:58px; background:#fff; color:#12161B; border-bottom-left-radius:8px; }
.bb.out { right:58px; background:#1FA855; color:#fff; border-bottom-right-radius:8px; display:flex; align-items:center; gap:24px; padding:20px 30px 20px 20px; }
.bb.out .q { flex:none; background:#fff; border-radius:18px; padding:9px; }
.tape { position:absolute; left:-140px; width:1380px; height:108px; background:#EF4444; display:flex; align-items:center; gap:36px; padding-left:36px; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:62px; letter-spacing:.03em; white-space:nowrap; box-shadow:0 24px 46px rgba(0,0,0,.5); }
.tape i { font-style:normal; opacity:.5; }
.g1 { color:#4ADE80; }
.sub { color:#C8D0D8; } .sub b { color:#fff; }
.cta { background:#4ADE80; color:#07090B; box-shadow:0 20px 50px rgba(74,222,128,.28); } .cta .go { background:#07090B; }
"""
    ticks = "".join(f'<line x1="50" y1="5" x2="50" y2="{11 if i % 5 else 15}" stroke="rgba(255,255,255,{.9 if i < 14 else .28})" stroke-width="{2.2 if i % 5 else 3.2}" stroke-linecap="round" transform="rotate({i*6} 50 50)"/>' for i in range(60))
    ring = (f'<svg viewBox="0 0 100 100" width="236" height="236" style="display:block">{ticks}<circle cx="50" cy="50" r="33" fill="#4ADE80"/>'
            '<text x="50" y="58" text-anchor="middle" font-family="Brico" font-weight="800" font-size="34" fill="#07090B">10</text>'
            '<text x="50" y="71" text-anchor="middle" font-family="Plex" font-weight="700" font-size="9" letter-spacing="1.4" fill="#07090B">SANİYE</text></svg>')
    dt = ('<svg viewBox="0 0 30 18" width="34" height="20" style="vertical-align:-3px;margin-left:8px"><path d="M2 10l5 5L17 4M12 14l1.5 1.5L24 4" fill="none" stroke="#BFF5D2" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    b = logo("white", top=Y0+2, w=140) + tag("TANIDIK GELDİ Mİ?", "#4ADE80")
    b += f'<div class="bb in" style="top:{Y0+140}px">Kapıdaki QR’ın fotoğrafını atsana<small>07:58</small></div>'
    b += f'<div class="bb in" style="top:{Y0+282}px">Bugün evden giriş yapacağım<small>07:58</small></div>'
    b += f'<div class="bb out" style="top:{Y0+428}px"><span class="q">{qr_svg(124)}</span><div>Al, gönderdim<small style="opacity:.8">07:59{dt}</small></div></div>'
    tp = "ARTIK İŞE YARAMAZ <i>✕</i> " * 4
    b += f'<div class="tape" style="top:{Y0+600}px;transform:rotate(-4.5deg)">{tp}</div>'
    b += f'<div class="hook" style="top:{Y0+762}px;font-size:128px"><div>Kod 10 saniyede</div><div class="g1">bir değişir.</div></div>'
    b += f'<div class="abs" style="left:790px;top:{Y0+758}px">{ring}</div>'
    b += f'<div class="abs sub" style="left:62px;top:{Y0+1010}px;width:940px;font-size:30px"><b>nilSOFT Dinamik QR:</b> kapıdaki ekranda kod sürekli yenilenir, gönderilen fotoğraf saniyeler içinde geçersiz kalır.</div>'
    b += cta("#4ADE80")
    return ad(css, b)

# ===================================================================== A2 — "Puantaj hâlâ Excel'de mi?" (önce / sonra)
def a2():
    css = """
.cv { color:#fff; background:linear-gradient(180deg,#1C2026,#14171B); }
.tag { background:rgba(255,255,255,.08); border:2px solid rgba(255,255,255,.35); color:#fff; }
.g1 { color:#FFE45C; }
.xl { position:absolute; background:#fff; color:#1B1F24; border-radius:14px; overflow:hidden; box-shadow:0 40px 80px rgba(0,0,0,.55); font-family:"Plex"; }
.xl .bar { background:#1D6F42; color:#fff; height:50px; display:flex; align-items:center; padding:0 18px; font-size:21px; font-weight:600; gap:12px; white-space:nowrap; }
.xl .bar i { width:15px; height:15px; border-radius:50%; background:rgba(255,255,255,.35); }
.xl table { border-collapse:collapse; width:100%; font-size:23px; }
.xl td { border:1px solid #D4D7DC; height:50px; padding:0 12px; white-space:nowrap; }
.xl tr.l td { background:#EEF0F2; color:#6A7078; font-size:16px; text-align:center; height:30px; font-weight:600; }
.xl td.n { background:#EEF0F2; color:#6A7078; font-size:16px; text-align:center; width:44px; padding:0; font-weight:600; }
.xl tr.h td { font-weight:700; background:#E7F3EC; }
.xl td.e { background:#FDE2E2; color:#C81E1E; font-weight:700; }
.xl td.y { background:#FFF3B0; }
.xl td.s { outline:3px solid #1D6F42; outline-offset:-3px; }
.xl .tab { background:#EEF0F2; height:44px; display:flex; align-items:flex-end; padding-left:60px; }
.xl .tab span { background:#fff; border:1px solid #D4D7DC; border-bottom:0; padding:7px 16px; font-size:18px; font-weight:600; color:#1D6F42; white-space:nowrap; }
.note { position:absolute; padding:20px 22px 24px; box-shadow:0 20px 34px rgba(0,0,0,.4); color:#2B2400; font-size:48px; }
.lbl { position:absolute; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:44px; letter-spacing:.06em; padding:8px 22px 10px; border-radius:14px; box-shadow:0 14px 28px rgba(0,0,0,.4); }
.after { position:absolute; left:0; right:0; top:1066px; bottom:0; background:
  radial-gradient(900px 600px at 100% 0%, rgba(255,255,255,.22), transparent 60%),
  linear-gradient(120deg,#2B55FF 0%,#6A2BFF 100%); clip-path:polygon(0 84px,100% 0,100% 100%,0 100%); }
.chk { background:rgba(255,255,255,.14); border:2px solid rgba(255,255,255,.4); font-size:24px; padding:12px 20px; }
.cta { background:#C6FF3D; color:#14171B; box-shadow:0 20px 50px rgba(0,0,40,.35); } .cta .go { background:#14171B; }
"""
    R = [("Ayşe K.", "8", "8", ("İ?", "y"), "8", "8", "4", ("#DEĞER!", "e")),
         ("Mehmet D.", "8", "8,5", "8", ("?", "y"), "8", "12", "44,5"),
         ("Fatma Ş.", "R", "R", "8", "8", "8", ("#BAŞV!", "e"), ("#BAŞV!", "e")),
         ("Hasan Ç.", "8", "8", "8", "8", ("7,5 ??", "y"), "2", ("=TOPLA(B5:G", "s")),
         ("Zeynep A.", "8", "—", "8", "8", "8", "0", ("#AD?", "e"))]
    tr = '<tr class="l"><td class="n"></td>' + "".join(f"<td>{c}</td>" for c in "ABCDEFGH") + "</tr>"
    tr += '<tr class="h"><td class="n">1</td>' + "".join(f"<td>{c}</td>" for c in ["Ad Soyad", "Pzt", "Sal", "Çar", "Per", "Cum", "FM", "Toplam"]) + "</tr>"
    for i, r in enumerate(R):
        tr += f'<tr><td class="n">{i+2}</td>' + "".join(f'<td class="{c[1]}">{c[0]}</td>' if isinstance(c, tuple) else f"<td>{c}</td>" for c in r) + "</tr>"
    xl = (f'<div class="xl" style="left:-30px;top:{Y0+420}px;width:1010px;transform:rotate(-3.2deg)"><div class="bar"><i></i><i></i><i></i>puantaj_kasim_SON_v7 (2).xlsx</div>'
          f'<table>{tr}</table><div class="tab"><span>Kasım SON</span></div></div>')
    b = logo("white", top=Y0+2, w=140) + tag("AY SONU YAKLAŞIYOR", "#FFE45C")
    b += f'<div class="hook" style="top:{Y0+118}px;font-size:150px"><div>Puantaj hâlâ</div><div class="g1">Excel’de mi?</div></div>'
    b += xl
    b += f'<div class="note hw" style="left:560px;top:{Y0+392}px;background:#FFE45C;transform:rotate(5deg)">Ayşe kaç gün<br>izinliydi??</div>'
    b += f'<div class="note hw" style="left:690px;top:{Y0+610}px;background:#FF9EC4;transform:rotate(-6deg)">FM formülü<br>yine bozuldu!</div>'
    b += f'<div class="lbl" style="left:54px;top:{Y0+386}px;background:#EF4444;color:#fff;transform:rotate(-7deg)">ÖNCE</div>'
    b += '<div class="after"></div>'
    b += '<div class="lbl" style="left:58px;top:1138px;background:#C6FF3D;color:#14171B;transform:rotate(-5deg)">SONRA</div>'
    b += '<div class="hook" style="top:1210px;font-size:98px;line-height:.94"><div>Giriş-çıkıştan bordroya</div><div style="color:#C6FF3D">kendiliğinden hazır.</div></div>'
    c = "".join(f'<span class="chk">{CHECK("#C6FF3D")}{t}</span>' for t in ["Otomatik puantaj", "Mesai ve izin hesabı", "Bordroya aktarım"])
    b += f'<div class="abs chips" style="left:56px;right:30px;top:1392px;gap:12px;flex-wrap:nowrap">{c}</div>'
    b += cta("#C6FF3D")
    return ad(css, b)

# ===================================================================== A3 — "Servis listesi her sabah kriz mi?" (gerçek harita)
def a3():
    css = """
.cv { color:#fff; background:
  radial-gradient(900px 700px at 100% 12%, rgba(255,212,0,.20), transparent 60%),
  linear-gradient(180deg,#15161A,#0A0B0D); }
.tag { background:rgba(255,212,0,.12); border:2px solid rgba(255,212,0,.6); color:#FFF3B8; }
.g1 { color:#FFD400; }
.sign { position:absolute; width:200px; height:200px; border-radius:26px; background:#FFD400; transform:rotate(45deg); box-shadow:inset 0 0 0 9px #FFD400, inset 0 0 0 17px #15161A, 0 30px 50px rgba(0,0,0,.5); display:grid; place-items:center; }
.sign > div { transform:rotate(-45deg); }
.sub { color:#D5D7DC; } .sub b { color:#fff; }
.mapx { position:absolute; border-radius:30px; overflow:hidden; border:9px solid #fff; background:#fff; box-shadow:0 60px 120px rgba(0,0,0,.7), 0 0 140px rgba(255,212,0,.22); }
.mapx img { display:block; width:100%; }
.stk { position:absolute; background:#FFD400; color:#15161A; border-radius:22px; padding:14px 24px; box-shadow:0 22px 44px rgba(0,0,0,.5); white-space:nowrap; }
.stk b { display:block; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:52px; line-height:1; }
.stk span { font-size:20px; font-weight:700; letter-spacing:.06em; }
.wp { position:absolute; background:#fff; color:#15161A; border-radius:999px; padding:13px 24px; font-size:25px; font-weight:700; box-shadow:0 20px 40px rgba(0,0,0,.5); white-space:nowrap; }
.osm { position:absolute; font-size:15px; font-weight:600; color:#15161A; background:rgba(255,255,255,.86); border-radius:8px; padding:3px 9px; white-space:nowrap; }
.cta { background:#FFD400; color:#15161A; box-shadow:0 24px 60px rgba(0,0,0,.6); } .cta .go { background:#15161A; }
"""
    b = logo("white", top=Y0+2, w=140) + tag("SERVİS PLANLAMA", "#FFD400")
    b += f'<div class="mapx" style="left:150px;top:{Y0+640}px;width:1180px;transform:perspective(1900px) rotateX(20deg) rotateZ(-6deg);transform-origin:center top"><img src="file://{IMG}/servis_harita.png"></div>'
    b += f'<div class="hook" style="top:{Y0+118}px;font-size:140px"><div>Servis listesi</div><div class="g1">her sabah</div><div class="g1">kriz mi?</div></div>'
    b += f'<div class="sign" style="left:786px;top:{Y0+252}px"><div>{ICON("bus", "#15161A", 104, 2.2)}</div></div>'
    b += f'<div class="abs sub" style="left:62px;top:{Y0+516}px;width:700px;font-size:30px">nilSOFT personeli servislere <b>otomatik dağıtır,</b> güzergâhı <b>haritada çıkarır.</b></div>'
    b += f'<div class="stk" style="left:54px;top:{Y0+690}px;transform:rotate(-5deg)"><b>5 servis</b><span>83 PERSONEL · 79,2 KM</span></div>'
    b += f'<div class="wp" style="left:560px;top:{Y0+1010}px;transform:rotate(3deg)">Güzergâh otomatik çıktı</div>'
    b += '<div class="osm" style="left:60px;top:1436px">Harita verisi © OpenStreetMap katkıcıları</div>'
    b += cta("#FFD400")
    return ad(css, b)

# ===================================================================== A4 — "Şu an içeride kaç kişi var?" (Patron Ekranı, gerçek ekran)
def a4():
    css = """
.cv { color:#fff; background:
  radial-gradient(900px 760px at 100% 20%, rgba(124,58,237,.50), transparent 60%),
  radial-gradient(900px 760px at 0% 80%, rgba(34,120,255,.42), transparent 60%),
  radial-gradient(700px 600px at 60% 50%, rgba(255,90,170,.22), transparent 60%),
  linear-gradient(180deg,#0D0A22,#05040F); }
.tag { background:rgba(255,255,255,.08); border:2px solid rgba(255,255,255,.35); color:#fff; }
.g1 { background-image:linear-gradient(90deg,#7DD3FC,#A78BFA 55%,#F9A8D4); -webkit-background-clip:text; background-clip:text; color:transparent; display:inline-block; padding-bottom:.06em; }
.sub { color:#C9CCE8; } .sub b { color:#fff; }
.ans { position:absolute; background:#fff; color:#0D0A22; border-radius:36px; padding:24px 36px 22px; box-shadow:0 34px 70px rgba(0,0,30,.6); }
.ans .k { font-size:21px; font-weight:700; letter-spacing:.12em; color:#5B5F86; display:flex; align-items:center; gap:10px; white-space:nowrap; }
.ans .k i { width:16px; height:16px; border-radius:50%; background:#22C55E; box-shadow:0 0 0 7px rgba(34,197,94,.25); }
.ans b { font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:168px; line-height:.86; }
.ans span.u { font-size:34px; font-weight:700; color:#5B5F86; margin-left:14px; }
.mini { position:absolute; display:flex; flex-direction:column; gap:12px; }
.mini div { background:rgba(255,255,255,.10); border:2px solid rgba(255,255,255,.28); border-radius:22px; padding:10px 22px 10px 16px; display:flex; align-items:center; gap:14px; font-size:27px; font-weight:600; white-space:nowrap; }
.mini b { font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:44px; line-height:1; width:74px; text-align:center; }
.dash { position:absolute; border-radius:26px; overflow:hidden; border:6px solid rgba(255,255,255,.26); background:#0B1230; box-shadow:0 60px 120px rgba(0,0,20,.7), 0 0 160px rgba(167,139,250,.36); }
.dash img { display:block; width:100%; }
.cta { background:linear-gradient(95deg,#7DD3FC,#A78BFA 55%,#F9A8D4); color:#0D0A22; box-shadow:0 24px 60px rgba(0,0,20,.6); } .cta .go { background:#0D0A22; }
"""
    b = logo("white", top=Y0+2, w=140) + tag("PATRON EKRANI", "#A78BFA")
    b += f'<div class="dash" style="left:150px;top:{Y0+700}px;width:1240px;transform:perspective(1800px) rotateY(-17deg) rotateX(7deg);transform-origin:left center"><img src="file://{IMG}/patron_ekrani.png"></div>'
    b += f'<div class="hook" style="top:{Y0+118}px;font-size:144px"><div>Şu an içeride</div><div class="g1">kaç kişi var?</div></div>'
    b += f'<div class="abs sub" style="left:62px;top:{Y0+392}px;width:930px;font-size:30px">Sormanıza gerek yok. <b>Patron Ekranı anlık gösterir;</b> ofisteki TV’de ya da masanızda.</div>'
    b += f'<div class="ans" style="left:58px;top:{Y0+496}px;transform:rotate(-2.5deg)"><div class="k"><i></i>ŞU AN İÇERİDE</div><div style="margin-top:8px;white-space:nowrap"><b>18</b><span class="u">kişi</span></div></div>'
    b += (f'<div class="mini" style="left:580px;top:{Y0+492}px"><div><b style="color:#FBBF24">3</b>geç gelen</div><div><b style="color:#7DD3FC">1</b>izinli</div>'
          f'<div><b style="color:#FB7185">2</b>gelmeyen</div></div>')
    b += cta("#A78BFA")
    return ad(css, b)

# ===================================================================== A5 — "Evden 'işyerindeyim' diyen var mı?" (sahte GPS + saat)
def a5():
    css = """
.cv { color:#fff; background:
  radial-gradient(900px 760px at 100% 55%, rgba(255,205,0,.22), transparent 60%),
  linear-gradient(180deg,#17181B,#0A0A0C); }
.tag { background:#FFD000; color:#111; }
.g1 { color:#FFD000; }
.haz { position:absolute; left:-120px; width:1340px; height:74px; background:repeating-linear-gradient(-45deg,#FFD000 0 38px,#111 38px 76px); box-shadow:0 20px 40px rgba(0,0,0,.5); }
.it { position:absolute; left:58px; display:flex; align-items:center; gap:20px; }
.it .ic { flex:none; width:82px; height:82px; border-radius:24px; background:#FFD000; display:grid; place-items:center; box-shadow:0 14px 30px rgba(0,0,0,.4); }
.it b { display:block; font-size:33px; line-height:1.15; font-weight:700; white-space:nowrap; }
.it span { font-size:22px; color:#B9BCC4; font-weight:600; white-space:nowrap; }
.sc5 { width:100%; height:100%; background:#F2F4F7; color:#14161A; }
.mp5 { position:relative; height:330px; background:#E4ECE6; overflow:hidden; }
.al { margin:-44px 18px 0; position:relative; background:#fff; border-radius:22px; padding:16px 16px; display:flex; gap:13px; align-items:center; box-shadow:0 16px 34px rgba(0,0,0,.2); border:2.5px solid #EF4444; }
.al .ic { flex:none; width:50px; height:50px; border-radius:50%; background:#EF4444; color:#fff; display:grid; place-items:center; font-family:"Brico"; font-weight:800; font-size:32px; }
.al b { display:block; font-size:19px; line-height:1.2; } .al span { font-size:14.5px; color:#6B7280; font-weight:600; }
.rw5 { margin:12px 18px 0; background:#fff; border-radius:18px; padding:13px 15px; display:flex; justify-content:space-between; align-items:center; font-size:15.5px; font-weight:700; box-shadow:0 4px 12px rgba(0,0,0,.06); }
.rw5 small { display:block; font-size:13px; color:#6B7280; font-weight:600; }
.bd5 { font-size:12.5px; font-weight:700; letter-spacing:.06em; border-radius:999px; padding:5px 10px; }
.cta { background:#FFD000; color:#111; box-shadow:0 24px 60px rgba(0,0,0,.6); } .cta .go { background:#111; }
"""
    mp = ('<svg viewBox="0 0 374 330" width="374" height="330" style="display:block"><rect width="374" height="330" fill="#E4ECE6"/>'
          '<path d="M-10,90 C100,70 220,120 390,80" stroke="#fff" stroke-width="20" fill="none"/><path d="M-10,230 C120,210 240,260 390,220" stroke="#fff" stroke-width="20" fill="none"/>'
          '<path d="M120,-10 C140,110 100,220 130,340" stroke="#fff" stroke-width="20" fill="none"/><path d="M280,-10 C260,120 300,220 270,340" stroke="#fff" stroke-width="20" fill="none"/>'
          '<rect x="150" y="110" width="90" height="70" rx="8" fill="#D2DDD5"/><rect x="20" y="120" width="70" height="60" rx="8" fill="#D2DDD5"/>'
          '<circle cx="196" cy="150" r="74" fill="rgba(34,197,94,.14)" stroke="#22C55E" stroke-width="2.5" stroke-dasharray="7 7"/>'
          '<text x="196" y="96" text-anchor="middle" font-family="Plex" font-weight="700" font-size="13" fill="#15803D">İŞYERİ</text>'
          '<g transform="translate(196,160)"><path d="M0,-40 C-16,-40 -26,-28 -26,-15 C-26,3 0,22 0,22 C0,22 26,3 26,-15 C26,-28 16,-40 0,-40z" fill="#EF4444" stroke="#fff" stroke-width="4"/><text y="-8" text-anchor="middle" font-family="Brico" font-weight="800" font-size="24" fill="#fff">?</text></g></svg>')
    scr = (f'<div class="sc5"><div class="mp5">{mp}</div>'
           '<div class="al"><span class="ic">!</span><div><b>Sahte konum şüphesi</b><span>Kayıt işaretlendi, incelemede</span></div></div>'
           '<div class="rw5"><div>Giriş · 08:01<small>Butonla giriş</small></div><span class="bd5" style="background:#FDE2E2;color:#C81E1E">ŞÜPHELİ</span></div>'
           '<div class="rw5"><div>Telefon saati 07:12<small>Sunucu saati 08:01</small></div><span class="bd5" style="background:#FFF3B0;color:#7A5B00">SAAT FARKI</span></div>'
           '<div class="rw5"><div>Çıkış · —<small>Henüz yok</small></div><span class="bd5" style="background:#EEF0F4;color:#6B7280">BEKLİYOR</span></div></div>')
    def it(y, icon, a, bb): return f'<div class="it" style="top:{y}px"><span class="ic">{ICON(icon, "#111", 46, 2.4)}</span><div><b>{a}</b><span>{bb}</span></div></div>'
    b = logo("white", top=Y0+2, w=140) + tag("MOBİL GİRİŞ-ÇIKIŞ GÜVENLİĞİ", "#111")
    b += f'<div class="hook" style="top:{Y0+118}px;font-size:132px"><div>Evden</div><div class="g1">“işyerindeyim”</div><div>diyen var mı?</div></div>'
    b += f'<div class="haz" style="top:1372px;transform:rotate(-3deg)"></div>'
    b += it(Y0 + 556, "shield", "Sahte GPS’i fark eder", "Şüpheli kayıt işaretlenir")
    b += it(Y0 + 688, "clock", "Saat oynamayı fark eder", "Gerçek saat sunucudan")
    b += it(Y0 + 820, "pin", "Konumu doğrular", "İşyerine uzaklığı ölçer")
    b += f'<div class="abs" style="left:574px;top:{Y0+500}px">{phone(scr, zoom=1.16, rot=4)}</div>'
    b += cta("#FFD000")
    return ad(css, b)

# ===================================================================== A6 — "Temmuzda herkes izinde. Üretim kimde?" (Yıllık İzin Planlama)
def a6():
    css = """
.cv { color:#14213D; background:
  radial-gradient(900px 700px at 100% 10%, rgba(255,255,255,.55), transparent 60%),
  linear-gradient(170deg,#FFD84A 0%,#FFB13B 52%,#FF8A3D 100%); }
.tag { background:#14213D; color:#FFE9A8; }
.g1 { color:#fff; }
.sub { color:#3A2A10; } .sub b { color:#14213D; }
.cal { position:absolute; background:#fff; border-radius:28px; overflow:hidden; box-shadow:0 46px 90px rgba(120,50,0,.38); }
.cal .mh { background:#E5383B; color:#fff; height:84px; display:flex; align-items:center; justify-content:space-between; padding:0 30px; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:52px; letter-spacing:.04em; }
.cal .mh span { font-family:"Plex"; font-size:22px; font-weight:700; letter-spacing:.1em; opacity:.9; }
.cal .wd { display:grid; grid-template-columns:repeat(7,1fr); height:44px; align-items:center; text-align:center; font-size:17px; font-weight:700; letter-spacing:.1em; color:#7A8090; background:#FAFAFB; border-bottom:1px solid #ECEEF2; }
.cal .gr { display:grid; grid-template-columns:repeat(7,1fr); }
.cal .gr div { height:74px; border-right:1px solid #ECEEF2; border-bottom:1px solid #ECEEF2; padding:8px 12px; font-family:"PlexMono"; font-size:22px; color:#3D4658; }
.cal .gr div.o { color:#C3C7D0; } .cal .gr div.w { background:#FAFAFB; } .cal .gr div.r { color:#E5383B; font-weight:700; }
.lv { position:absolute; height:34px; border-radius:10px; color:#fff; font-size:19px; font-weight:700; display:flex; align-items:center; padding:0 12px; box-shadow:0 8px 16px rgba(0,0,0,.2); white-space:nowrap; }
.cta { background:#14213D; color:#fff; box-shadow:0 24px 60px rgba(120,50,0,.4); } .cta .t { color:#FFD84A; } .cta .go { background:#FFD84A; }
"""
    days = [(28, "o"), (29, "o"), (30, "o"), (1, ""), (2, ""), (3, "w"), (4, "w")] + [(d, "w" if i % 7 >= 5 else "") for i, d in enumerate(range(5, 32))] + [(1, "o")]
    cells = "".join(f'<div class="{c}{" r" if (d == 15 and c == "") else ""}">{d}</div>' for d, c in days)
    CX, CY, CW = 60, Y0 + 520, 960
    cal = (f'<div class="cal" style="left:{CX}px;top:{CY}px;width:{CW}px;transform:rotate(1.4deg)"><div class="mh">TEMMUZ 2027<span>DOKUMA BÖLÜMÜ</span></div>'
           f'<div class="wd">{"".join(f"<span>{w}</span>" for w in ["PZT","SAL","ÇAR","PER","CUM","CMT","PAZ"])}</div><div class="gr">{cells}</div></div>')
    cw = CW / 7
    gy = CY + 84 + 44 + 2 * 74          # 12–18 Temmuz haftasının üstü
    bars = [("Ayşe K.", "#7C3AED", 0, 5, -22, -.8), ("Mehmet D.", "#2563EB", 0, 5, 15, .6), ("Fatma Ş.", "#059669", 0, 5, 52, -.6), ("Hasan Ç.", "#DB2777", 1, 4, 89, .9), ("Emre T.", "#EA580C", 0, 4, 126, -.9)]
    lv = "".join(f'<div class="lv" style="left:{CX + s*cw + 10 + 8:.0f}px;top:{gy+dy+8:.0f}px;width:{n*cw-22:.0f}px;background:{c};transform:rotate({1.4+r}deg)">{nm} · izinde</div>' for nm, c, s, n, dy, r in bars)
    scr = (f'<svg class="abs" style="left:{CX-10}px;top:{gy-52}px" width="760" height="230" viewBox="0 0 760 230" aria-hidden="true">'
           '<path d="M30,120 C20,40 200,14 400,20 C600,26 742,60 730,128 C718,196 540,214 360,210 C180,206 40,196 30,120 C28,100 40,84 60,74" fill="none" stroke="#E5383B" stroke-width="9" stroke-linecap="round"/></svg>')
    b = logo("navy", top=Y0+2, w=140) + tag("YILLIK İZİN PLANLAMA", "#FFD84A")
    b += f'<div class="hook" style="top:{Y0+118}px;font-size:150px"><div>Temmuzda</div><div>herkes izinde.</div></div>'
    b += f'<div class="hook g1" style="top:{Y0+392}px;font-size:108px">Üretim kimde?</div>'
    b += cal + lv + scr
    b += f'<div class="abs br" style="left:586px;top:{gy+150}px;font-size:44px;letter-spacing:.03em;background:#E5383B;color:#fff;border-radius:14px;padding:9px 20px 11px;transform:rotate(-5deg);box-shadow:0 14px 28px rgba(120,20,0,.35)">AYNI HAFTA 5 KİŞİ!</div>'
    b += f'<div class="abs sub" style="left:62px;top:1378px;width:960px;font-size:30px">Yıllık izni yıl başında planlayın; <b>bölüm sınırı aşılınca nilSOFT uyarır.</b></div>'
    b += cta("#14213D")
    return ad(css, b)

ADSET = {"a1": ("R1_qr_fotografi", a1), "a2": ("R2_excel_puantaj", a2), "a3": ("R3_servis_kriz", a3),
         "a4": ("R4_kac_kisi_var", a4), "a5": ("R5_evden_giris", a5), "a6": ("R6_temmuz_izin", a6)}
JS = """(()=>{const r=e=>{const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};
 const q=s=>[...document.querySelectorAll(s)].map(r);
 return {hook:q('.hook'), sub:q('.sub'), chips:q('.chk'), bb:q('.bb'), it:q('.it'), cta:q('.cta')}})()"""
if __name__ == "__main__":
    only = sys.argv[1:] or list(ADSET)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(device_scale_factor=1)
        pg.set_viewport_size({"width": 1080, "height": 1920})
        for k in only:
            name, fn = ADSET[k]
            path = os.path.join(D, name + ".html"); open(path, "w", encoding="utf-8").write(fn())
            pg.goto("file://" + path); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(350)
            d = pg.evaluate(JS)
            print(k, "hook", d["hook"], "sub", d["sub"], "chips", [(c[0], c[2]) for c in d["chips"]], "bb", d["bb"], "it", [(c[2]) for c in d["it"]])
            f = os.path.join(OUT, name + "_hikaye.png")
            pg.screenshot(path=f, clip={"x": 0, "y": 0, "width": 1080, "height": 1920})
            Image.open(f).crop((0, 285, 1080, 1635)).save(os.path.join(OUT, name + "_gonderi.png"))
        br.close()
