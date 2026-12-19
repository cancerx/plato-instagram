"""Plato Bilişim Instagram görsellerini HTML'den 1080x1350 JPEG'e çevirir."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(__file__).parent.parent / "out"
OUT.mkdir(exist_ok=True)

import base64

ROOT = Path(__file__).parent.parent
ASSETS = ROOT / "assets"

# Marka kimliği (platobilisim.com.tr, Aralık 2026)
NAVY = "#0B1A36"      # ana lacivert
NAVY2 = "#13264A"     # kart zemini (koyu slaytta)
DEEP = "#060F22"      # en koyu lacivert
STEEL = "#34425B"     # çelik grisi
PLATIN = "#F2F4F7"    # platin gri zemin
LINE = "#D3D9E1"      # açık gri çizgi
ORANGE = "#F28500"    # vurgu (şekil ve koyu zeminde yazı)
ORANGE_D = "#B85F00"  # açık zeminde vurgu yazısı
MUTED = "#AEB8C8"     # koyu zeminde ikincil yazı
MUTED_L = "#59667C"   # açık zeminde ikincil yazı
# Geriye dönük adlar (eski şablon kodu için)
MINT, CREAM = ORANGE, PLATIN


def data_uri(path):
    path = Path(path)
    mime = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
            ".svg": "image/svg+xml", ".ttf": "font/ttf"}[path.suffix.lower()]
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def asset(rel):
    """assets/ altındaki bir görseli gömülü adres olarak döndürür, ör. asset('site/eclipse/app-depo.webp')."""
    return data_uri(ASSETS / rel)


FONT = data_uri(Path(__file__).parent / "fonts" / "Ysabeau-wght.ttf")
LOGO_SVG = (ASSETS / "logo.svg").read_text().replace('fill="#0b1a36"', 'fill="currentColor"')

BASE_CSS = f"""
@font-face {{ font-family: 'Ysabeau'; src: url({FONT}) format('truetype'); font-weight: 1 1000; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1350px; font-family: 'Ysabeau', 'Segoe UI', sans-serif; overflow: hidden;
  font-variant-numeric: lining-nums; font-feature-settings: 'lnum' 1; }}
.slide {{ position: relative; width: 1080px; height: 1350px; padding: 92px 96px 0; color: {PLATIN};
  background: {NAVY};
  background-image:
    radial-gradient(ellipse 70% 55% at 88% 6%, rgba(242,133,0,.16), transparent 60%),
    radial-gradient(ellipse 90% 70% at 0% 100%, rgba(52,66,91,.55), transparent 65%),
    linear-gradient(180deg, {NAVY} 0%, {DEEP} 100%); }}
