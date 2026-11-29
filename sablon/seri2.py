# -*- coding: utf-8 -*-
"""Hikâye serisi 2. bölüm: S6 Patron Ekranı, S7 SGK Raporları, S8 Servis Planlama, S9 Yıllık İzin Planlama,
S10 Vardiya Planlama, S0 kapak. seri.py tarafından yüklenir (yardımcılar oradan gelir)."""

# ============================================================== S6 — Patron Ekranı (turuncu + lacivert), gerçek ekran
def s6():
    css = """
.cv { color:#0B1230; background:
  radial-gradient(rgba(11,18,48,.14) 1.6px, transparent 2px) 0 0/22px 22px,
  radial-gradient(900px 700px at 100% 0%, rgba(255,232,130,.60), transparent 60%),
  linear-gradient(165deg,#FFA02E 0%,#FF6F1F 58%,#EE471A 100%); }
.grad { color:#fff; }
.tag { background:#0B1230; color:#FFE2C2; }
.sub { color:#3A1606; } .sub b { color:#0B1230; }
.tv { position:absolute; background:#070A16; border-radius:28px; padding:17px; box-shadow:0 60px 100px rgba(90,20,0,.5), inset 0 0 0 2px rgba(255,255,255,.1); }
.tv img { display:block; width:100%; border-radius:12px; }
.st { position:absolute; background:#0B1230; color:#fff; border-radius:30px; padding:20px 26px 20px; box-shadow:0 26px 50px rgba(90,20,0,.42); }
.st b { display:block; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:92px; line-height:.92; }
.st span { font-size:20px; font-weight:700; letter-spacing:.08em; color:#FFD3A8; white-space:nowrap; }
.cta { background:#0B1230; color:#fff; box-shadow:0 20px 50px rgba(90,20,0,.35); } .cta .t { color:#FFB25E; } .cta .go { background:#FF8A1F; }
"""
    b = logo("navy") + tag("PATRON EKRANI", "#FFB25E")
    b += head("Fabrikanın nabzı", "tek ekranda.", size=124)
    b += f'<div class="abs sub" style="left:64px;top:{TOP+352}px;width:930px;font-size:29px">Kim içeride, kim geç geldi, kim izinli? <b>Anlık ve tek bakışta;</b> ister ofiste TV’de, ister masanızda.</div>'
    b += f'<div class="tv" style="left:54px;top:724px;width:972px;transform:rotate(-1.5deg)"><img src="file://{D}/patron_ekrani.png"></div>'
    b += '<div class="st" style="left:64px;top:1270px;transform:rotate(-3deg)"><b>18</b><span>ŞU AN İÇERİDE</span></div>'
    b += '<div class="st" style="left:392px;top:1284px;transform:rotate(2deg)"><b style="color:#FFB25E">3</b><span>GEÇ GELEN</span></div>'
    b += '<div class="st" style="left:650px;top:1266px;transform:rotate(-2deg)"><b style="color:#7CF2BD">%97</b><span>BUGÜNKÜ KATILIM</span></div>'
    b += cta("#0B1230")
    return page(css, b)

