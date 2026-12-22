"""共通ヘッダー・フッターを各ページに差し込んで HTML を書き出す。
使い方: python3 build.py   （pages/*.html → ./*.html）
"""
import pathlib, re

ROOT = pathlib.Path(__file__).parent
SITE_URL = "https://marais.co.jp/"

NAV = [
    ("index.html#about", "GOATについて", "about"),
    ("index.html#work", "お仕事", None),
    ("index.html#flow", "ご利用の流れ", None),
    ("index.html#office", "事業所情報", None),
    ("ec.html", "物販代行", "ec"),
    ("cleaning.html", "清掃代行", "cleaning"),
]

HEAD = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}img/ogp.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="google-site-verification" content="R8UAGRc12L2dRGkrX6KynYFcTC_PrOb49aAnZQQxa30">
<link rel="canonical" href="{url}">
<link rel="icon" href="img/favicon.png">
{jsonld}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700&family=Zen+Maru+Gothic:wght@700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip" href="#main">本文へ移動</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/logo.png" alt="" width="44" height="44"><span>就労継続支援A型事業所 GOAT<small>福岡市東区</small></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="gnav"><i></i><i></i><i></i>メニュー</button>
    <nav class="gnav" id="gnav" aria-label="メインメニュー">
      <ul>
{nav}
        <li><a class="nav-cta" href="contact.html">見学・お問い合わせ</a></li>
      </ul>
    </nav>
  </div>
</header>
<main id="main">
"""

FOOT = """</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-brand">
      <img src="img/logo.png" alt="GOAT" width="64" height="64">
      <p>就労継続支援A型事業所 GOAT<br>運営：Marais株式会社<br>〒812-0063 福岡県福岡市東区原田4-25-1<br>TEL 092-214-2786</p>
    </div>
    <div class="foot-cols">
      <div>
        <h3>働きたい方へ</h3>
        <ul>
          <li><a href="about.html">GOATについて</a></li>
          <li><a href="index.html#work">お仕事</a></li>
          <li><a href="index.html#flow">ご利用の流れ</a></li>
          <li><a href="index.html#faq">よくある質問</a></li>
        </ul>
      </div>
      <div>
        <h3>企業の方へ</h3>
        <ul>
          <li><a href="ec.html">物販代行・EC代行</a></li>
          <li><a href="ec.html#price">物販代行の料金</a></li>
          <li><a href="cleaning.html">民泊・ホテル清掃代行</a></li>
        </ul>
      </div>
      <div>
        <h3>GOAT</h3>
        <ul>
          <li><a href="contact.html">お問い合わせ</a></li>
          <li><a href="shogu.html">処遇改善の取り組み</a></li>
          <li><a href="privacy.html">プライバシーポリシー</a></li>
          <li><a href="https://www.instagram.com/syurou.goat/">Instagram</a></li>
          <li><a href="https://www.tiktok.com/@syurou.goat0901">TikTok</a></li>
        </ul>
      </div>
    </div>
    <p class="copyright">© 2025 Marais株式会社</p>
  </div>
</footer>
<script src="js/site.js"></script>
</body>
</html>
"""


JSONLD = {
    "cleaning.html": '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Service", "name": "民泊清掃・ホテル清掃代行", "serviceType": "清掃代行", "description": "民泊清掃・ホテルの客室清掃を、支援員同行のチームで代行します。リネン交換・備品補充・清掃前後の写真報告に対応。", "areaServed": [{"@type": "City", "name": "福岡市"}, {"@type": "City", "name": "糸島市"}, {"@type": "City", "name": "太宰府市"}, {"@type": "City", "name": "春日市"}, {"@type": "City", "name": "大野城市"}, {"@type": "City", "name": "筑紫野市"}, {"@type": "City", "name": "古賀市"}, {"@type": "City", "name": "粕屋町"}, {"@type": "City", "name": "志免町"}, {"@type": "City", "name": "新宮町"}], "url": "https://marais.co.jp/cleaning.html", "provider": {"@type": "LocalBusiness", "name": "就労継続支援A型事業所 GOAT", "telephone": "+81-92-214-2786", "address": {"@type": "PostalAddress", "addressRegion": "福岡県", "addressLocality": "福岡市東区", "streetAddress": "原田4-25-1"}}}</script>',
    "index.html": '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "LocalBusiness", "name": "就労継続支援A型事業所 GOAT", "alternateName": "GOAT", "url": "https://marais.co.jp/", "logo": "https://marais.co.jp/img/logo.png", "image": "https://marais.co.jp/img/ogp.jpg", "telephone": "+81-92-214-2786", "address": {"@type": "PostalAddress", "postalCode": "812-0063", "addressRegion": "福岡県", "addressLocality": "福岡市東区", "streetAddress": "原田4-25-1", "addressCountry": "JP"}, "openingHours": "Mo-Fr 09:00-18:00", "parentOrganization": {"@type": "Organization", "name": "Marais株式会社"}, "sameAs": ["https://www.instagram.com/syurou.goat/", "https://www.tiktok.com/@syurou.goat0901"]}</script>',
    "ec.html": '<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Service", "name": "物販代行・EC代行（撮影・出品・梱包・発送代行）", "serviceType": "物販代行", "areaServed": "JP", "url": "https://marais.co.jp/ec.html", "provider": {"@type": "LocalBusiness", "name": "就労継続支援A型事業所 GOAT", "telephone": "+81-92-214-2786", "address": {"@type": "PostalAddress", "addressRegion": "福岡県", "addressLocality": "福岡市東区", "streetAddress": "原田4-25-1"}}, "offers": [{"@type": "Offer", "name": "お任せフルパック", "price": "1000", "priceCurrency": "JPY"}, {"@type": "Offer", "name": "撮影パック", "price": "600", "priceCurrency": "JPY"}, {"@type": "Offer", "name": "撮影＋発送代行プラン", "price": "900", "priceCurrency": "JPY"}, {"@type": "Offer", "name": "保管＋発送プラン", "price": "500", "priceCurrency": "JPY"}, {"@type": "Offer", "name": "発送のみ", "price": "300", "priceCurrency": "JPY"}]}</script>',
}


def render(src: pathlib.Path):
    text = src.read_text(encoding="utf-8")
    m = re.match(r"<!--\s*title:(.*?)\n\s*desc:(.*?)\n\s*current:(.*?)\s*-->\n", text, re.S)
    title, desc, current = (s.strip() for s in m.groups())
    body = text[m.end():]
    nav = "\n".join(
        f'        <li><a href="{href}"{" aria-current=\"page\"" if key and key == current else ""}>{label}</a></li>'
        for href, label, key in NAV
    )
    url = SITE_URL + ("" if src.name == "index.html" else src.name)
    jsonld = JSONLD.get(src.name, "")
    out = HEAD.format(title=title, desc=desc, url=url, site=SITE_URL, nav=nav, jsonld=jsonld) + body + FOOT
    (ROOT / src.name).write_text(out, encoding="utf-8")
    print("built", src.name)


for p in sorted((ROOT / "pages").glob("*.html")):
    render(p)
