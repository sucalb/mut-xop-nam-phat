"""Tạo web tĩnh Mút Xốp Nam Phát từ src/data.json (chỉ dùng thư viện chuẩn của Python).

Chạy ở thư mục gốc repo:  python3 src/build.py
Sinh ra: index.html, danh-muc/<slug>/index.html, san-pham/<slug>/index.html, tim-kiem/index.html,
assets/js/san-pham.js (dữ liệu cho ô tìm kiếm). Mọi đường dẫn là tương đối nên chạy được ở
GitHub Pages (https://<user>.github.io/<repo>/) lẫn mở thẳng từ máy.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "src" / "data.json").read_text(encoding="utf-8"))

SITE = "Mút Xốp Nam Phát"
COMPANY = "Công ty TNHH SX Mút Xốp Nam Phát"
HOTLINE = "0325738883"
HOTLINE_2 = "0916527808"
FACTORIES = [  # theo mô tả sản phẩm trên web hiện tại của khách (chỉ ghi phường/khu, tỉnh)
    ("Nhà máy phía Nam", "P. Bình Hòa, TP Thuận An, Bình Dương"),
    ("Nhà máy phía Bắc", "Ngọc Thiện, Bắc Ninh"),
    ("Nhà máy miền Trung", "P. Bình Định, TX An Nhơn, Bình Định"),
]

e = html.escape


def phone(p):
    return f"{p[:4]}.{p[4:7]}.{p[7:]}"


def tidy(name):  # "Xốp Hơi Bong Bóng 20Cm X 100m" -> "Xốp Hơi Bong Bóng 20cm x 100m"
    name = re.sub(r"(\d)Cm\b", r"\1cm", name.strip())
    return re.sub(r" X (\d)", r" x \1", name)


CATS = DATA["categories"]
PRODUCTS = [dict(p, name=tidy(p["name"])) for p in DATA["products"]]
CAT = {c["slug"]: c for c in CATS}
for c in CATS:
    c["items"] = [p for p in PRODUCTS if p["cat"] == c["slug"]]

ICON = {
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "factory": '<path d="M3 21V10l6 3.5V10l6 3.5V6h6v15z"/><path d="M7 17h2M12 17h2M17 17h2"/>',
    "cut": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.2 8.2 20 20M8.2 15.8 20 4"/>',
    "truck": '<path d="M2 6h12v10H2zM14 10h4l4 4v2h-8z"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h8M8 13h5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="m5 12 4 4 10-10"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
}


def icon(name, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


def card(p, r):
    return f"""<a class="card" href="{r}san-pham/{p['slug']}/">
  <span class="card-img"><img src="{r}img/sp/{p['slug']}.jpg" alt="{e(p['name'])}" width="600" height="600" loading="lazy"></span>
  <span class="card-body"><span class="card-name">{e(p['name'])}</span>
  <span class="card-price">Liên hệ: <b>{phone(HOTLINE)}</b></span></span>
