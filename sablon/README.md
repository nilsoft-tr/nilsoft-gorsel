# nilSOFT Instagram tasarım şablonu

Seminer davetiyesiyle aynı görsel dil: lacivert `#0E1B3D` zemin, amber `#F2B33D` vurgu,
Bricolage Grotesque (başlık) + IBM Plex Sans (gövde) + IBM Plex Mono (saat/rakam).
Ürün panelleri programın açık temasından: mürekkep `#182133`, gri-mavi `#556075`, çizgi `#D3D9E3`, ürün mavisi `#2456C8`.

- Gönderi: 1080x1350 (4:5), `.card.post`
- Hikâye: 1080x1920 (9:16), `.card.story` — üst 190 px ve alt 280 px Instagram arayüzü için boş kalır
- Ürün kartlarının alt bandı: "Ücretsiz demo" + nilyazilim.com.tr / 0 541 796 58 10

## Çalıştırma
```
mkdir -p /tmp/fonts2 && cd /tmp/fonts2
B=https://raw.githubusercontent.com/google/fonts/main/ofl
curl -sfL -o Bricolage.ttf "$B/bricolagegrotesque/BricolageGrotesque%5Bopsz,wdth,wght%5D.ttf"
curl -sfL -o PlexSans.ttf "$B/ibmplexsans/IBMPlexSans%5Bwdth,wght%5D.ttf"
curl -sfL -o PlexMono-Medium.ttf "$B/ibmplexmono/IBMPlexMono-Medium.ttf"
curl -sfL -o PlexMono-SemiBold.ttf "$B/ibmplexmono/IBMPlexMono-SemiBold.ttf"
```
Sonra `build.py` içindeki kart fonksiyonlarını örnek alıp yeni kart yaz; Playwright (Python) ile işle.
`build.py` içindeki seminer işleri, başka bir tasarım tuvalinden okunan dosyalara bağlı; yeni kartlarda o kısım gerekmez.
Kartı yayına koymadan önce PNG'yi açıp taşma, çakışma ve font yüklenmesini kontrol et.

## v3 — Kampanya tarzı (24.11.2026'dan itibaren ASIL ŞABLON budur)
Mustafa'nın geri bildirimi: "renkler vs hepsi birbirinin aynısı, senden çıktığı belli oluyor; farklı farklı ve alımlı yap."
Referans: `ornekler/` klasöründeki kendi hikâye reklamları. Örnek kod: `sablon/kampanya.py` (A = zümrüt gece, B = krem-bordo).

Kurallar:
- **Her gönderi ayrı renk dünyası.** Arka arkaya iki gönderide aynı palet olmaz. Palet havuzu: zümrüt gece (yeşil + nane→sarı), krem + bordo/mercan, gece mavisi + turuncu, mor + sarı, petrol + mercan, antrasit + neon yeşil, bordo + altın. Lacivert-amber "kurumsal" kart yalnız arada bir.
- **Yerleşim de değişir.** Arketipler: 3B eğik ekran + telefon kolajı; "önce → sonra" akışı (iki kart + kesik ok); dev rakam / istatistik; tek telefon kahraman; çip ızgarası + büyük ürün ekranı.
- Başlık: Bricolage Grotesque 800, `font-stretch:75%` (dar), 110–136 px, 2–3 satır; bir satır degrade dolgulu; altına el çizimi çift çizgi.
- El yazısı vurgu (Kaushan Script) bir kısa ifade için: "rota hazır!", "e-Vizite'ye girmeden!", "daha ötesi".
- Noktalı doku (24 px ızgara) + köşelerde yumuşak ışık.
- Gerçek logo: `sablon/logo_white.png` (koyu zemin), `sablon/logo_navy.png` (açık zemin), sağ üst.
- Yüzen beyaz etiketler (ikonlu), "YENİ MODÜL" hapı, özellik çipleri (tik işaretli hap), en altta büyük degrade "Ücretsiz demo" bandı + yuvarlak ok butonu; alt satır: "Kendi verinizle canlı gösterim · 0 541 796 58 10".
- Mümkünse `ekran/` klasöründeki gerçek ekran görüntülerini kullan (eğik, gölgeli). Çizim panel sadece gerçek görüntü yoksa.
- Yerel detay: Denizli semt adları (Sırakapılar, Bağbaşı, Gerzele, Kınıklı, Çamlaraltı), tekstil bölümleri (Dokuma, Konfeksiyon, Boyahane).
- Fontlar: yukarıdakilere ek `curl -sfL -o /tmp/fonts2/KaushanScript.ttf "$B/kaushanscript/KaushanScript-Regular.ttf"`.

