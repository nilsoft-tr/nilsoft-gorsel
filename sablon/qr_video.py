# -*- coding: utf-8 -*-
"""nilSOFT PDKS — "QR'ın fotoğrafını atsana" dikey reklam videosu (1080x1920, 30 fps, 18 sn).
Kullanım:  python3 qr_video.py kare 3.4 9 12.8   -> kontrol kareleri (kare_*.jpg)
           python3 qr_video.py video              -> qr_fotografi_video.mp4 (ses dahil)"""
import os, sys, subprocess, math, wave, struct
import numpy as np
import qrcode
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
F = "/tmp/fonts2"
LOGO = "/home/claude/nilsoft-gorsel/sablon/logo_white.png"
W, H, FPS, DUR = 1080, 1920, 30, 18.0

def qr_svg(size, data, fg="#0B0D12", bg="#fff", quiet=2, extra=""):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(data); q.make()
    m = q.get_matrix(); n = len(m)
    r = "".join(f'<rect x="{x}" y="{y}" width="1.03" height="1.03"/>' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg {extra} viewBox="{-quiet} {-quiet} {n+2*quiet} {n+2*quiet}" width="{size}" height="{size}" shape-rendering="crispEdges" style="display:block">'
            f'<rect x="{-quiet}" y="{-quiet}" width="{n+2*quiet}" height="{n+2*quiet}" fill="{bg}"/><g fill="{fg}">{r}</g></svg>')

QA = "https://nilyazilim.com.tr/?q=0802-30"
QB = "https://nilyazilim.com.tr/?q=0802-40-yeni"
CHECK = lambda c, s=26, w=3: f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
ARROW = lambda c, s=42: f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg>'
SPARK = lambda c, s=20: f'<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M12 1.5c.6 5.3 3.2 7.9 8.5 8.5-5.3.6-7.9 3.2-8.5 8.5-.6-5.3-3.2-7.9-8.5-8.5 5.3-.6 7.9-3.2 8.5-8.5z" fill="{c}"/></svg>'