.slide.light {{ background: {PLATIN}; color: {NAVY};
  background-image:
    radial-gradient(ellipse 70% 55% at 92% 0%, rgba(242,133,0,.10), transparent 60%),
    linear-gradient(180deg, #FFFFFF 0%, {PLATIN} 55%, #E8ECF2 100%); }}
.brand {{ display: flex; align-items: center; gap: 22px; color: {PLATIN}; }}
.light .brand {{ color: {NAVY}; }}
.brand svg {{ height: 58px; width: auto; display: block; }}
.brand small {{ font-size: 21px; font-weight: 600; letter-spacing: 5px; opacity: .65; padding-top: 6px;
  border-left: 1px solid currentColor; padding-left: 22px; line-height: 1.2; }}
.kicker {{ display: inline-flex; align-items: center; gap: 16px; margin-top: 120px; font-size: 26px; font-weight: 700;
  letter-spacing: 5px; color: {ORANGE}; }}
.kicker::before {{ content: ""; width: 46px; height: 3px; background: {ORANGE}; border-radius: 2px; }}
.light .kicker {{ color: {ORANGE_D}; }}
h1 {{ font-weight: 600; font-size: 96px; line-height: 1.02; letter-spacing: -1.5px; margin-top: 40px; }}
h2 {{ font-weight: 600; font-size: 76px; line-height: 1.05; letter-spacing: -1px; margin-top: 110px; }}
.accent {{ color: {ORANGE}; }}
.light .accent {{ color: {ORANGE_D}; }}
.lead {{ font-size: 38px; font-weight: 400; line-height: 1.38; margin-top: 40px; color: {MUTED}; max-width: 860px; }}
.light .lead {{ color: {MUTED_L}; }}
.content {{ position: absolute; left: 96px; right: 96px; top: 170px; bottom: 170px; display: flex;
  flex-direction: column; justify-content: center; }}
.content > :first-child {{ margin-top: 0 !important; }}
.kicker, .badge {{ align-self: flex-start; }}
.foot {{ position: absolute; left: 96px; right: 96px; bottom: 70px; display: flex; justify-content: space-between;
  align-items: center; font-size: 27px; font-weight: 600; letter-spacing: .5px; padding-top: 26px;
  border-top: 1px solid rgba(242,244,247,.16); color: {MUTED}; }}
.light .foot {{ border-top-color: {LINE}; color: {MUTED_L}; }}
.swipe {{ color: {ORANGE}; font-weight: 700; }}
.light .swipe {{ color: {ORANGE_D}; }}
.list {{ margin-top: 56px; display: flex; flex-direction: column; gap: 22px; }}
.item {{ display: flex; gap: 30px; align-items: flex-start; padding: 30px 34px; border-radius: 22px;
  background: rgba(242,244,247,.06); border: 1px solid rgba(242,244,247,.12); }}
.light .item {{ background: #fff; border: 1px solid {LINE}; box-shadow: 0 10px 30px rgba(11,26,54,.06); }}
.item .n {{ flex: 0 0 64px; height: 64px; border-radius: 50%; background: {ORANGE}; color: {DEEP};
  font-weight: 800; font-size: 32px; display: flex; align-items: center; justify-content: center; }}
.item b {{ display: block; font-size: 40px; font-weight: 700; letter-spacing: -0.3px; line-height: 1.15; }}
.item span {{ display: block; font-size: 30px; line-height: 1.35; margin-top: 8px; color: {MUTED}; }}
.light .item span {{ color: {MUTED_L}; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 24px; margin-top: 60px; }}
.card {{ padding: 40px 36px; border-radius: 24px; background: {NAVY2}; border: 1px solid rgba(242,244,247,.12); min-height: 300px;
  border-top: 4px solid {ORANGE}; }}
.light .card {{ background: #fff; border-color: {LINE}; border-top-color: {ORANGE}; }}
.card .tag {{ font-size: 22px; font-weight: 700; letter-spacing: 4px; color: {ORANGE}; }}
.light .card .tag {{ color: {ORANGE_D}; }}
.card b {{ display: block; font-size: 46px; font-weight: 700; margin-top: 18px; letter-spacing: -0.5px; line-height: 1.08; }}
.card span {{ display: block; font-size: 29px; line-height: 1.35; margin-top: 14px; color: {MUTED}; }}
.light .card span {{ color: {MUTED_L}; }}
.big {{ font-size: 320px; font-weight: 300; line-height: .85; letter-spacing: -8px; color: {ORANGE}; margin-top: 120px; }}
.tipnum {{ font-size: 380px; font-weight: 200; line-height: 1; color: {ORANGE}; letter-spacing: -10px; margin-top: 110px; }}
.light .tipnum {{ color: {ORANGE}; }}
.tiptitle {{ font-size: 84px; font-weight: 600; line-height: 1.04; letter-spacing: -1px; margin-top: 30px; }}
.tipbody {{ font-size: 40px; line-height: 1.38; margin-top: 36px; color: {MUTED}; max-width: 860px; }}
.light .tipbody {{ color: {MUTED_L}; }}
.contact {{ margin-top: 60px; font-size: 38px; line-height: 1.7; font-weight: 600; }}
.contact .k {{ color: {MUTED}; font-weight: 400; display: inline-block; width: 160px; }}
.light .contact .k {{ color: {MUTED_L}; }}
.steps {{ display: flex; gap: 22px; margin-top: 70px; }}
.step {{ flex: 1; padding: 36px 30px; border-radius: 24px; background: {NAVY2}; border: 1px solid rgba(242,244,247,.12); }}
.light .step {{ background: #fff; border-color: {LINE}; }}
.step .n {{ font-size: 66px; font-weight: 300; color: {ORANGE}; }}
.step b {{ display: block; font-size: 38px; font-weight: 700; margin-top: 12px; }}
.step span {{ display: block; font-size: 27px; color: {MUTED}; margin-top: 10px; line-height: 1.35; }}
.light .step span {{ color: {MUTED_L}; }}
.badge {{ display: inline-flex; gap: 14px; align-items: center; margin-top: 60px; font-size: 31px; font-weight: 700;
  padding: 18px 30px; border-radius: 999px; background: {ORANGE}; color: {DEEP}; }}
/* Ürün görseli: <div class="shot"><img src="{{asset(...)}}"></div> */
.shot {{ margin-top: 56px; border-radius: 26px; overflow: hidden; background: {DEEP};
  box-shadow: 0 30px 70px rgba(6,15,34,.45); border: 1px solid rgba(242,244,247,.14); }}
.light .shot {{ background: #fff; border-color: {LINE}; box-shadow: 0 24px 60px rgba(11,26,54,.14); }}
.shot img {{ display: block; width: 100%; height: auto; }}
.shot.crop img {{ height: 100%; object-fit: cover; }}
"""

TAGLINE = "BİLİŞİM &amp; DANIŞMANLIK"
BRAND = f'<div class="brand">{LOGO_SVG}<small>{TAGLINE}</small></div>'


def foot(i, n, swipe=True):
    right = '<span class="swipe">Kaydır →</span>' if swipe and i < n else f"{i}/{n}"
    if swipe and i < n:
        right = f'<span>{i}/{n}</span>&nbsp;&nbsp;&nbsp;<span class="swipe">Kaydır →</span>'
    return f'<div class="foot"><span>@plato_bilisim</span><span>{right}</span></div>'


def page(body, cls=""):
    i = body.find('<div class="foot"')
    footer = ""
    if i >= 0:
        body, footer = body[:i], body[i:]
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head>' \
           f'<body><div class="slide {cls}">{BRAND}<div class="content">{body}</div>{footer}</div></body></html>'


POSTS = {}

# ---- 1. Tanıtım karuseli (30 Kasım) ----
n = 5
POSTS["01_tanitim"] = [
    page(f"""<div class="kicker">MERHABA INSTAGRAM</div>
<h1>2003'ten beri İzmir'den, <span class="accent">Netsis'i sahaya</span> taşıyoruz.</h1>
<p class="lead">Yazılım geliştirme ve ERP danışmanlığında 20+ yıllık deneyim.</p>{foot(1, n)}"""),
    page(f"""<h2>Ne yapıyoruz?</h2>
<div class="list">
<div class="item"><div class="n">1</div><div><b>Netsis ERP</b><span>Kurulum, uyarlama, entegrasyon, raporlama ve eğitim</span></div></div>
<div class="item"><div class="n">2</div><div><b>Özel yazılım</b><span>Süreçlerinize özel web, mobil ve bulut uygulamaları</span></div></div>
<div class="item"><div class="n">3</div><div><b>Entegrasyon ve API</b><span>Netsis'i e-ticaret, POS ve diğer sistemlere bağlama</span></div></div>
<div class="item"><div class="n">4</div><div><b>Bakım ve destek</b><span>İzleme, güvenlik güncellemeleri, teknik destek</span></div></div>
</div>{foot(2, n)}"""),
    page(f"""<h2>Kendi <span class="accent">ürünlerimiz</span></h2>
<div class="grid">
<div class="card"><div class="tag">SAHA · DEPO</div><b>Eclipse Mobile</b><span>Satış, tahsilat, sayım ve sevkiyat el terminalinden Netsis'e</span></div>
<div class="card"><div class="tag">OTOMOTİV</div><b>PrimeService</b><span>Oto serviste randevudan faturaya tek zincir</span></div>
<div class="card"><div class="tag">İK · BORDRO</div><b>Libra İK</b><span>Puantaj, bordro ve SGK bildirgeleri bulutta</span></div>
<div class="card"><div class="tag">İŞ PLATFORMU</div><b>Logonsys Atlas</b><span>CRM, finans, saha ve belge: 22 çözüm tek kayıtta</span></div>
</div>{foot(3, n)}"""),
    page(f"""<div class="big">20+</div>
<h1 style="margin-top:20px">yıllık deneyim.</h1>
<div class="list" style="margin-top:60px">
<div class="item"><div class="n">✓</div><div><b>Kodlamadan önce sağlam analiz</b></div></div>
<div class="item"><div class="n">✓</div><div><b>Tüm ürünler tek Netsis omurgasında</b></div></div>
<div class="item"><div class="n">✓</div><div><b>48 saat içinde ücretsiz teklif</b></div></div>
</div>{foot(4, n)}"""),
    page(f"""<h2>Takipte kalın.</h2>
<p class="lead">Netsis ipuçları, ürün örnekleri, mevzuat hatırlatmaları ve ekibimizden kareler burada.</p>
<div class="contact">
<div><span class="k">Web</span>platobilisim.com.tr</div>
<div><span class="k">E-posta</span>info@platobilisim.com.tr</div>
<div><span class="k">Ofis</span>Konak, İzmir</div>
</div>
<div class="badge">Sorularınızı yorumlara yazın</div>{foot(5, n, swipe=False)}"""),
]

# ---- 2. Eclipse yıl sonu sayımı (2 Aralık) ----
POSTS["02_eclipse_sayim"] = [
    page(f"""<div class="kicker">YIL SONU SAYIMI</div>
<h1>Sayım kâğıtla değil, <span class="accent">el terminaliyle.</span></h1>
<div class="steps">
<div class="step"><div class="n">01</div><b>Okut</b><span>Barkod veya QR ile ürünü okutun</span></div>
<div class="step"><div class="n">02</div><b>Say</b><span>Miktar ve seri numarasını girin</span></div>
<div class="step"><div class="n">03</div><b>Aktar</b><span>Sonuçlar doğrudan Netsis'e</span></div>
</div>
<div class="badge">Eclipse Mobile · Netsis ile entegre</div>
<div class="foot"><span>@plato_bilisim</span><span>eclipse.platobilisim.com.tr</span></div>"""),
]

# ---- 3. Netsis yıl sonu devri öncesi 5 kontrol (4 Aralık) ----
tips = [
    ("Bekleyen irsaliyeleri faturalandırın", "Faturaya bağlanmamış irsaliyeler yeni döneme taşınırken karışıklık yaratır."),
    ("Stok sayımını tamamlayın", "Sayım farklarını işleyin; devreden stok gerçeği yansıtsın."),
    ("Cari mutabakatları kapatın", "Müşteri ve tedarikçi bakiyelerini karşı tarafla teyit edin."),
    ("Açık siparişleri gözden geçirin", "Kapanacakları kapatın, yeni yıla devredecekleri netleştirin."),
    ("Devirden önce yedek alın", "İşleme başlamadan önce veritabanının tam yedeğini alın."),
]
n = 7
slides = [page(f"""<div class="kicker">NETSIS İPUCU</div>
<h1>Yıl sonu devrinden önce <span class="accent">5 kontrol.</span></h1>
<p class="lead">Kaydedin; aralık sonunda lazım olacak.</p>{foot(1, n)}""")]
for i, (t, b) in enumerate(tips, start=1):
    slides.append(page(f"""<div class="tipnum">{i}</div>
<div class="tiptitle">{t}</div><p class="tipbody">{b}</p>{foot(i + 1, n)}""", cls="light"))
slides.append(page(f"""<h2>Devirde desteğe mi ihtiyacınız var?</h2>
<p class="lead">20+ yıldır Netsis kullanan işletmelerin yanındayız. Bize DM'den ya da e-postayla ulaşın.</p>
<div class="contact"><div><span class="k">E-posta</span>info@platobilisim.com.tr</div>
<div><span class="k">Web</span>platobilisim.com.tr</div></div>{foot(7, n, swipe=False)}"""))
POSTS["03_netsis_devir"] = slides


# ---- 4. PrimeService (7 Aralık) ----
n = 5
POSTS["04_primeservice"] = [
    page(f"""<div class="kicker">OTO SERVİS</div>
<h1>Randevudan faturaya <span class="accent">tek zincir.</span></h1>
<p class="lead">PrimeService: Netsis ile tam entegre, araç merkezli servis yönetimi.</p>{foot(1, n)}"""),
    page(f"""<h2>Servis süreci</h2>
<div class="list">
<div class="item"><div class="n">1</div><div><b>Servis kabul</b><span>Randevu, ön ekspertiz, hasar şeması ve fotoğraf</span></div></div>
<div class="item"><div class="n">2</div><div><b>Atölye</b><span>Teknisyen ataması, zaman sayacı, kontrol listesi</span></div></div>
<div class="item"><div class="n">3</div><div><b>Parça ve stok</b><span>Rezervasyon, kritik stok uyarısı, otomatik sipariş</span></div></div>
<div class="item"><div class="n">4</div><div><b>Teslim ve fatura</b><span>Teslimde fatura kendiliğinden oluşur, tahsilat işlenir</span></div></div>
</div>{foot(2, n)}"""),
    page(f"""<h2>Sahada <span class="accent">fark yaratanlar</span></h2>
<div class="grid">
<div class="card"><div class="tag">KAMERA</div><b>Plaka ve ruhsat okuma</b><span>Telefonda, internet bağlantısı olmadan</span></div>
<div class="card"><div class="tag">WHATSAPP</div><b>Müşteri onayı</b><span>Her kalem için onay ve kanalı kayıt altında</span></div>
<div class="card"><div class="tag">NETSIS</div><b>Kesintisiz aktarım</b><span>Netsis kapalıyken bile iş durmaz</span></div>
<div class="card"><div class="tag">LASTİK OTELİ</div><b>Mevsim hatırlatması</b><span>Raf doluluğu ve saklama ücreti takibi</span></div>
</div>{foot(3, n)}"""),
    page(f"""<h2>Kontrol sizde</h2>
<div class="list">
<div class="item"><div class="n">✓</div><div><b>Veriler kendi sunucunuzda</b><span>Bulut bağımlılığı yok</span></div></div>
<div class="item"><div class="n">✓</div><div><b>İzin bazlı erişim</b><span>Herkes yalnızca kendi ekranlarını görür</span></div></div>
<div class="item"><div class="n">✓</div><div><b>Şube bazlı raporlar</b><span>Tüm raporlar Excel ve PDF olarak</span></div></div>
</div>{foot(4, n)}"""),
    page(f"""<h2>Servisinizde görmek ister misiniz?</h2>
<p class="lead">Demo için bize DM'den ya da e-postayla ulaşın.</p>
<div class="contact"><div><span class="k">Ürün</span>primeservice.platobilisim.com.tr</div>
<div><span class="k">E-posta</span>info@platobilisim.com.tr</div></div>{foot(5, n, swipe=False)}"""),
]

# ---- 5. Aralık bordrosu kontrol listesi (9 Aralık) ----
POSTS["05_aralik_bordro"] = [
    page(f"""<div class="kicker">ARALIK BORDROSU</div>
<h1 style="font-size:76px;margin-top:32px">Yılı kapatmadan önce <span class="accent">4 kontrol.</span></h1>
<div class="list" style="margin-top:40px;gap:18px">
<div class="item" style="padding:24px 30px"><div class="n">1</div><div><b>İzin bakiyeleri</b><span>Kullanılmayan yıllık izinleri gözden geçirin</span></div></div>
<div class="item" style="padding:24px 30px"><div class="n">2</div><div><b>Yıl sonu ödemeleri</b><span>İkramiye ve primleri aralık bordrosuna işleyin</span></div></div>
<div class="item" style="padding:24px 30px"><div class="n">3</div><div><b>Bildirim tarihleri</b><span>SGK ve muhtasar beyan tarihlerini takvime alın</span></div></div>
<div class="item" style="padding:24px 30px"><div class="n">4</div><div><b>Yeni dönem parametreleri</b><span>Asgari ücret, SGK tavanı, vergi dilimleri</span></div></div>
</div>
<div class="foot"><span>@plato_bilisim</span><span class="swipe">Libra İK · 15 gün ücretsiz deneme</span></div>"""),
]

# ---- 6. Eclipse sevkiyat (14 Aralık) ----
n = 5
POSTS["06_eclipse_sevkiyat"] = [
    page(f"""<div class="kicker">DEPO VE SEVKİYAT</div>
<h1>Doğru ürün, doğru araca, <span class="accent">tek seferde.</span></h1>
<p class="lead">Eclipse Mobile ile toplama ve yüklemede hata payını azaltın.</p>{foot(1, n)}"""),
    page(f"""<h2>Toplama</h2>
<div class="list">
<div class="item"><div class="n">1</div><div><b>Palet ile hızlı toplama</b><span>Mal toplama listesi el terminalinde</span></div></div>
<div class="item"><div class="n">2</div><div><b>Barkod ve QR ile doğrulama</b><span>Kamera ya da donanım okuyucu ile</span></div></div>
<div class="item"><div class="n">3</div><div><b>Çift kontrol</b><span>Toplayan ve doğrulayan farklı kişiler olabilir</span></div></div>
</div>{foot(2, n)}"""),
    page(f"""<h2>Yükleme <span class="accent">optimizasyonu</span></h2>
<div class="list">
<div class="item"><div class="n">1</div><div><b>Araç yerleşim planı</b><span>Yük araca nasıl dizilecek, önceden belli</span></div></div>
<div class="item"><div class="n">2</div><div><b>3B görünüm</b><span>Yerleşimi yüklemeden önce görün</span></div></div>
<div class="item"><div class="n">3</div><div><b>Yükleme talimatı</b><span>Daha az boş alan, daha az sefer</span></div></div>
</div>{foot(3, n)}"""),
    page(f"""<h2>Ofis ve saha <span class="accent">aynı sunucuda</span></h2>
<div class="grid">
<div class="card"><div class="tag">SAHA</div><b>El terminali</b><span>Android 8 ve üzeri</span></div>
<div class="card"><div class="tag">OFİS</div><b>Web panel</b><span>Kurulum gerektirmez</span></div>
<div class="card"><div class="tag">NETSIS</div><b>Doğrudan kayıt</b><span>İrsaliye, fatura ve ambar fişi</span></div>
<div class="card"><div class="tag">ETİKET</div><b>Tasarımcı</b><span>Sürükle-bırak, barkod ve QR</span></div>
</div>{foot(4, n)}"""),
    page(f"""<h2>Deponuzda görmek ister misiniz?</h2>
<p class="lead">Netsis kullanıyorsanız demo için bize DM'den ya da e-postayla ulaşın.</p>
<div class="contact"><div><span class="k">Ürün</span>eclipse.platobilisim.com.tr</div>
<div><span class="k">E-posta</span>info@platobilisim.com.tr</div></div>{foot(5, n, swipe=False)}"""),
]

# ---- 7. Netsis e-ticaret entegrasyonu (16 Aralık) ----
POSTS["07_netsis_eticaret"] = [
    page(f"""<div class="kicker">NETSIS İPUCU</div>
<h1>Netsis'i <span class="accent">e-ticaret sitenize</span> bağlayın.</h1>
<div class="steps">
<div class="step"><div class="n">01</div><b>Sipariş</b><span>Siteden gelen sipariş Netsis'e düşer</span></div>
<div class="step"><div class="n">02</div><b>Stok</b><span>Netsis stoğu sitede güncel kalır</span></div>
<div class="step"><div class="n">03</div><b>Cari</b><span>Müşteri ve tahsilat kayıtları eşlenir</span></div>
</div>
<div class="badge">NetOpenX REST entegrasyonu</div>
<div class="foot"><span>@plato_bilisim</span><span>platobilisim.com.tr</span></div>"""),
]

# ---- 8. Logonsys Atlas (23 Aralık) ----
n = 4
POSTS["08_logonsys_atlas"] = [
    page(f"""<div class="kicker">İŞ PLATFORMU</div>
<h1>22 çözüm, <span class="accent">tek kayıt.</span></h1>
<p class="lead">Logonsys Atlas: CRM, finans, saha ve belge süreçleri tek bulut platformunda.</p>{foot(1, n)}"""),
    page(f"""<h2>5 alan, 22 çözüm</h2>
<div class="list" style="gap:20px">
<div class="item"><div class="n">5</div><div><b>Müşteri ve Gelir</b><span>CRM, Satış Stüdyo, Katalog Stüdyo</span></div></div>
<div class="item"><div class="n">7</div><div><b>Finans ve Maliyet</b><span>Ödeme talepleri, bütçe, mutabakat, gümrük</span></div></div>
<div class="item"><div class="n">4</div><div><b>Operasyon ve Saha</b><span>5S denetimi, filo, kaynak rezervasyonu</span></div></div>
<div class="item"><div class="n">3</div><div><b>Bilgi ve Belge</b><span>Raporlama, ürün ana verisi, belgeler</span></div></div>
<div class="item"><div class="n">3</div><div><b>Kurumsal ve Kültür</b><span>Çözüm masası, duyurular, etkinlikler</span></div></div>
</div>{foot(2, n)}"""),
    page(f"""<h2>Netsis ile <span class="accent">iki yönlü</span></h2>
<div class="list">
<div class="item"><div class="n">✓</div><div><b>Senkron kayıtlar</b><span>Cari, stok, fatura ve e-belge (Kurumsal ve Enterprise paketlerde)</span></div></div>
<div class="item"><div class="n">✓</div><div><b>Uçtan uca kurulum</b><span>Süreç analizi, onay zincirleri, eğitim: Plato'dan</span></div></div>
<div class="item"><div class="n">✓</div><div><b>Birlikte geliştirme</b><span>İhtiyaçlarınız ürün yol haritasına girer</span></div></div>
</div>{foot(3, n)}"""),
    page(f"""<h2>Tüm operasyonunuz tek sistemde.</h2>
<p class="lead">Atlas'ı işletmenizde görmek için bize ulaşın.</p>
<div class="contact"><div><span class="k">Ürün</span>logonsys.com</div>
<div><span class="k">E-posta</span>info@platobilisim.com.tr</div></div>{foot(4, n, swipe=False)}"""),
]

# ---- 9. Yönetim raporları (25 Aralık) ----
POSTS["09_raporlar"] = [
    page(f"""<div class="kicker">YÖNETİM RAPORLARI</div>
<h1>Raporları <span class="accent">Excel'e boğmadan</span> yönetin.</h1>
<div class="steps">
<div class="step"><div class="n">01</div><b>Topla</b><span>ERP verisi tek kaynakta</span></div>
<div class="step"><div class="n">02</div><b>Analiz et</b><span>Logo Mind ile iş zekâsı panoları</span></div>
<div class="step"><div class="n">03</div><b>Planla</b><span>Senaryolu bütçe simülasyonları</span></div>
</div>
<div class="badge">İş zekâsı ve bütçe projeleri</div>
<div class="foot"><span>@plato_bilisim</span><span>platobilisim.com.tr</span></div>"""),
]

# ---- 10. Proje süreci (28 Aralık) ----
steps4 = [
    ("Keşif ve analiz", "Kodlamadan önce süreçlerinizi dinliyor, ihtiyacı netleştiriyoruz."),
    ("Tasarım ve prototip", "Ekranları birlikte görüp üzerinde anlaşıyoruz."),
    ("Geliştirme ve test", "Çevik döngülerle, düzenli ara teslimlerle ilerliyoruz."),
    ("Yayın ve destek", "Canlıya alıyor, izleme ve bakımla yanınızda kalıyoruz."),
]
n = 6
s = [page(f"""<div class="kicker">NASIL ÇALIŞIYORUZ</div>
<h1>Bir yazılım projesi <span class="accent">4 adımda</span> ilerler.</h1>
<p class="lead">Fikirden canlı sisteme kadar sürecimiz.</p>{foot(1, n)}""")]
for i, (t, b) in enumerate(steps4, start=1):
    s.append(page(f"""<div class="tipnum">{i}</div>
<div class="tiptitle">{t}</div><p class="tipbody">{b}</p>{foot(i + 1, n)}""", cls="light"))
s.append(page(f"""<h2>Projenizi konuşalım.</h2>
<p class="lead">İhtiyacınızı anlatın, 48 saat içinde ücretsiz teklif sunalım.</p>
<div class="contact"><div><span class="k">Web</span>platobilisim.com.tr</div>
<div><span class="k">E-posta</span>info@platobilisim.com.tr</div></div>{foot(6, n, swipe=False)}"""))
POSTS["10_proje_sureci"] = s

# ---- 11. Yeni yıl (30 Aralık) ----
POSTS["11_yeni_yil"] = [
    page(f"""<div class="kicker">İYİ YILLAR</div>
<div class="big" style="margin-top:50px">2027</div>
<h1 style="margin-top:30px">yılına <span class="accent">birlikte.</span></h1>
<p class="lead">Bu yıl bize güvenen tüm müşterilerimize ve iş ortaklarımıza teşekkür ederiz.</p>
<div class="foot"><span>@plato_bilisim</span><span>Plato Bilişim ekibi</span></div>"""),
]

# ---- 12. Değerlerimiz (11 Aralık, "2003'ten bugüne" yerine alternatif) ----
values = [
    ("Kodlamadan önce sağlam analiz", "Önce süreçlerinizi dinliyor, ihtiyacı netleştiriyoruz. Doğru soru, doğru yazılımın yarısıdır."),
    ("Temiz sistem mimarisi", "Bugün çalışan değil, işiniz büyüdükçe de ayakta kalan yapılar kuruyoruz."),
    ("Veri bütünlüğü", "Sahadan, depodan ve atölyeden gelen veri tek kaynakta, tutarlı kalmalı."),
    ("Hız", "Sistem işinizin temposuna uymalı; ekip yazılımı beklememeli."),
    ("Sürdürülebilirlik", "Canlıya aldıktan sonra da izleme, bakım ve destekle yanınızdayız."),
]
n = 7
v = [page(f"""<div class="kicker">DEĞERLERİMİZ</div>
<h1>Deneyimle <span class="accent">çözümler sunuyoruz.</span></h1>
<p class="lead">2003'ten beri İzmir'den, her projede bağlı kaldığımız 5 ilke.</p>{foot(1, n)}""")]
for i, (t, b) in enumerate(values, start=1):
    v.append(page(f"""<div class="tipnum">{i}</div>
<div class="tiptitle">{t}</div><p class="tipbody">{b}</p>{foot(i + 1, n)}""", cls="light"))
v.append(page(f"""<h2>Bu ilkelerle çalışmak ister misiniz?</h2>
<p class="lead">Projenizi anlatın, 48 saat içinde ücretsiz teklif sunalım.</p>
<div class="contact"><div><span class="k">Web</span>platobilisim.com.tr</div>
<div><span class="k">E-posta</span>info@platobilisim.com.tr</div></div>{foot(7, n, swipe=False)}"""))
POSTS["12_degerler"] = v

# ---- 13. Portföyümüzden (18 Aralık, referans önce/sonra yerine alternatif) ----
n = 5
POSTS["13_portfoy"] = [
    page(f"""<div class="kicker">PORTFÖYÜMÜZDEN</div>
<h1>Netsis'ten sahaya, <span class="accent">hayata geçirdiğimiz projeler.</span></h1>
<p class="lead">20+ yılda tamamladığımız proje türlerinden örnekler.</p>{foot(1, n)}"""),
    page(f"""<h2>ERP ve <span class="accent">süreç</span></h2>
<div class="list">
<div class="item"><div class="n">1</div><div><b>Netsis ERP uyarlama</b><span>Kurulum, özelleştirme ve kullanıcı eğitimi</span></div></div>
<div class="item"><div class="n">2</div><div><b>ERP ve süreç otomasyonu</b><span>Üretim ve stok süreçlerine özel yazılım</span></div></div>
<div class="item"><div class="n">3</div><div><b>Saha operasyon uygulaması</b><span>Görev ve konum takibi için mobil uygulama</span></div></div>
</div>{foot(2, n)}"""),
    page(f"""<h2><span class="accent">Entegrasyonlar</span></h2>
<div class="list">
<div class="item"><div class="n">1</div><div><b>NetOpenX REST</b><span>Netsis'i üçüncü parti servislere bağlama</span></div></div>
<div class="item"><div class="n">2</div><div><b>NeTahsilat</b><span>POS tahsilatlarının aktarımı</span></div></div>
<div class="item"><div class="n">3</div><div><b>Trex DCAS</b><span>Mevcut sistemlerin birbirine bağlanması</span></div></div>
</div>{foot(3, n)}"""),
    page(f"""<h2>İK, iş zekâsı ve <span class="accent">planlama</span></h2>
<div class="list">
<div class="item"><div class="n">1</div><div><b>Logo J-HR uyarlama</b><span>İnsan kaynakları süreçleri</span></div></div>
<div class="item"><div class="n">2</div><div><b>Logo Mind uyarlama</b><span>İş zekâsı ve yönetim panoları</span></div></div>
<div class="item"><div class="n">3</div><div><b>Bütçe simülasyonları</b><span>Senaryolu bütçe ve planlama</span></div></div>
</div>{foot(4, n)}"""),
    page(f"""<h2>Sıradaki proje sizinki olsun.</h2>
<p class="lead">İhtiyacınızı anlatın, 48 saat içinde ücretsiz teklif sunalım.</p>
<div class="contact"><div><span class="k">Web</span>platobilisim.com.tr</div>
<div><span class="k">E-posta</span>info@platobilisim.com.tr</div></div>{foot(5, n, swipe=False)}"""),
]


def main(only=None):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        pg = browser.new_page(viewport={"width": 1080, "height": 1350})
        for key, pages in POSTS.items():
            if only and key not in only:
                continue
            for i, html in enumerate(pages, start=1):
                pg.set_content(html)
                pg.wait_for_timeout(150)
                path = OUT / f"{key}_{i}.jpg"
                pg.screenshot(path=str(path), type="jpeg", quality=92)
                print(path)
        browser.close()


if __name__ == "__main__":
    main(sys.argv[1:] or None)