# ============================================================== S7 — SGK Raporları (kâğıt + kırmızı mühür)
def s7():
    css = """
.cv { color:#14213D; background:
  repeating-linear-gradient(180deg, transparent 0 46px, rgba(20,33,61,.07) 46px 48px),
  radial-gradient(760px 640px at 100% 0%, rgba(214,40,57,.14), transparent 62%),
  linear-gradient(180deg,#F7F1E6,#EFE6D6); }
.grad { color:#D62839; }
.tag { background:#14213D; color:#FBEFD9; }
.sub { color:#4A4A55; } .sub b { color:#14213D; }
.pp { position:absolute; background:#fff; border-radius:26px; box-shadow:0 44px 80px rgba(60,40,10,.25), 0 0 0 1px rgba(20,33,61,.08); overflow:hidden; }
.pp-h { display:flex; align-items:center; justify-content:space-between; padding:22px 26px; border-bottom:2px solid #EEF0F4; }
.pp-h b { font-size:30px; font-weight:700; }
.pp-h b span { font-weight:500; color:#6B7280; font-size:22px; }
.pp-h .btn { background:#1D4ED8; color:#fff; border-radius:12px; padding:11px 18px; font-size:20px; font-weight:700; white-space:nowrap; }
.pr { display:grid; grid-template-columns:1.25fr .95fr 1.05fr 1.2fr; align-items:center; padding:0 26px; height:84px; border-bottom:1px solid #EEF0F4; font-size:23px; }
.pr.h { height:50px; font-size:15px; letter-spacing:.12em; font-weight:700; color:#7A8090; background:#FAFAFB; }
.pr b { font-weight:700; display:block; line-height:1.15; } .pr small { font-size:16.5px; color:#6B7280; font-weight:600; }
.vk { display:inline-block; font-size:18px; font-weight:700; padding:6px 12px; border-radius:9px; background:#EEF0F4; color:#3D4658; }
.vk.kz { background:#FDE8D7; color:#8A4300; }
.dt { font-family:"PlexMono"; font-size:20px; }
.ok { display:inline-flex; align-items:center; gap:8px; color:#12805C; font-weight:700; font-size:20px; white-space:nowrap; }
.go2 { display:inline-block; background:#1D4ED8; color:#fff; border-radius:10px; padding:8px 14px; font-size:18.5px; font-weight:700; white-space:nowrap; }
.pp-f { padding:16px 26px; font-size:19px; font-weight:600; color:#6B7280; display:flex; justify-content:space-between; background:#FAFAFB; }
.stamp { position:absolute; border:8px solid #D62839; border-radius:22px; color:#D62839; padding:14px 30px 12px; text-align:center; background:rgba(255,255,255,.72);
  box-shadow:inset 0 0 0 4px rgba(255,255,255,.9), inset 0 0 0 7px #D62839; }
.stamp b { display:block; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:74px; line-height:.95; letter-spacing:.02em; white-space:nowrap; }
.stamp span { font-family:"PlexMono"; font-size:20px; letter-spacing:.14em; }
.chk { background:#fff; border:2px solid rgba(20,33,61,.16); color:#14213D; box-shadow:0 8px 18px rgba(60,40,10,.08); }
.cta { background:#D62839; color:#fff; box-shadow:0 20px 50px rgba(214,40,57,.3); } .cta .go { background:#fff; }
"""
    rows = [("Ayşe K.", "Dokuma", "Hastalık", "", "03.11 – 05.11", True), ("Mehmet D.", "Konfeksiyon", "İş kazası", "kz", "10.11 – 14.11", True),
            ("Fatma Ş.", "Dokuma", "Hastalık", "", "18.11 – 19.11", False), ("Hasan Ç.", "Boyahane", "Hastalık", "", "20.11 – 22.11", False)]
    tr = '<div class="pr h"><span>PERSONEL</span><span>VAKA</span><span>RAPOR DÖNEMİ</span><span>DURUM</span></div>'
    for n, bo, vk, vc, dt, ok in rows:
        st = f'<span class="ok">{CHECK("#12805C", 24, 3.2)}İzne aktarıldı</span>' if ok else '<span class="go2">İzne aktar</span>'
        tr += f'<div class="pr"><div><b>{n}</b><small>{bo}</small></div><div><span class="vk {vc}">{vk}</span></div><div class="dt">{dt}</div><div>{st}</div></div>'
    b = logo("navy") + tag("SGK RAPORLARI", "#FF8A8A")
    b += head("SGK raporu", "tek tıkla izne.")
    b += f'<div class="abs sub" style="left:64px;top:{TOP+366}px;width:930px;font-size:29px">Raporlar e-Vizite’den program içine gelir; <b>kontrol edip izne aktarırsınız.</b> Tek tek sorgulamak yok.</div>'
    b += (f'<div class="pp" style="left:50px;top:790px;width:980px;transform:rotate(1.4deg)"><div class="pp-h"><b>SGK Raporları <span>· Kasım 2026</span></b><span class="btn">e-Vizite’den indir</span></div>'
          f'{tr}<div class="pp-f"><span>2 rapor izne aktarıldı</span><span>2 rapor bekliyor</span></div></div>')
    b += '<div class="stamp" style="left:508px;top:1232px;transform:rotate(-9deg)"><b>İZNE AKTARILDI</b><span>PUANTAJA İŞLENDİ</span></div>'
    b += chips(["e-Vizite’den indir", "TC ile eşleşme", "Mükerrer aktarım yok"], 1392, "#D62839", right=30)
    b += cta("#D62839")
    return page(css, b)

