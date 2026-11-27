"""Plato Bilişim Instagram görsellerini HTML'den 1080x1350 JPEG'e çevirir."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path(__file__).parent.parent / "out"
OUT.mkdir(exist_ok=True)

NAVY = "#0B1F33"
NAVY2 = "#12304D"
MINT = "#3DD9B3"
CREAM = "#F4F1EA"
MUTED = "#9FB3C8"

BASE_CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1350px; font-family: 'Inter', sans-serif; overflow: hidden; }}
.slide {{ position: relative; width: 1080px; height: 1350px; padding: 96px 96px 0; color: {CREAM};
  background: {NAVY};
  background-image:
    radial-gradient(circle at 85% 10%, rgba(61,217,179,.14), transparent 45%),
    linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,.035) 1px, transparent 1px);
  background-size: auto, 54px 54px, 54px 54px; }}
.slide.light {{ background: {CREAM}; color: {NAVY};
  background-image: linear-gradient(rgba(11,31,51,.05) 1px, transparent 1px),
    linear-gradient(90deg, rgba(11,31,51,.05) 1px, transparent 1px);
  background-size: 54px 54px, 54px 54px; }}
.brand {{ display: flex; align-items: center; gap: 16px; font-weight: 800; font-size: 34px; letter-spacing: -0.5px; }}
.brand .dot {{ width: 22px; height: 22px; border-radius: 50%; background: {MINT}; }}
.brand small {{ font-weight: 500; opacity: .7; font-size: 26px; }}
.kicker {{ display: inline-block; margin-top: 120px; font-size: 26px; font-weight: 700; letter-spacing: 4px;
  color: {NAVY}; background: {MINT}; padding: 12px 22px; border-radius: 6px; }}
h1 {{ font-family: 'Inter Display', 'Inter', sans-serif; font-weight: 800; font-size: 92px; line-height: 1.04;
  letter-spacing: -2.5px; margin-top: 44px; }}
h2 {{ font-family: 'Inter Display', 'Inter', sans-serif; font-weight: 800; font-size: 72px; line-height: 1.08;
  letter-spacing: -1.8px; margin-top: 110px; }}
.accent {{ color: {MINT}; }}
.light .accent {{ color: #138A70; }}
.lead {{ font-size: 36px; line-height: 1.4; margin-top: 40px; color: {MUTED}; max-width: 860px; }}
.light .lead {{ color: #4A5D72; }}
.content {{ position: absolute; left: 96px; right: 96px; top: 170px; bottom: 170px; display: flex;
  flex-direction: column; justify-content: center; }}
.content > :first-child {{ margin-top: 0 !important; }}
.kicker, .badge {{ align-self: flex-start; }}
.light .tipnum {{ color: #1A9E7F; }}
.light .swipe {{ color: #1A9E7F; }}
.foot {{ position: absolute; left: 96px; right: 96px; bottom: 72px; display: flex; justify-content: space-between;
  align-items: center; font-size: 26px; font-weight: 600; opacity: .8; }}
.swipe {{ color: {MINT}; font-weight: 700; }}
.list {{ margin-top: 56px; display: flex; flex-direction: column; gap: 26px; }}
.item {{ display: flex; gap: 28px; align-items: flex-start; padding: 30px 34px; border-radius: 18px;
  background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.09); }}
.light .item {{ background: #fff; border: 1px solid rgba(11,31,51,.10); }}
.item .n {{ flex: 0 0 64px; height: 64px; border-radius: 14px; background: {MINT}; color: {NAVY};
  font-weight: 800; font-size: 32px; display: flex; align-items: center; justify-content: center; }}
.item b {{ display: block; font-size: 38px; font-weight: 700; letter-spacing: -0.5px; }}
.item span {{ display: block; font-size: 29px; line-height: 1.35; margin-top: 8px; color: {MUTED}; }}
.light .item span {{ color: #4A5D72; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 26px; margin-top: 60px; }}
.card {{ padding: 40px 36px; border-radius: 20px; background: {NAVY2}; border: 1px solid rgba(255,255,255,.1); min-height: 300px; }}
.card .tag {{ font-size: 22px; font-weight: 700; letter-spacing: 3px; color: {MINT}; }}
.card b {{ display: block; font-size: 44px; font-weight: 800; margin-top: 18px; letter-spacing: -1px; }}
.card span {{ display: block; font-size: 28px; line-height: 1.35; margin-top: 14px; color: {MUTED}; }}
.big {{ font-family: 'Inter Display', 'Inter', sans-serif; font-size: 300px; font-weight: 800; line-height: .9;
  letter-spacing: -10px; color: {MINT}; margin-top: 120px; }}
.tipnum {{ font-family: 'Inter Display', 'Inter', sans-serif; font-size: 360px; font-weight: 800; line-height: .85;
  color: {MINT}; letter-spacing: -12px; margin-top: 110px; }}
.tiptitle {{ font-family: 'Inter Display', 'Inter', sans-serif; font-size: 80px; font-weight: 800; line-height: 1.05;
  letter-spacing: -2px; margin-top: 50px; }}
.tipbody {{ font-size: 38px; line-height: 1.4; margin-top: 36px; color: {MUTED}; max-width: 860px; }}
.light .tipbody {{ color: #4A5D72; }}
.contact {{ margin-top: 60px; font-size: 36px; line-height: 1.7; font-weight: 600; }}
.contact .k {{ color: {MUTED}; font-weight: 500; display: inline-block; width: 150px; }}
.steps {{ display: flex; gap: 22px; margin-top: 70px; }}
.step {{ flex: 1; padding: 36px 30px; border-radius: 20px; background: {NAVY2}; border: 1px solid rgba(255,255,255,.1); }}
.step .n {{ font-size: 64px; font-weight: 800; color: {MINT}; }}
.step b {{ display: block; font-size: 36px; margin-top: 14px; letter-spacing: -0.5px; }}
.step span {{ display: block; font-size: 26px; color: {MUTED}; margin-top: 10px; line-height: 1.35; }}
.badge {{ display: inline-flex; gap: 14px; align-items: center; margin-top: 60px; font-size: 30px; font-weight: 600;
  padding: 18px 28px; border-radius: 999px; border: 2px solid {MINT}; color: {MINT}; }}
"""

BRAND = '<div class="brand"><div class="dot"></div>plato <small>bilişim</small></div>'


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