</a>"""


def page(r, title, desc, body, active=""):
    nav_cats = "".join(f'<li><a href="{r}danh-muc/{c["slug"]}/">{e(c["name"])}</a></li>' for c in CATS)

    def cur(k):
        return ' aria-current="page"' if k == active else ""

    footer_cats = "".join(f'<li><a href="{r}danh-muc/{c["slug"]}/">{e(c["name"])}</a></li>' for c in CATS)
    factories = "".join(f"<li>{icon('pin')}<span><b>{e(n)}</b>{e(a)}</span></li>" for n, a in FACTORIES)
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow"><!-- bản demo: không cho Google lập chỉ mục, tránh trùng nội dung với web thật -->
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{r}img/brand/hero-xop.jpg">
<meta name="theme-color" content="#2c6985">
<link rel="icon" href="{r}img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/site.css">
</head>
<body data-root="{r}">
<a class="skip" href="#noi-dung">Bỏ qua, tới nội dung</a>
<div class="topbar"><div class="wrap">
  <span>Xưởng sản xuất trực tiếp · Giao hàng toàn quốc</span>
  <span class="topbar-r"><a href="tel:{HOTLINE}">{phone(HOTLINE)}</a><a href="tel:{HOTLINE_2}">{phone(HOTLINE_2)}</a></span>
</div></div>
<header class="header"><div class="wrap header-in">
  <a class="logo" href="{r}"><img src="{r}img/brand/logo-nam-phat.png" alt="{SITE}" width="510" height="114"></a>
  <form class="search" action="{r}tim-kiem/" role="search" autocomplete="off">
    <label class="sr" for="q">Tìm sản phẩm</label>
    <input id="q" name="q" type="search" placeholder="Tìm xốp hơi, PE foam, băng keo…">
    <button type="submit" aria-label="Tìm">{icon('search')}</button>
    <div class="suggest" hidden></div>
  </form>
  <a class="hot" href="tel:{HOTLINE}">{icon('phone', 'i hot-i')}<span><small>Hotline báo giá</small><b>{phone(HOTLINE)}</b></span></a>
  <button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Mở menu">{icon('menu')}</button>
</div>
<nav class="nav" id="nav" aria-label="Menu chính"><div class="wrap"><ul>
  <li><a href="{r}"{cur('home')}>Trang chủ</a></li>
  <li><a href="{r}#gioi-thieu">Giới thiệu</a></li>
  <li class="has-sub"><a href="{r}#danh-muc"{cur('cat')}>Sản phẩm</a><ul class="sub">{nav_cats}</ul></li>
  <li><a href="{r}#lien-he">Liên hệ</a></li>
</ul></div></nav>
</header>
<main id="noi-dung">
{body}
</main>
<footer class="footer"><div class="wrap footer-grid">
  <div><img class="footer-logo" src="{r}img/brand/logo-nam-phat.png" alt="{SITE}" width="510" height="114" loading="lazy">
    <p>{COMPANY}. Nhà xưởng trên 3.000 m², sản xuất xốp hơi, mút xốp PE foam, màng PE và vật tư đóng gói.</p></div>
  <div><h2>Sản phẩm</h2><ul class="footer-links">{footer_cats}</ul></div>
  <div><h2>Nhà máy</h2><ul class="footer-addr">{factories}</ul></div>
  <div><h2>Liên hệ</h2><ul class="footer-links">
    <li><a href="tel:{HOTLINE}">Hotline: {phone(HOTLINE)}</a></li>
    <li><a href="tel:{HOTLINE_2}">Hotline 2: {phone(HOTLINE_2)}</a></li>
    <li><a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">Nhắn Zalo</a></li>
  </ul></div>
</div><div class="wrap footer-bottom">© 2026 {COMPANY}</div></footer>
<div class="float" aria-label="Liên hệ nhanh">
  <a class="float-zalo" href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">Zalo</a>
  <a class="float-call" href="tel:{HOTLINE}" aria-label="Gọi {phone(HOTLINE)}">{icon('phone')}<span>Gọi ngay</span></a>
</div>
<script src="{r}assets/js/san-pham.js"></script>
<script src="{r}assets/js/site.js"></script>
</body>
</html>
"""


def buy_buttons():
    return f"""<div class="buy">
  <a class="btn btn-primary" href="tel:{HOTLINE}">{icon('phone')}Gọi đặt hàng {phone(HOTLINE)}</a>
  <a class="btn btn-zalo" href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">Nhắn Zalo báo giá</a>
</div>"""