CSS = f"""
@font-face {{ font-family:"Brico"; src:url("file://{F}/Bricolage.ttf"); font-weight:200 800; font-stretch:75% 100%; }}
@font-face {{ font-family:"Plex"; src:url("file://{F}/PlexSans.ttf"); font-weight:100 700; font-stretch:85% 100%; }}
@font-face {{ font-family:"PlexMono"; src:url("file://{F}/PlexMono-SemiBold.ttf"); font-weight:600; }}
@font-face {{ font-family:"Kaushan"; src:url("file://{F}/KaushanScript.ttf"); }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
html,body {{ width:1080px; height:1920px; overflow:hidden; background:#07090B; }}
#cv {{ position:relative; width:1080px; height:1920px; overflow:hidden; font-family:"Plex",sans-serif; color:#fff;
  background:radial-gradient(rgba(255,255,255,.05) 1.3px, transparent 1.6px) 0 0/24px 24px, linear-gradient(180deg,#12161B,#07090B); }}
.abs {{ position:absolute; }}
.layer {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
.hd {{ font-family:"Brico"; font-weight:800; font-stretch:75%; letter-spacing:-.012em; line-height:.92; white-space:nowrap; }}
.tag {{ display:inline-flex; align-items:center; gap:12px; border-radius:999px; font-weight:700; letter-spacing:.12em; white-space:nowrap; font-size:21px; padding:12px 24px;
  background:rgba(255,255,255,.08); border:2px solid rgba(255,255,255,.35); }}
.g1 {{ color:#4ADE80; }}
/* sahne 1 — sohbet */
.bb {{ position:absolute; border-radius:40px; padding:24px 34px 18px; font-size:43px; line-height:1.2; font-weight:600; box-shadow:0 26px 54px rgba(0,0,0,.5); white-space:nowrap; transform-origin:left bottom; }}
.bb small {{ display:block; text-align:right; font-size:21px; font-weight:600; opacity:.55; margin-top:4px; }}
.bb.in {{ left:58px; background:#fff; color:#12161B; border-bottom-left-radius:8px; }}
.bb.out {{ right:58px; background:#1FA855; color:#fff; border-bottom-right-radius:8px; display:flex; align-items:center; gap:24px; padding:22px 32px 22px 22px; transform-origin:right bottom; }}
.bb.out .q {{ position:relative; flex:none; background:#fff; border-radius:18px; padding:10px; }}
.qx {{ position:absolute; inset:0; display:grid; place-items:center; }}
.typ {{ position:absolute; left:58px; background:#fff; border-radius:40px; border-bottom-left-radius:8px; padding:30px 34px; display:flex; gap:12px; box-shadow:0 20px 44px rgba(0,0,0,.45); }}
.typ i {{ width:17px; height:17px; border-radius:50%; background:#9AA3AD; display:block; }}
.tape {{ position:absolute; left:-140px; width:1400px; height:112px; background:#EF4444; display:flex; align-items:center; gap:36px; padding-left:36px;
  font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:64px; letter-spacing:.03em; white-space:nowrap; box-shadow:0 24px 46px rgba(0,0,0,.5); }}
.tape i {{ font-style:normal; opacity:.55; }}
.sub {{ font-size:34px; line-height:1.3; font-weight:500; color:#C8D0D8; }}
.sub b {{ color:#fff; font-weight:700; }}
/* sahne 3 — tablet */
.tb {{ position:absolute; background:#0B0B0F; border-radius:42px; padding:18px; box-shadow:0 60px 110px rgba(0,0,0,.7), inset 0 0 0 2px rgba(255,255,255,.12); }}
.tb-s {{ display:flex; width:100%; height:100%; border-radius:26px; overflow:hidden; }}
.tb-q {{ position:relative; flex:none; width:52%; background:#fff; color:#3A0915; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:16px; }}
.tb-q .cap {{ font-size:19px; font-weight:700; letter-spacing:.14em; }}
.qwrap {{ position:relative; width:350px; height:350px; }}
.qwrap > div {{ position:absolute; inset:0; }}
.tb-p {{ flex:1; background:linear-gradient(160deg,#7A1530,#4E0D1E); display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }}
.tb-p .f {{ font-size:27px; font-weight:700; letter-spacing:.06em; }}
.tb-p .l {{ font-size:18px; color:#EBC9CF; font-weight:600; margin-top:2px; }}
.tb-p .c {{ font-family:"PlexMono"; font-size:58px; margin-top:16px; }}
.tb-p .n {{ margin-top:10px; font-size:17px; color:#EBC9CF; font-weight:600; }}
.who {{ margin-top:16px; display:inline-flex; align-items:center; gap:9px; background:rgba(255,255,255,.14); border-radius:999px; padding:10px 18px; font-size:18px; font-weight:700; white-space:nowrap; }}
.pol {{ position:absolute; background:#fff; padding:16px 16px 54px; border-radius:8px; box-shadow:0 30px 60px rgba(0,0,0,.6); }}
.pol .cap {{ position:absolute; left:0; right:0; bottom:10px; text-align:center; font-family:"Kaushan"; font-size:27px; color:#334; white-space:nowrap; }}
.stamp {{ position:absolute; border:8px solid #EF4444; border-radius:18px; color:#EF4444; padding:6px 22px 4px; background:rgba(255,255,255,.88);
  font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:66px; letter-spacing:.04em; white-space:nowrap; box-shadow:inset 0 0 0 4px #fff, inset 0 0 0 7px #EF4444; }}
/* son kart */
#end {{ background:radial-gradient(900px 700px at 100% 0%, rgba(255,255,255,.35), transparent 60%), #4ADE80; color:#07090B; }}
.chk {{ display:inline-flex; align-items:center; gap:14px; border-radius:999px; font-weight:700; white-space:nowrap; font-size:32px; padding:16px 28px 16px 20px; background:#07090B; color:#fff; }}
.cta {{ position:absolute; left:60px; right:60px; height:124px; border-radius:36px; background:#07090B; color:#fff; display:flex; align-items:center; justify-content:space-between; padding:0 22px 0 40px; box-shadow:0 26px 60px rgba(0,40,10,.35); }}
.cta .t {{ font-family:"Brico"; font-weight:800; font-stretch:75%; font-size:60px; line-height:1; color:#4ADE80; }}
.cta .s {{ font-size:23px; font-weight:600; margin-top:6px; white-space:nowrap; }}
.cta .go {{ width:84px; height:84px; border-radius:50%; background:#4ADE80; display:grid; place-items:center; }}
"""