# ============================================================== S8 — Servis Planlama (kobalt + sarı), gerçek harita
def s8():
    css = """
.cv { color:#fff; background:
  radial-gradient(820px 660px at 100% 0%, rgba(120,170,255,.50), transparent 62%),
  radial-gradient(760px 700px at 0% 100%, rgba(255,212,0,.20), transparent 62%),
  radial-gradient(rgba(255,255,255,.10) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(165deg,#2448FF 0%,#1632D0 55%,#0C1F8F 100%); }
.grad { color:#FFD400; }
.tag { background:rgba(255,212,0,.14); border:2px solid rgba(255,212,0,.62); color:#FFF3B8; }
.sub { color:#D6DEFF; } .sub b { color:#fff; }
.mp { position:absolute; border-radius:30px; overflow:hidden; border:8px solid #fff; background:#fff; box-shadow:0 50px 100px rgba(0,8,60,.6); }
.mp img { display:block; width:100%; }
.stk { position:absolute; background:#FFD400; color:#0C1F8F; border-radius:22px; padding:14px 22px; box-shadow:0 20px 40px rgba(0,8,60,.4); white-space:nowrap; }
.stk b { display:block; font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:50px; line-height:1; }
.stk span { font-size:19px; font-weight:700; letter-spacing:.06em; }
.wp { position:absolute; background:#fff; color:#0C1F8F; border-radius:999px; padding:13px 22px; font-size:24px; font-weight:700; box-shadow:0 18px 36px rgba(0,8,60,.38); white-space:nowrap; display:flex; align-items:center; gap:10px; }
.chk { background:rgba(255,255,255,.10); border:2px solid rgba(255,255,255,.28); }
.cta { background:#FFD400; color:#0C1F8F; box-shadow:0 20px 50px rgba(255,212,0,.25); } .cta .go { background:#0C1F8F; }
"""
    b = logo("white") + tag("SERVİS PLANLAMA MODÜLÜ", "#FFD400")
    b += head("Servis güzergâhı", "haritada hazır.", size=124)
    b += f'<div class="abs sub" style="left:64px;top:{TOP+352}px;width:930px;font-size:29px">Personeli servislere <b>otomatik dağıtır,</b> güzergâhı <b>haritada otomatik çıkarır.</b></div>'
    b += f'<div class="mp" style="left:66px;top:784px;width:948px;transform:rotate(1.4deg)"><img src="file://{D}/servis_harita.png"></div>'
    b += '<div class="stk" style="left:40px;top:744px;transform:rotate(-5deg)"><b>5 servis</b><span>83 PERSONEL SERVİSTE</span></div>'
    b += f'<div class="wp" style="left:52px;top:1372px;transform:rotate(-2deg)">{ICON("bus", "#0C1F8F", 30)}Güzergâh 79,2 km ≈ 136 dk</div>'
    b += '<div class="abs kau" style="left:712px;top:684px;font-size:52px;color:#FFD400;transform:rotate(-5deg)">rota hazır!</div>'
    b += cta("#FFD400")
    return page(css, b)

# ============================================================== S9 — Yıllık İzin Planlama (turkuaz + kum)
def _izin():
    src = open(os.path.join(D, "izin_v3.py"), encoding="utf-8").read().split("\nJOBS =")[0]
    ns = {"__file__": os.path.join(D, "izin_v3.py")}
    exec(compile(src, "izin_v3", "exec"), ns)
    gcss = ns["CSS"].split("/* ---- yıl çizelgesi ---- */")[1].split("/* ---- uyarılar kartı ---- */")[0]
    return gcss, ns["gantt"]