## Gerçek ekran görüntüsü kullanımı (24.11.2026)
`ekran/` klasöründe Mustafa'nın gönderdiği gerçek ekranlardan kesilmiş görseller durur (ör. `ekran/servis_planlama_harita.png`).
Örnek kullanım: `sablon/servis_v3.py` (eğik, beyaz çerçeveli gerçek harita + günlük liste kâğıdı + yüzen etiket).
Kesim kuralı: personel adresi, telefon, TC gibi kişisel alanlar görselde kalmaz; harita kullanılıyorsa "© OpenStreetMap katkıcıları" yazısı görünür kalır.
Mustafa'nın vurgulanmasını istediği ifadeler (Servis Planlama): "Otomatik personel ataması", "Haritada otomatik güzergâh".

## Yıllık İzin Planlama kartı (27.11.2026) ve palet günlüğü
`sablon/izin_v3.py`: mor gece + güneş sarısı; başlık soru kalıbında ("2027 izin planınız hazır mı?"), kahraman görsel Haz–Eyl yıl çizelgesi (çizim) + "Uyarılar" kartı.
Çizelge çizimdir; Mustafa gerçek ekran görüntüsünü gönderince `ekran/` altına kırpılıp `.gp` bloğunun yerine konur.
Modülün doğrulanmış özellikleri (yalnız bunlar yazılır): sürükle-bırak yıl çizelgesi, bölüm sınırı (kişi ya da %), hakkından fazla plan ve 10 gün kuralı (İş K. md. 56) uyarıları, toplu plan (yaz kapanışı, bayram arası), onay, planı izne çevirme (plan puantajı ve bakiyeyi etkilemez), izin kurulu için imza alanlı Excel çizelgesi.

Palet günlüğü (arka arkaya aynı palet kullanma, yenisini buraya ekle):
- 25.11 Servis Planlama: zümrüt gece
- 26.11 SGK Raporları: krem + bordo
- 27.11 Yıllık İzin Planlama: mor + güneş sarısı
- 30.11 Hepsi tek PDKS'de: sarı-siyah (reklam görseli)
- 02.12 Uyarı Zili: gece mavisi + turuncu/pembe alarm ışığı; dev 3B zil + bildirim yığını (`sablon/zil_v3.py`)
- 04.12 Hepsi tek PDKS'de: açık zemin, merkez şeması (reklam görseli)
- 07.12 Ay sonu kapanışı: petrol + mercan; sihirbaz penceresi (6 adım) + 6/6 halkası (`sablon/hafta_1207.py`)
- 09.12 Mobil QR + konum: antrasit + neon yeşil; tek telefon kahraman + yüzen etiketler (sahte GPS, sunucu saati, dinamik QR)
- 11.12 Yönetici Ekranı: bordo + altın; gerçek ekran görüntülü 3B TV + dev rakam (%97)
- 14.12 Görevli mesai / yol yardımı: kobalt + limon sarısı; önce→sonra akışı (görev kaydı → 4 ayrı kalem karosu) (`sablon/hafta_1214.py`)
- 16.12 İK ipucu "Yıllık izin kaç gün?": açık kum + petrol yeşili, mercan vurgu; dev rakam merdiveni 14/20/26 (İş K. md. 53) + bakiye şeridi
- 18.12 Cihaz + çoklu lokasyon: gece moru + magenta→turuncu; 3 adres kutusu → kesik çizgiler → "Son okutmalar" penceresi
- 21.12 İK ipucu "Kaç saat çalıştırabilirim?": domates kırmızısı + krem; karo ızgarası (45 / 11 / 270 / 7,5 / 11 saat + siyah nilSOFT karosu) (`sablon/hafta_1221.py`)
- 23.12 Kolay geçiş / veri taşıma: koyu zeytin + şeftali; Excel kâğıdı → "Excel'den Aktarım" eşleştirme penceresi + 3 adım
- 25.12 Personel kartı: açık lavanta + indigo→mercan; 3B eğik personel kartı (ay ısı haritası + zaman çizelgesi) + Ctrl+K arama çubuğu