def ring_static():
    ticks = "".join(f'<line class="tk" x1="50" y1="5" x2="50" y2="{11 if i % 5 else 15}" stroke="#fff" stroke-width="{2.2 if i % 5 else 3.2}" stroke-linecap="round" transform="rotate({i*6} 50 50)" style="opacity:.25"/>' for i in range(60))
    return (f'<svg viewBox="0 0 100 100" width="236" height="236" style="display:block">{ticks}<circle cx="50" cy="50" r="33" fill="#4ADE80"/>'
            '<text x="50" y="58" text-anchor="middle" font-family="Brico" font-weight="800" font-size="34" fill="#07090B">10</text>'
            '<text x="50" y="71" text-anchor="middle" font-family="Plex" font-weight="700" font-size="9" letter-spacing="1.4" fill="#07090B">SANİYE</text></svg>')

def html():
    dt = '<svg viewBox="0 0 30 18" width="34" height="20" style="vertical-align:-3px;margin-left:8px"><path d="M2 10l5 5L17 4" fill="none" stroke="#BFF5D2" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><path id="dt2" d="M12 14l1.5 1.5L24 4" fill="none" stroke="#BFF5D2" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="opacity:0"/></svg>'
    xmark = '<svg viewBox="0 0 24 24" width="110" height="110"><path d="M5 5l14 14M19 5L5 19" stroke="#EF4444" stroke-width="3.6" stroke-linecap="round"/></svg>'
    tape = "ARTIK İŞE YARAMAZ <i>✕</i> " * 4
    s1 = f'''
<div id="s1" class="layer"><div id="sh1" class="layer">
  <div id="tag1" class="abs tag" style="left:60px;top:214px">{SPARK("#4ADE80")}TANIDIK GELDİ Mİ?</div>
  <div id="ty1" class="typ" style="top:440px"><i></i><i></i><i></i></div>
  <div id="b1" class="bb in" style="top:440px">Kapıdaki QR’ın fotoğrafını atsana<small>07:58</small></div>
  <div id="ty2" class="typ" style="top:586px"><i></i><i></i><i></i></div>
  <div id="b2" class="bb in" style="top:586px">Bugün evden giriş yapacağım<small>07:58</small></div>
  <div id="b3" class="bb out" style="top:736px"><span class="q"><div id="q3">{qr_svg(132, QA)}</div><div id="qx" class="qx" style="opacity:0">{xmark}</div></span><div>Al, gönderdim<small style="opacity:.8">07:59{dt}</small></div></div>
  <div id="tape" class="tape" style="top:962px">{tape}</div>
  <div id="h1a" class="abs hd" style="left:58px;top:1130px;font-size:132px">Kod 10 saniyede</div>
  <div id="h1b" class="abs hd g1" style="left:58px;top:1252px;font-size:132px">bir değişir.</div>
  <div id="ring1" class="abs" style="left:790px;top:1100px">{ring_static()}</div>
  <div id="sub1" class="abs sub" style="left:62px;top:1420px;width:960px">nilSOFT <b>Dinamik QR:</b> kapıdaki ekranda kod sürekli yenilenir.</div>
</div></div>'''
    ring = ('<svg viewBox="0 0 100 100" width="124" height="124"><circle cx="50" cy="50" r="41" fill="none" stroke="rgba(255,255,255,.2)" stroke-width="8"/>'
            '<circle id="rg" cx="50" cy="50" r="41" fill="none" stroke="#FFD98A" stroke-width="8" stroke-linecap="round" stroke-dasharray="100 258" transform="rotate(-90 50 50)"/>'
            '<text id="rn" x="50" y="63" text-anchor="middle" font-family="Brico" font-weight="800" font-size="40" fill="#fff">3</text></svg>')
    s3 = f'''
<div id="s3" class="layer" style="opacity:0"><div id="sh3" class="layer">
  <div id="tag3" class="abs tag" style="left:60px;top:214px;border-color:rgba(255,214,140,.6);background:rgba(255,220,150,.12);color:#FFECC7">{SPARK("#FFD98A")}nilSOFT DİNAMİK QR</div>
  <div id="h3a" class="abs hd" style="left:58px;top:330px;font-size:128px">Eski kod</div>
  <div id="h3b" class="abs hd" style="left:58px;top:448px;font-size:128px;color:#FFD98A">işe yaramaz.</div>
  <div id="tab" class="tb" style="left:56px;top:650px;width:968px;height:568px">
    <div class="tb-s">
      <div class="tb-q"><div id="qw" class="qwrap"><div id="qa">{qr_svg(350, QA, fg="#1A0A10")}</div><div id="qb" style="opacity:0">{qr_svg(350, QB, fg="#1A0A10")}</div></div><div class="cap">GİRİŞ – ÇIKIŞ İÇİN OKUTUN</div></div>
      <div class="tb-p"><img src="file://{LOGO}" style="width:76px;margin-bottom:10px"><div class="f">DEMO TEKSTİL</div><div class="l">Ana Kapı</div>
        <div id="clk" class="c">08:02:37</div><div style="margin-top:12px">{ring}</div><div class="n">saniye sonra yeni kod</div>
        <div id="who" class="who" style="opacity:0">{CHECK("#FFD98A", 22, 3.4)}Son okutan: Ayşe K.</div></div>
    </div>
  </div>
  <div id="pol" class="pol" style="left:84px;top:1290px;opacity:0"><div style="filter:grayscale(1) contrast(.9)">{qr_svg(236, QA)}</div><div class="cap">WhatsApp’tan gelen</div>
    <div id="stp" class="stamp" style="left:-14px;top:92px;opacity:0;transform:rotate(-14deg)">GEÇERSİZ</div></div>
  <div id="c3a" class="abs" style="left:430px;top:1330px;font-size:44px;font-weight:700;line-height:1.22;white-space:nowrap;opacity:0">Fotoğrafı paylaşılan<br><span style="color:#FFD98A">eski kod giriş yazmaz.</span></div>
</div></div>'''
    chips = [("Kod 10 saniyede bir yenilenir", 1), ("Son okutan kişi ekranda", 2), ("Konum ve sahte GPS kontrolü", 3)]
    ch = "".join(f'<div id="ch{i}" class="abs" style="left:60px;top:{810+(i-1)*104}px;opacity:0"><span class="chk">{CHECK("#4ADE80", 30, 3.4)}{t}</span></div>' for t, i in chips)
    end = f'''
<div id="end" class="layer" style="clip-path:inset(100% 0 0 0)">
  <div class="layer" style="background:radial-gradient(rgba(7,9,11,.10) 1.3px, transparent 1.6px) 0 0/24px 24px"></div>
  <div id="elogo" class="abs" style="left:60px;top:300px;opacity:0"><img src="file://{LOGO}" style="width:150px;filter:brightness(0)"></div>
  <div id="e1" class="abs hd" style="left:56px;top:500px;font-size:164px;opacity:0">nilSOFT PDKS</div>
  <div id="e2" class="abs" style="left:62px;top:680px;font-size:46px;font-weight:700;opacity:0;white-space:nowrap">Dinamik QR ile giriş-çıkış</div>
  {ch}
  <div id="ecta" class="cta" style="top:1170px;opacity:0"><div><div class="t">Ücretsiz demo</div><div class="s">Kendi verinizle canlı gösterim · 0 541 796 58 10</div></div><div id="ego" class="go">{ARROW("#07090B")}</div></div>
  <div id="eurl" class="abs" style="left:62px;top:1336px;font-size:42px;font-weight:700;opacity:0;white-space:nowrap">nilyazilim.com.tr</div>
  <div class="abs" style="left:660px;top:1460px;opacity:.14;transform:rotate(12deg)">{qr_svg(420, QB, fg="#07090B", bg="transparent")}</div>
</div>'''
    logo = f'<div id="logo" class="abs" style="right:64px;top:200px"><img src="file://{LOGO}" style="width:140px;display:block"></div>'
    bg = ('<div id="gA" class="layer" style="background:radial-gradient(900px 760px at -5% 30%, rgba(34,197,94,.28), transparent 60%),radial-gradient(900px 760px at 105% 72%, rgba(239,68,68,.26), transparent 60%)"></div>'
          '<div id="gB" class="layer" style="opacity:0;background:radial-gradient(900px 760px at 50% 55%, rgba(255,205,120,.20), transparent 60%),radial-gradient(800px 700px at 100% 0%, rgba(255,90,110,.28), transparent 62%),linear-gradient(165deg,rgba(124,23,48,.85),rgba(58,9,21,.9))"></div>')
    return f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="cv">{bg}{s1}{s3}{logo}{end}</div><script>{JS}</script></body></html>'