def s9():
    gcss, gantt = _izin()
    css = """
.cv { color:#fff; background:
  radial-gradient(900px 700px at 100% 0%, rgba(255,236,170,.50), transparent 60%),
  radial-gradient(rgba(255,255,255,.12) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(170deg,#19C2C4 0%,#0E9FAE 50%,#0A7C92 100%); }
.grad { color:#FFE9A8; }
.tag { background:#06485A; color:#D9FBFF; }
.sub { color:#E6FBFC; } .sub b { color:#fff; }
.sun { position:absolute; border-radius:50%; background:radial-gradient(circle at 35% 35%, #FFF3C4, #FFD166 70%); box-shadow:0 0 0 22px rgba(255,220,130,.22), 0 0 0 52px rgba(255,220,130,.12); }
.wave { position:absolute; left:-40px; right:-40px; height:420px; bottom:-60px; background:
  radial-gradient(120px 60px at 60px 0, transparent 98%, rgba(255,255,255,.10) 100%) 0 0/240px 120px repeat-x; }
.chk { background:rgba(255,255,255,.14); border:2px solid rgba(255,255,255,.38); }
.cta { background:#FFE9A8; color:#06485A; box-shadow:0 20px 50px rgba(6,72,90,.3); } .cta .go { background:#06485A; }
""" + gcss
    b = '<div class="sun" style="width:210px;height:210px;left:800px;top:596px"></div>'
    b += logo("white") + tag("YILLIK İZİN PLANLAMA", "#FFE9A8")
    b += head("Yaz izinleri", "şimdiden planlı.")
    b += f'<div class="abs sub" style="left:64px;top:{TOP+366}px;width:720px;font-size:29px">Kim ne zaman izinde, hangi bölümde kaç kişi eksik? <b>Bütün yıl tek çizelgede.</b></div>'
    b += f'<div class="abs" style="left:43px;top:800px;transform:rotate(-1.6deg);transform-origin:left top">{gantt(2)}</div>'
    b += chips(["Bölüm sınırı uyarısı", "Toplu plan", "Tek tıkla izne çevir"], 1376, "#FFE9A8", right=30)
    b += cta("#FFE9A8")
    return page(css, b)