## Sponsorlu reklam: "Hepsi tek bir PDKS'de" (27.11.2026)
`sablon/reklam_hepsi.py` üç ayrı tasarım üretir (her biri 4:5 gönderi + 9:16 hikâye), çıktılar `reklam/` klasöründe:
1. Aurora (koyu zemin, turuncu-pembe-mor ışık): Patron Ekranı görüntüsü (`ekran/patron_ekrani.png`, Mustafa'nın kendi reklamından kırpıldı) + puantaj aktarımı hapları + 3×5 modül ızgarası.
2. Sarı-siyah: yalnız tipografi, 3'erli hap satırları (aktarımlar siyah, modüller beyaz).
3. Açık zemin, merkez şeması: modüller renk kodlu gruplarla ortadaki nilSOFT PDKS'ye bağlanır.
Mustafa'nın verdiği liste: Luca, Link (online), Workcube, Logo, Netsis, Mikro aktarımı; Patron ekranı, Servis aracı planlama, Yıllık izin planlama, SGK raporu modülü, Vardiya planlama, Yıllık izin, Evrak, Eğitim, Zimmet, Yol yardımı, Yemekhane, Turnover, Personel mobil, Yönetici mobil, Dinamik QR kod.
Bunlar reklam görselidir; Mustafa sponsorlu olarak kendisi paylaşır, Metricool'a planlanmaz.

## "Hepsi tek bir PDKS'de" görsellerinin akışta kullanımı (Mustafa'nın isteği, 27.11.2026: "bunlardan da paylaş haftaya")
- Pzt 30.11.2026 10:00 gönderi + 13:00 hikâye: sarı-siyah (`reklam/hepsi_tek_pdks_2_sari_siyah_*`) — planlandı.
- Cum 04.12.2026 10:00 gönderi + 13:00 hikâye: merkez şeması, açık zemin (`reklam/hepsi_tek_pdks_3_merkez_semasi_*`) — planlandı.
- Aurora (`reklam/hepsi_tek_pdks_1_aurora_*`) akışta henüz kullanılmadı; Mustafa isterse sonraki haftalardan birinde kullanılır.
Bu hafta (30.11–04.12) haftalık göreve yalnız Çarşamba kalır; o gün "hepsi tek PDKS'de" konusu tekrarlanmaz, tek bir modül anlatılır ve sarı ile açık zemin dışında bir palet seçilir.

## Modül hikâye serisi (29.11.2026) — `hikaye_seri/`
Mustafa'nın isteği: "Instagram için daha da değişik şeyler; her modül resmiyle birlikte hikâye olarak." 11 kare (1080x1920), her biri ayrı renk ve düzende:
00 kapak (lacivert, renkli karolar) · 01 QR ile giriş-çıkış (antrasit + neon yeşil; konum, sahte GPS, saat değiştirme kontrolü) · 02 Saha Personeli Modu (petrol + mercan; konumun adıyla kayıt) · 03 Personel Mobil (açık mint) · 04 Yönetici Mobil (gece mavisi + camgöbeği) · 05 Dinamik QR (bordo + altın; 10 sn'de bir yenilenir) · 06 Patron Ekranı (turuncu; gerçek ekran) · 07 SGK Raporları (kâğıt + kırmızı mühür) · 08 Servis Planlama (kobalt + sarı; gerçek harita) · 09 Yıllık İzin Planlama (turkuaz + kum) · 10 Vardiya Planlama (açık zemin, üç vardiya rengi).
Kod: `sablon/hikaye_seri.py` + `sablon/seri2.py` (yanında `izin_v3.py`, logolar, `patron_ekrani.png`, `servis_harita.png` ve `pip install qrcode` gerekir). Telefon, tablet ve çizelge ekranları temsilî çizimdir; Mustafa gerçek ekran görüntüsü gönderirse onunla değiştirilir.
Bu kareler Mustafa onay vermeden planlanmaz; yalnız o isterse hikâye olarak (type STORY) yayınlanır.

## Sponsorlu reklam konseptleri (29.11.2026) — `reklam2/`
Mustafa'nın isteği: "görenin ilgisini çekip programı aldırtacak kadar güzel." Modül kartı değil, dert sorusuyla açılan tek mesajlı reklamlar. Her biri 9:16 hikâye (`*_hikaye.png`) ve 4:5 gönderi (`*_gonderi.png`; hikâyenin y=285..1635 kırpımı, önemli içerik 341..1590 arasında):
R1 "Kapıdaki QR'ın fotoğrafını atsana" → Dinamik QR, kod 10 saniyede bir değişir (sohbet balonları + kırmızı bant) ·
R2 "Puantaj hâlâ Excel'de mi?" → önce/sonra (bozuk tablo, yapışkan notlar → kendiliğinden hazır) ·
R3 "Servis listesi her sabah kriz mi?" → gerçek harita, yol levhası ·
R4 "Şu an içeride kaç kişi var?" → Patron Ekranı gerçek görüntü, dev rakam ·
R5 "Evden 'işyerindeyim' diyen var mı?" → sahte GPS ve saat kontrolü, ikaz bandı ·
R6 "Temmuzda herkes izinde. Üretim kimde?" → takvimde aynı hafta 5 kişi.
Kod: `sablon/reklam2.py` (hikaye_seri.py yardımcılarını kullanır; Caveat yazı tipi gerekir). Bunları Mustafa sponsorlu olarak kendisi paylaşır; o istemeden Metricool'a planlanmaz.
Reklam üslubu kuralı: önce müşterinin derdi (soru), sonra tek cümle çözüm, gerçek ekran varsa o, en altta "Ücretsiz demo". "Hile imkânsız" gibi kesin iddia yazılmaz.

## Dikey video (YouTube Shorts / Instagram Reels) — `video/` (05.12.2026)
İlk örnek: `video/2026-12-05_qr_fotografi_short.mp4` (1080x1920, 30 fps, 18 sn, AAC ses). Kod: `sablon/qr_video.py`.
Yöntem: tek HTML sayfa + saf `render(t)` fonksiyonu; Playwright her kareyi JPEG (kalite 92) olarak alır, ffmpeg'e boruyla verir (libx264, crf 18, veryfast, yuv420p); ses efektleri numpy ile sentezlenir (müzik yok), `-c:v copy` ile eklenir.
Akış: sohbet balonları (0–3 sn) → kırmızı "Artık işe yaramaz" bandı + sarsıntı (4 sn) → "Kod 10 saniyede bir değişir" → tablet QR ekranında geri sayım ve kodun değişmesi, eski fotoğrafa "GEÇERSİZ" mührü (7–13 sn) → yeşil son kart, "Ücretsiz demo" (14–18 sn).
Güvenli alan: önemli içerik y=200..1560 arası (Reels/Shorts arayüzü altı ve sağ alt köşeyi kapatır).
YouTube'a planlamak için Metricool'da YouTube bağlı olmalı (05.12'de yalnız Instagram bağlıydı).

## Sponsorlu reklam: "PDKS seçerken bu 5 şeye bakın" (05.12.2026) — `reklam3/`
Mustafa'nın isteği: QR kod ekranı + KVKK uyumlu, puantaj hesaplama, kolay kullanım, uyarı ekranı, ay sonu kapanış kontrolü.
- `pdks_5_sey_reels.mp4`: 1080x1920, 22 sn, ses efektli (müzik yok). Açılış sorusu → 5 sahne (her biri ayrı renk: lacivert, mavi, turuncu, yeşil, mor) → "nilSOFT PDKS'de beşi de var" + demo kartı.
- `qr_kvkk_gonderi.png` (4:5) ve `qr_kvkk_hikaye.png` (9:16): "QR ile giriş-çıkış, KVKK uyumlu" başlıklı sabit görseller.
Doğrulanmış içerik: ay sonu kapanış sihirbazının 6 adımı (eksik hareketler, vardiya kontrolü, hesaplanmamış günler, kontrol raporu, dönemi kilitle, bordroya aktar; kilitlenen ay değiştirilemez), uyarı zili (kırmızı acil / sarı dikkat / mavi bilgi; devamsızlık + tutanak, deneme süresi, 270 saat FM sınırı), Ctrl+K arama, verilerin müşterinin kendi sunucusunda kalması.
"KVKK uyumlu" ifadesi Mustafa'nın isteğiyle kullanıldı; gerekçe olarak "biyometrik veri tutulmaz" ve "veriler kendi sunucunuzda" yanına yazıldı.
Kod: `sablon/reklam3.py` (kare / video / sabit modları).