JS = r"""
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), P=(t,a,b)=>C((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eb=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
function pop(id,t,a,dur=.34,from=.55,dy=36){const e=$(id),p=P(t,a,a+dur);e.style.opacity=C(p*3);e.style.transform=`translateY(${(1-eo(p))*dy}px) scale(${from+(1-from)*eb(p)})`;}
function rise(id,t,a,dur=.5,dy=80,rot=0){const e=$(id),p=eo(P(t,a,a+dur));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*dy}px) rotate(${rot}deg)`;}
function typing(id,t,a,b){const e=$(id);const o=P(t,a,a+.15)*(1-P(t,b-.08,b));e.style.opacity=o;e.style.display=o>0?'flex':'none';
  [...e.children].forEach((d,i)=>{d.style.transform=`translateY(${-10*Math.max(0,Math.sin((t-a)*10-i*1.0))}px)`});}
function shake(t,a,amp){if(t<a)return '';const d=1-P(t,a,a+.45);return `translate(${amp*d*Math.sin((t-a)*85)}px,${amp*.75*d*Math.cos((t-a)*67)}px)`;}
function pad(n){return String(n).padStart(2,'0')}
function render(t){
  // ---------- sahne 1-2: sohbet + bant + başlık
  const o1=eio(P(t,6.5,7.0)); $('s1').style.opacity=1-o1; $('s1').style.transform=`translateY(${-160*o1}px)`; $('s1').style.display=t>7.05?'none':'block';
  rise('tag1',t,.05,.4,24); typing('ty1',t,.3,1.0); pop('b1',t,1.0); typing('ty2',t,1.35,1.9); pop('b2',t,1.9); pop('b3',t,2.75,.36,.55,36);
  $('dt2').style.opacity=t>3.3?1:0;
  const tp=P(t,3.95,4.15); $('tape').style.opacity=tp>0?1:0; $('tape').style.transform=`translateX(${-1500*(1-eo(tp))}px) rotate(-4.5deg)`;
  $('qx').style.opacity=P(t,4.18,4.3); $('q3').style.filter=`grayscale(${P(t,4.18,4.4)}) opacity(${1-.45*P(t,4.18,4.4)})`;
  $('sh1').style.transform=shake(t,4.15,18);
  rise('h1a',t,4.7,.5,90); rise('h1b',t,4.95,.5,90); pop('ring1',t,5.05,.45,.4,0);
  const lit=Math.floor(60*P(t,5.2,6.3)); document.querySelectorAll('.tk').forEach((k,i)=>k.style.opacity=i<lit?.95:.25);
  rise('sub1',t,5.55,.5,40);
  $('gA').style.opacity=1-eio(P(t,6.6,7.3));
  // ---------- sahne 3: tablet
  const in3=P(t,6.85,7.15); $('s3').style.opacity=in3*(1-P(t,13.95,14.1)); $('s3').style.display=t<6.8||t>14.15?'none':'block';
  $('gB').style.opacity=eio(P(t,6.6,7.3))*(1-P(t,14.0,14.2));
  rise('tag3',t,6.95,.4,24); rise('h3a',t,7.0,.5,90); rise('h3b',t,7.25,.5,90);
  const tb=eo(P(t,7.15,7.8)); $('tab').style.opacity=C(tb*2); $('tab').style.transform=`translateY(${(1-tb)*520}px) rotate(${-2+(1-tb)*6}deg)`;
  const S=10.6; let rem=t<S?(S-t):10-((t-S)%10); const disp=Math.min(10,Math.ceil(rem-1e-6));
  $('rn').textContent=disp; $('rg').setAttribute('stroke-dasharray',`${(rem/10*257.6).toFixed(1)} 258`);
  const sec=8*3600+2*60+40+Math.floor(t-S); $('clk').textContent=`${pad(Math.floor(sec/3600))}:${pad(Math.floor(sec/60)%60)}:${pad(sec%60)}`;
  const f=P(t,S,S+.32); if(f<.5){$('qa').style.opacity=1;$('qa').style.transform=`scaleX(${1-2*f})`;$('qb').style.opacity=0;}
  else{$('qa').style.opacity=0;$('qb').style.opacity=1;$('qb').style.transform=`scaleX(${2*f-1})`;}
  const fl=1-P(t,S,S+.6); $('qw').style.filter=t>=S?`drop-shadow(0 0 ${40*fl}px rgba(255,200,90,${.9*fl}))`:'none';
  const pd=eo(P(t,10.95,11.35)); $('pol').style.opacity=C(pd*3); $('pol').style.transform=`translateY(${-420*(1-pd)}px) rotate(${-8-14*(1-pd)}deg)`;
  const sp=P(t,11.4,11.55); $('stp').style.opacity=sp>0?1:0; $('stp').style.transform=`rotate(-14deg) scale(${2.3-1.3*eo(sp)})`;
  $('sh3').style.transform=shake(t,11.5,10);
  rise('c3a',t,11.75,.5,40);
  pop('who',t,12.4,.35,.6,10);
  // ---------- son kart
  const w=eio(P(t,13.6,14.05)); $('end').style.clipPath=`inset(${(100*(1-w)).toFixed(2)}% 0 0 0)`; $('logo').style.opacity=1-P(t,13.6,13.8);
  rise('elogo',t,14.0,.4,30); rise('e1',t,14.1,.55,110); rise('e2',t,14.35,.5,60);
  pop('ch1',t,14.6,.34,.7,24); pop('ch2',t,14.78,.34,.7,24); pop('ch3',t,14.96,.34,.7,24);
  pop('ecta',t,15.25,.4,.8,40); rise('eurl',t,15.5,.45,30);
  const pu=t>15.8?1+.07*Math.sin((t-15.8)*6.2):1; $('ego').style.transform=`scale(${pu})`;
}
"""