# ============================================================== S10 — Vardiya Planlama (açık zemin + üç vardiya rengi)
def s10():
    SB, AK, GC = "#FFC83D", "#FF7A45", "#3B3FBF"
    css = """
.cv { color:#16163A; background:
  radial-gradient(rgba(22,22,58,.09) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(180deg,#FCFBF7,#F3F1EA); }
.bar { position:absolute; height:150px; border-radius:75px; transform:rotate(-24deg); transform-origin:left center; }
.grad { background-image:linear-gradient(90deg,#FF7A45,#3B3FBF); -webkit-background-clip:text; background-clip:text; color:transparent; }
.tag { background:#16163A; color:#fff; }
.sub { color:#4B4B66; } .sub b { color:#16163A; }
.vg { position:absolute; background:#fff; border-radius:28px; box-shadow:0 44px 80px rgba(22,22,58,.20), 0 0 0 1px rgba(22,22,58,.07); overflow:hidden; }
.vg-h { display:flex; align-items:center; justify-content:space-between; padding:20px 24px; border-bottom:2px solid #EFEFF4; }
.vg-h b { font-size:28px; font-weight:700; } .vg-h b span { font-weight:500; color:#74748C; font-size:21px; }
.vg-h .nav { display:flex; gap:8px; } .vg-h .nav i { font-style:normal; background:#F1F1F6; border-radius:10px; padding:8px 14px; font-size:18px; font-weight:700; color:#4B4B66; }
.vr { display:grid; grid-template-columns:208px repeat(7,1fr); align-items:center; padding:0 14px 0 24px; height:82px; border-bottom:1px solid #EFEFF4; }
.vr.h { height:52px; font-size:15px; letter-spacing:.1em; font-weight:700; color:#74748C; background:#FAFAFC; }
.vr.h span { text-align:center; } .vr.h span:first-child { text-align:left; }
.vr b { font-size:22px; font-weight:700; white-space:nowrap; } .vr small { display:block; font-size:15.5px; color:#74748C; font-weight:600; }
.vp { margin:0 4px; height:56px; border-radius:14px; display:flex; flex-direction:column; align-items:center; justify-content:center; font-weight:700; font-size:21px; line-height:1.05; }
.vp em { font-style:normal; font-family:"PlexMono"; font-size:12px; opacity:.8; }
.vp.s { background:#FFC83D; color:#4A3300; } .vp.a { background:#FF7A45; color:#fff; } .vp.g { background:#3B3FBF; color:#fff; }
.vp.t { background:#F1F1F6; color:#9A9AB0; font-size:15px; } .vp.x { background:none; border:2.5px dashed #B9B9CC; }
.drag { position:absolute; width:128px; height:70px; border-radius:16px; background:#FF7A45; color:#fff; display:flex; flex-direction:column; align-items:center; justify-content:center; font-weight:700; font-size:26px; line-height:1.05;
  box-shadow:0 26px 44px rgba(255,90,40,.45), 0 0 0 4px #fff; transform:rotate(-8deg); }
.drag em { font-style:normal; font-family:"PlexMono"; font-size:14px; opacity:.9; }
.lg { position:absolute; display:flex; gap:26px; font-size:22px; font-weight:700; }
.lg span { display:inline-flex; align-items:center; gap:10px; white-space:nowrap; } .lg i { width:22px; height:22px; border-radius:7px; }
.chk { background:#fff; border:2px solid rgba(22,22,58,.16); box-shadow:0 8px 18px rgba(22,22,58,.08); }
.cta { background:#16163A; color:#fff; box-shadow:0 20px 50px rgba(22,22,58,.3); } .cta .t { color:#FFC83D; } .cta .go { background:#FFC83D; }
"""
    plan = [("Ayşe K.", "Dokuma", "sssss tt"), ("Mehmet D.", "Dokuma", "aaaaa tt"), ("Fatma Ş.", "Dokuma", "ggggg tt"),
            ("Hasan Ç.", "Konfeksiyon", "ssxss tt"), ("Zeynep A.", "Konfeksiyon", "aaaass t")]
    nm = {"s": ("S", "07–15"), "a": ("A", "15–23"), "g": ("G", "23–07")}
    rows = '<div class="vr h"><span>PERSONEL</span>' + "".join(f"<span>{d}</span>" for d in ["PZT", "SAL", "ÇAR", "PER", "CUM", "CMT", "PAZ"]) + "</div>"
    for n, bo, p in plan:
        p = p.replace(" ", "")
        cells = ""
        for ch in p[:7]:
            if ch in nm: cells += f'<div class="vp {ch}">{nm[ch][0]}<em>{nm[ch][1]}</em></div>'
            elif ch == "x": cells += '<div class="vp x"></div>'
            else: cells += '<div class="vp t">Tatil</div>'
        rows += f'<div class="vr"><div><b>{n}</b><small>{bo}</small></div>{cells}</div>'
    hand = ('<svg viewBox="0 0 24 24" width="62" height="62" aria-hidden="true"><path d="M8.2 11.2V5.4a1.6 1.6 0 0 1 3.2 0v4.4l5.5 1.1a2.4 2.4 0 0 1 1.9 2.8l-.8 4.3a3.4 3.4 0 0 1-3.3 2.8H11a3.4 3.4 0 0 1-2.7-1.3L4.7 14.9a1.5 1.5 0 0 1 2.2-2l1.3 1.2z" fill="#fff" stroke="#16163A" stroke-width="1.5" stroke-linejoin="round"/></svg>')
    b = (f'<div class="bar" style="left:640px;top:520px;width:700px;background:{SB}"></div><div class="bar" style="left:760px;top:640px;width:700px;background:{AK}"></div>'
         f'<div class="bar" style="left:880px;top:760px;width:700px;background:{GC}"></div>')
    b += logo("navy") + tag("VARDİYA PLANLAMA", "#FFC83D")
    b += head("Vardiya planı:", "sürükle, bırak.")
    b += f'<div class="abs sub" style="left:64px;top:{TOP+366}px;width:640px;font-size:29px">Haftanın vardiyasını çizelgede <b>fareyle yerleştirin.</b></div>'
    b += (f'<div class="vg" style="left:44px;top:800px;width:992px"><div class="vg-h"><b>Vardiya Planlama <span>· 30 Kas – 6 Ara</span></b>'
          f'<div class="nav"><i>‹</i><i>Hafta</i><i>›</i></div></div>{rows}</div>')
    b += f'<div class="drag" style="left:520px;top:1150px">A<em>15–23</em></div><div class="abs" style="left:610px;top:1196px;transform:rotate(-10deg)">{hand}</div>'
    b += f'<div class="lg" style="left:64px;top:1384px"><span><i style="background:{SB}"></i>Sabah 07–15</span><span><i style="background:{AK}"></i>Akşam 15–23</span><span><i style="background:{GC}"></i>Gece 23–07</span></div>'
    b += cta("#16163A")
    return page(css, b)