def write(path, text):
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def home():
    r = ""
    tiles = "".join(f"""<a class="tile" href="#{c['slug']}">
  <span class="tile-img"><img src="img/sp/{c['cover']}.jpg" alt="{e(c['name'])}" width="600" height="600" loading="lazy"></span>
  <span class="tile-name">{e(c['name'])}</span><span class="tile-count">{len(c['items'])} sản phẩm</span>
</a>""" for c in CATS)
    sections = "".join(f"""<section class="cat-sec" id="{c['slug']}">
<div class="wrap">
  <div class="sec-head"><h2>{e(c['name'])}</h2><a class="more" href="danh-muc/{c['slug']}/">Xem tất cả {len(c['items'])} sản phẩm {icon('arrow')}</a></div>
  <div class="grid">{''.join(card(p, r) for p in c['items'][:4])}</div>
</div></section>""" for c in CATS)
    body = f"""<section class="hero"><div class="wrap hero-in">
  <div class="hero-text" data-enter>
    <p class="eyebrow">{COMPANY}</p>
    <h1>Xốp hơi, mút xốp PE foam và vật tư đóng gói sản xuất tại xưởng</h1>
    <p class="lead">Nhà xưởng trên 3.000 m². Nhận cắt khổ, làm túi theo kích thước, giao hàng toàn quốc.</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="tel:{HOTLINE}">{icon('phone')}Gọi báo giá {phone(HOTLINE)}</a>
      <a class="btn btn-ghost" href="#danh-muc">Xem sản phẩm</a>
    </div>
  </div>
  <div class="hero-img" data-enter><img src="img/brand/hero-xop.jpg" alt="Cuộn xốp hơi và mút xốp PE foam của Nam Phát" width="660" height="480"></div>
</div>
<div class="wrap"><ul class="usp">
  <li>{icon('factory')}<span><b>Nhà xưởng 3.000 m²</b>Sản xuất trực tiếp, giá tận xưởng</span></li>
  <li>{icon('cut')}<span><b>Cắt theo yêu cầu</b>Cắt khổ, làm túi, in logo</span></li>
  <li>{icon('truck')}<span><b>Giao toàn quốc</b>3 nhà máy Nam, Bắc, Trung</span></li>
  <li>{icon('chat')}<span><b>Báo giá qua Zalo</b>Gửi kích thước, nhận giá ngay</span></li>
</ul></div></section>

<section class="cats" id="danh-muc"><div class="wrap">
  <h2 class="title">Danh mục <span>sản phẩm</span></h2>
  <div class="tiles">{tiles}</div>
</div></section>
{sections}
<section class="about" id="gioi-thieu"><div class="wrap about-in">
  <div class="about-img"><img src="img/sp/xop-hoi-kho-1m4-boc-hang-chong-soc-nam-phat.jpg" alt="Kho xốp hơi khổ 1m4 tại xưởng Nam Phát" width="600" height="600" loading="lazy"></div>
  <div>
    <h2 class="title title-left">Về <span>Nam Phát</span></h2>
    <p>{COMPANY} có văn phòng và nhà xưởng trên 3.000 m², dây chuyền sản xuất hiện đại cùng đội ngũ công nhân kỹ thuật lành nghề.</p>
    <p>Xưởng sản xuất xốp hơi bong bóng, mút xốp PE foam, túi xốp, ống foam và cung cấp màng PE, băng keo, thùng carton để khách đóng gói trọn bộ ở một nơi.</p>
    <ul class="checks">
      <li>{icon('check')}Xốp hơi từ hạt nhựa LDPE, nhiều khổ từ 20cm đến 1m4</li>
      <li>{icon('check')}Mút xốp PE foam dày 0.5mm đến 5mm, cắt tấm theo yêu cầu</li>
      <li>{icon('check')}Ba nhà máy giao hàng nhanh cho cả ba miền</li>
    </ul>
  </div>
</div></section>

<section class="cta" id="lien-he"><div class="wrap cta-in">
  <div><h2>Cần báo giá theo số lượng?</h2>
  <p>Gọi hoặc nhắn Zalo kích thước, số lượng và nơi giao. Nam Phát báo giá và thời gian giao ngay trong ngày.</p></div>
  <div class="cta-actions">
    <a class="btn btn-light" href="tel:{HOTLINE}">{icon('phone')}{phone(HOTLINE)}</a>
    <a class="btn btn-zalo" href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">Nhắn Zalo</a>
  </div>
</div></section>"""
    write("index.html", page(r, f"{SITE} – Xốp hơi, mút xốp PE foam, vật tư đóng gói",
                             "Xưởng sản xuất xốp hơi bong bóng, mút xốp PE foam, màng PE, băng keo, thùng carton. Giao hàng toàn quốc.",
                             body, "home"))


def side_cats(r, current):
    return "".join(
        f'<li><a href="{r}danh-muc/{c["slug"]}/"{" aria-current=\"page\"" if c["slug"] == current else ""}>{e(c["name"])}<span>{len(c["items"])}</span></a></li>'
        for c in CATS)


def category(c):
    r = "../../"
    body = f"""<div class="pagehead"><div class="wrap">
  <nav class="crumbs" aria-label="Đường dẫn"><a href="{r}">Trang chủ</a><span>/</span><span>{e(c['name'])}</span></nav>
  <h1>{e(c['name'])}</h1><p>{len(c['items'])} sản phẩm · Liên hệ để nhận báo giá theo số lượng</p>
</div></div>
<div class="wrap with-side">
  <aside class="side"><h2>Danh mục</h2><ul>{side_cats(r, c['slug'])}</ul></aside>
  <div class="grid grid-3">{''.join(card(p, r) for p in c['items'])}</div>
</div>"""
    write(f"danh-muc/{c['slug']}/index.html",
          page(r, f"{c['name']} – {SITE}", f"{c['name']} giá tận xưởng: {', '.join(p['name'] for p in c['items'][:3])}.", body, "cat"))