def synth(path):
    sr = 44100; n = int(DUR * sr); a = np.zeros(n)
    rng = np.random.default_rng(7)
    def add(t0, sig):
        i = int(t0 * sr); j = min(n, i + len(sig)); a[i:j] += sig[:j - i]
    def tone(f, dur, dec, amp, f2=None):
        tt = np.arange(int(dur * sr)) / sr
        fr = f if f2 is None else f + (f2 - f) * tt / dur
        ph = 2 * np.pi * np.cumsum(fr) / sr
        return amp * np.sin(ph) * np.exp(-dec * tt) * np.minimum(1, tt * 400)
    def noise(dur, amp, smooth=8, shape="sin"):
        k = int(dur * sr); x = rng.standard_normal(k)
        x = np.convolve(x, np.ones(smooth) / smooth, mode="same")
        env = np.sin(np.pi * np.arange(k) / k) ** 2 if shape == "sin" else np.exp(-np.arange(k) / sr * 30)
        return amp * x * env
    pop = lambda f, amp=.32: tone(f, .16, 28, amp, f * .82)
    add(1.0, pop(880)); add(1.9, pop(880)); add(2.75, pop(1240, .3) + 0)
    add(3.88, noise(.32, .5, 6)); add(4.15, tone(62, .6, 7, .9, 44) + np.pad(noise(.06, .7, 2, "exp"), (0, int(.54 * sr))))
    add(4.7, noise(.35, .18, 14)); add(5.05, pop(660, .22))
    for k in range(4, 61, 4): add(5.2 + 1.1 * k / 60, tone(2400, .03, 120, .07))
    add(6.55, noise(.5, .3, 20))
    for s in (7.6, 8.6, 9.6): add(s, tone(1900, .05, 90, .22))
    add(10.6, tone(660, .7, 5, .2) + tone(990, .7, 5, .16) + tone(1320, .7, 6, .08))
    add(10.9, noise(.4, .3, 10)); add(11.42, tone(58, .5, 8, .8, 40) + np.pad(noise(.05, .6, 2, "exp"), (0, int(.45 * sr))))
    add(12.4, pop(1100, .22))
    add(13.55, noise(.55, .38, 16)); add(14.1, tone(220, .5, 6, .25, 330))
    for s, fq in ((14.6, 700), (14.78, 800), (14.96, 940)): add(s, pop(fq, .18))
    add(15.25, pop(520, .26))
    a = a / max(1e-9, np.abs(a).max()) * .85
    a = np.convolve(a, np.ones(3) / 3, mode="same")
    pcm = (a * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "kare"
    hp = os.path.join(D, "qr_video.html"); open(hp, "w", encoding="utf-8").write(html())
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto("file://" + hp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        if mode == "kare":
            for ts in sys.argv[2:]:
                pg.evaluate(f"render({float(ts)})")
                pg.screenshot(path=os.path.join(D, f"kare_{ts}.jpg"), type="jpeg", quality=92)
            return
        tmp = os.path.join(D, "_v.tmp.mp4"); vid = os.path.join(D, "_v.mp4")
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        N = int(DUR * FPS)
        for i in range(N):
            pg.evaluate(f"render({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); rc = ff.wait(); br.close()
        if rc != 0: sys.exit("ffmpeg hata " + str(rc))
        os.replace(tmp, vid)
    wav = os.path.join(D, "_ses.wav"); synth(wav)
    out = os.path.join(D, "qr_fotografi_video.tmp.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    os.replace(out, os.path.join(D, "qr_fotografi_video.mp4"))

if __name__ == "__main__":
    main()