# ============================================================== S0 — Kapak: hepsi bir arada (lacivert + renkli karolar)
def s0():
    css = """
.cv { color:#fff; background:
  radial-gradient(820px 660px at 100% 0%, rgba(90,130,255,.40), transparent 62%),
  radial-gradient(760px 700px at 0% 100%, rgba(255,160,60,.22), transparent 62%),
  radial-gradient(rgba(255,255,255,.09) 1.3px, transparent 1.6px) 0 0/24px 24px,
  linear-gradient(180deg,#14234F,#0A1330); }
.grad { background-image:linear-gradient(90deg,#FFC46B,#FF7EB0,#9DB4FF); -webkit-background-clip:text; background-clip:text; color:transparent; }
.tag { background:rgba(255,255,255,.10); border:2px solid rgba(255,255,255,.4); color:#fff; }
.g { position:absolute; left:48px; right:48px; top:700px; display:grid; grid-template-columns:1fr 1fr; gap:14px; }
.cl { position:relative; height:140px; border-radius:26px; overflow:hidden; display:flex; align-items:center; box-shadow:0 18px 36px rgba(0,6,40,.4); }
.cl .v { flex:none; width:170px; height:100%; display:grid; place-items:center; position:relative; overflow:hidden; }
.cl .x { padding:0 12px 0 16px; min-width:0; }
.cl b { display:block; font-size:25px; line-height:1.12; font-weight:700; }
.cl span { display:block; font-size:16.5px; font-weight:600; opacity:.85; margin-top:4px; line-height:1.2; }
.cl .v img { width:100%; height:100%; object-fit:cover; display:block; }
.cta { background:linear-gradient(95deg,#FFC46B,#FF7EB0 60%,#9DB4FF); color:#0A1330; box-shadow:0 20px 50px rgba(255,126,176,.28); } .cta .go { background:#0A1330; }
"""
    def cl(bg, fg, vis, a, bb): return f'<div class="cl" style="background:{bg};color:{fg}"><div class="v">{vis}</div><div class="x"><b>{a}</b><span>{bb}</span></div></div>'
    vf = (f'<div style="position:relative;width:104px;height:104px;display:grid;place-items:center">{qr_svg(78)}'
          '<i style="position:absolute;left:0;top:0;width:26px;height:26px;border:5px solid #C6FF3D;border-right:0;border-bottom:0;border-radius:8px 0 0 0"></i>'
          '<i style="position:absolute;right:0;bottom:0;width:26px;height:26px;border:5px solid #C6FF3D;border-left:0;border-top:0;border-radius:0 0 8px 0"></i></div>')
    pin = '<svg viewBox="-40 -56 80 92" width="78" height="90"><circle r="26" cy="6" fill="rgba(255,107,94,.3)"/><path d="M0,-46 C-19,-46 -30,-32 -30,-17 C-30,4 0,26 0,26 C0,26 30,4 30,-17 C30,-32 19,-46 0,-46z" fill="#FF6B5E" stroke="#fff" stroke-width="5"/><circle cy="-18" r="10" fill="#fff"/></svg>'
    mph = ('<div style="width:74px;height:118px;border-radius:16px;background:#06080E;padding:5px"><div style="height:100%;border-radius:12px;background:#F3F6F5;overflow:hidden">'
           '<div style="height:46px;background:linear-gradient(140deg,#1FCB87,#0E9F95)"></div><div style="display:flex;gap:4px;margin:6px 6px 0"><i style="flex:1;height:18px;border-radius:6px;background:#12B76A"></i><i style="flex:1;height:18px;border-radius:6px;background:#F0584B"></i></div>'
           '<div style="margin:6px;height:9px;border-radius:5px;background:#D9E2DF"></div><div style="margin:0 6px;height:9px;border-radius:5px;background:#D9E2DF;width:60%"></div></div></div>')
    num = '<div style="font-family:Brico;font-weight:800;font-stretch:75%;font-size:58px;line-height:1;color:#67E8F9">49<span style="display:inline;font-size:26px;color:#8E9BC4;opacity:1">/52</span></div>'
    dq = f'<div style="position:relative">{qr_svg(92, fg="#3A0915")}<i style="position:absolute;right:-16px;top:-14px;width:44px;height:44px;border-radius:50%;background:#F2B544;color:#3A0915;display:grid;place-items:center;font:800 22px Brico;font-style:normal">10</i></div>'
    stm = '<div style="border:5px solid #D62839;border-radius:12px;color:#D62839;padding:8px 10px;transform:rotate(-9deg);font:800 21px/1 Brico;font-stretch:75%;text-align:center;background:#fff">İZNE<br>AKTARILDI</div>'
    brs = ('<div style="width:120px;display:flex;flex-direction:column;gap:9px">' + "".join(
        f'<div style="height:16px;border-radius:6px;background:rgba(255,255,255,.28);position:relative"><i style="position:absolute;left:{l}%;width:{w}%;top:0;bottom:0;border-radius:6px;background:{c}"></i></div>'
        for l, w, c in [(8, 40, "#FFE9A8"), (36, 34, "#fff"), (20, 52, "#FFE9A8"), (58, 30, "#fff")]) + '</div>')
    vps = ('<div style="display:grid;grid-template-columns:repeat(3,34px);gap:6px">' + "".join(
        f'<i style="height:30px;border-radius:8px;background:{c};display:grid;place-items:center;font:700 15px Plex;font-style:normal;color:{t}">{x}</i>'
        for x, c, t in [("S", "#FFC83D", "#4A3300"), ("S", "#FFC83D", "#4A3300"), ("A", "#FF7A45", "#fff"), ("A", "#FF7A45", "#fff"), ("G", "#3B3FBF", "#fff"), ("S", "#FFC83D", "#4A3300"), ("G", "#3B3FBF", "#fff"), ("G", "#3B3FBF", "#fff"), ("A", "#FF7A45", "#fff")]) + '</div>')
    tiles = [
        cl("#15181C", "#fff", vf, "QR ile giriş-çıkış", "Konum, sahte GPS ve saat kontrolü"),
        cl("#0A4A54", "#fff", pin, "Saha Personeli Modu", "Konumun adıyla kayıt"),
        cl("#DFF8EC", "#06392A", mph, "Personel Mobil", "Giriş-çıkış, izin, avans"),
        cl("#0C1126", "#fff", num, "Yönetici Mobil", "Anlık devam durumu"),
        cl("#6A1228", "#fff", f'<div style="background:#fff;padding:9px;border-radius:12px">{dq}</div>', "Dinamik QR Kod", "10 saniyede bir yenilenir"),
        cl("#FF7A1F", "#0B1230", f'<img src="file://{D}/patron_ekrani.png">', "Patron Ekranı", "Fabrikanın anlık durumu"),
        cl("#F4EEE2", "#14213D", stm, "SGK Raporları", "e-Vizite’den izne aktarım"),
        cl("#1A36DA", "#fff", f'<img src="file://{D}/servis_harita.png" style="object-position:62% 40%">', "Servis Planlama", "Otomatik atama ve güzergâh"),
        cl("#0E9FAE", "#fff", brs, "Yıllık İzin Planlama", "Bütün yıl tek çizelgede"),
        cl("#FBFAF6", "#16163A", vps, "Vardiya Planlama", "Sürükle-bırak çizelge"),
    ]
    b = logo("white") + tag("PDKS · PUANTAJ · İK · MOBİL", "#FFC46B")
    b += head("nilSOFT PDKS’de", "neler var?", size=124)
    b += f'<div class="abs sub" style="left:64px;top:{TOP+352}px;width:900px;font-size:29px;color:#C9D4F5">Giriş-çıkıştan servis güzergâhına; <b style="color:#fff">İK’nın işini kolaylaştıran modüller tek programda.</b></div>'
    b += f'<div class="g">{"".join(tiles)}</div>'
    b += cta("#FFC46B")
    return page(css, b)

STORIES2 = {"s6": ("06_patron_ekrani", s6), "s7": ("07_sgk_raporlari", s7), "s8": ("08_servis_planlama", s8),
            "s9": ("09_yillik_izin_planlama", s9), "s10": ("10_vardiya_planlama", s10), "s0": ("00_kapak", s0)}