def product(p):
    r = "../../"
    c = CAT[p["cat"]]
    related = [q for q in c["items"] if q is not p][:4]
    if len(related) < 4:
        related += [q for q in PRODUCTS if q["cat"] != p["cat"]][: 4 - len(related)]
    desc = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p["specs"])).strip()[:155]
    body = f"""<div class="wrap">
  <nav class="crumbs crumbs-plain" aria-label="Đường dẫn"><a href="{r}">Trang chủ</a><span>/</span><a href="{r}danh-muc/{c['slug']}/">{e(c['name'])}</a><span>/</span><span>{e(p['name'])}</span></nav>
  <div class="pd">
    <div class="pd-img" data-enter><img src="{r}img/sp/{p['slug']}.jpg" alt="{e(p['name'])}" width="600" height="600"></div>
    <div class="pd-info" data-enter>
      <a class="pd-cat" href="{r}danh-muc/{c['slug']}/">{e(c['name'])}</a>
      <h1>{e(p['name'])}</h1>
      <div class="pd-price"><span>Giá</span><b>Liên hệ</b><a href="tel:{HOTLINE}">{phone(HOTLINE)}</a></div>
      <div class="pd-specs">{p['specs']}</div>
      {buy_buttons()}
      <ul class="pd-commit">
        <li>{icon('factory')}Hàng sản xuất tại xưởng</li>
        <li>{icon('cut')}Cắt khổ, in logo theo yêu cầu</li>
        <li>{icon('truck')}Giao nhanh, đóng gói kỹ</li>
      </ul>
    </div>
  </div>
</div>
<section class="pd-body"><div class="wrap pd-body-in">
  <article class="prose"><h2 class="tab">Thông tin sản phẩm</h2>{p['body'] or '<p>Liên hệ để nhận thông số chi tiết.</p>'}</article>
  <aside class="side side-sticky"><h2>Danh mục</h2><ul>{side_cats(r, c['slug'])}</ul>
    <div class="side-cta"><b>Cần tư vấn?</b><a href="tel:{HOTLINE}">{phone(HOTLINE)}</a><a href="https://zalo.me/{HOTLINE}" target="_blank" rel="noopener">Nhắn Zalo</a></div></aside>
</div></section>
<section class="related"><div class="wrap">
  <h2 class="title">Sản phẩm <span>cùng loại</span></h2>
  <div class="grid">{''.join(card(q, r) for q in related)}</div>
</div></section>"""
    write(f"san-pham/{p['slug']}/index.html", page(r, f"{p['name']} – {SITE}", desc, body, "cat"))


def search_page():
    r = "../"
    body = f"""<div class="pagehead"><div class="wrap">
  <nav class="crumbs" aria-label="Đường dẫn"><a href="{r}">Trang chủ</a><span>/</span><span>Tìm kiếm</span></nav>
  <h1 id="kq-title">Tìm sản phẩm</h1><p id="kq-sub">Gõ tên sản phẩm, kích thước hoặc độ dày vào ô tìm kiếm.</p>
</div></div>
<div class="wrap"><div class="grid" id="kq"></div>
<div class="empty" id="kq-empty" hidden><p>Chưa có sản phẩm khớp. Gọi <a href="tel:{HOTLINE}">{phone(HOTLINE)}</a> để được tư vấn, hoặc xem các danh mục:</p>
<ul class="chips">{''.join(f'<li><a href="{r}danh-muc/{c["slug"]}/">{e(c["name"])}</a></li>' for c in CATS)}</ul></div></div>"""
    write("tim-kiem/index.html", page(r, f"Tìm sản phẩm – {SITE}", "Tìm sản phẩm Mút Xốp Nam Phát.", body))


def search_data():
    rows = [{"s": p["slug"], "n": p["name"], "c": CAT[p["cat"]]["name"]} for p in PRODUCTS]
    write("assets/js/san-pham.js", "window.SAN_PHAM=" + json.dumps(rows, ensure_ascii=False) + ";\n")


if __name__ == "__main__":
    home()
    for c in CATS:
        category(c)
    for p in PRODUCTS:
        product(p)
    search_page()
    search_data()
    # tự kiểm tra: mọi ảnh và trang mà các link trỏ tới đều tồn tại
    missing = [p["slug"] for p in PRODUCTS if not (ROOT / "img/sp" / f"{p['slug']}.jpg").exists()]
    assert not missing, f"thiếu ảnh: {missing}"
    print(f"Đã tạo {1 + len(CATS) + len(PRODUCTS) + 1} trang")
