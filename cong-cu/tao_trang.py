# Tạo trang riêng cho từng sản phẩm, phần giới thiệu ở trang chủ và sitemap.
import re, json, html, pathlib, datetime
from noi_dung import *
R = pathlib.Path(__file__).resolve().parent.parent
U = "https://buoitruahe.shop"
js = (R/"js/data.js").read_text("utf-8")
g = lambda k, s: (re.search(k + r': "([^"]*)"', s) or [0, ""])[1]
NGAY, SHOPID = g("priceDate", js), g("shopId", js)
P = []
for line in re.findall(r"^\s*\{ id: \"\d+\".*$", js, re.M):
    p = {k: g(k, line) for k in ("id", "cat", "slug", "short", "name", "img")}
    p["price"] = int(re.search(r"price: (\d+)", line)[1]); o = re.search(r"off: (\d+)", line); p["off"] = o and o[1]
    assert p["slug"] == SP[p["id"]]["slug"], p["id"]; P.append(p)
assert len(P) == len(SP)
BY = {p["id"]: p for p in P}
vnd = lambda n: f"{n:,}".replace(",", ".") + "₫"
esc = html.escape
txt = lambda s: html.unescape(re.sub("<[^>]+>", "", s))
url = lambda p: f"/san-pham/{p['slug']}/"
buy = lambda p: f"https://shopee.vn/product/{SHOPID}/{p['id']}"
EXT = 'target="_blank" rel="noopener"'
idx = (R/"index.html").read_text("utf-8")
icons = re.search(r"<svg hidden>.*?</svg>\s*(?=<script)", idx, re.S)[0]
favicon = re.search(r'<link rel="icon".*', idx)[0]
fix = lambda s: re.sub(r'href="#(?!i-)', 'href="/#', s).replace('href="images/', 'href="/images/').replace('/#trang-chu"', '/"')
foot = fix(re.search(r'<footer class="foot">.*?</footer>', idx, re.S)[0]).replace('<div id="contact"></div>', "<p>Địa chỉ: " + esc(g("address", js)) + "</p>")
tabs = fix(re.search(r'<nav class="tabs".*?</nav>', idx, re.S)[0])
logo = fix(re.search(r'<a class="logo" .*?</a>', idx, re.S)[0])
nav = fix(re.search(r'<nav class="bar-nav".*?</nav>', idx, re.S)[0])
cart = re.search(r'<a class="head-link cart".*?</a>', idx, re.S)[0]
ORG = {"@type": "OnlineStore", "@id": U + "/#shop", "name": "Buổi Trưa Hè", "alternateName": ["buoitruahe", "buoitruahe.shop"], "url": U + "/", "logo": U + "/images/logo.webp", "description": txt(GIOI_THIEU), "address": {"@type": "PostalAddress", "addressLocality": "TP. Hồ Chí Minh", "addressCountry": "VN"}, "sameAs": ["https://shopee.vn/buoitruahe"]}
ld = lambda *a: '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(a)}, ensure_ascii=False).replace("</", "<\\/") + "</script>"
faqld = lambda f: {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in f]}
crumb = lambda *c: {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": U + u} for i, (n, u) in enumerate(c)]}
faq = lambda f: '<h2>Câu hỏi thường gặp</h2>' + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in f)
card = lambda p: f'<article class="card"><a href="{url(p)}"><span class="pic"><img src="/{p["img"]}" alt="{esc(p["short"])}" loading="lazy"></span><strong>{vnd(p["price"])}</strong><h3>{esc(p["name"])}</h3></a></article>'

def page(path, title, desc, img, body, data, typ):
    out = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{U}{path}">
<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="Buổi Trưa Hè">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{U}{path}">
<meta property="og:image" content="{U}/{img}">
{favicon}
<link rel="stylesheet" href="/css/style.css">
{data}
</head>
<body>
<a class="skip" href="#main">Đến nội dung chính</a>
<header class="wrap head sub-head">
  {logo}
  {cart}
</header>
<div class="wrap"><div class="bar">{nav}</div></div>
<main id="main" class="wrap art">
{body}
</main>
{foot}
{tabs}
{icons}</body>
</html>
'''
    f = R/path.strip("/")/"index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(out, "utf-8", newline="\n")

urls = ["/"]
for p in P:
    s = SP[p["id"]]; gia = f"{vnd(p['price'])}, ghi nhận ngày {NGAY}. Giá và khuyến mại mới nhất xem trên Shopee."
    f = [(q, a.replace("{gia}", gia)) for q, a in s["faq"] + THEM[p["id"]]["faq"]] + [(f"Mua {p['short'][0].lower() + p['short'][1:]} ở đâu?", "Bạn đặt tại gian hàng Buổi Trưa Hè trên Shopee. Chọn mẫu, số lượng rồi thanh toán trên Shopee.")]
    others = [o for o in P if o is not p and o["cat"] == p["cat"]] + [o for o in P if o["cat"] != p["cat"] and o is not p]
    wish = "<h2>Gợi ý lời chúc để viết</h2><ul>" + "".join(f"<li>{w}</li>" for w in s["wish"]) + '</ul><p>Xem thêm <a href="/bai-viet/viet-gi-trong-thiep/">cách viết thiệp và lời chúc theo từng dịp</a>.</p>' if s["wish"] else ""
    br = "<p>Trên sản phẩm có in tên Meow trenmay.</p>" if s["brand"] else ""
    m = THEM[p["id"]]; ten = m.get("ten")
    nhanh = "<h2>Thông tin nhanh</h2><table><tbody>" + "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in [("Loại", m["loai"]), ("Giá", f"{vnd(p['price'])} (ngày {NGAY})"), ("Dịp phù hợp", m["dip"]), ("Nơi bán", "Shopee Buổi Trưa Hè")]) + "</tbody></table>"
    chon = f"<h2>{'Đựng được giấy gì?' if ten else 'Nên chọn mẫu nào?'}</h2><table><thead><tr><th>{ten or 'Bạn tặng cho'}</th><th>{m.get('goi', 'Mẫu gợi ý')}</th></tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in m["chon"]) + "</tbody></table>" + ("" if ten else "<p>Mẫu còn hàng xem ở phần phân loại trên Shopee.</p>")
    body = f'''<nav class="crumb" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/#dm-{p['cat']}">{ {"thiep":"Thiệp &amp; postcard","phong-bi":"Bìa thư, phong bì","bookmark":"Bookmark"}[p["cat"]] }</a></nav>
<div class="art-top"><img src="/{p['img']}" alt="{esc(s['h1'])}: {esc(txt(s['items'][0]).rstrip('.'))}" width="1024" height="1024">
<div><h1>{s['h1']}</h1><p class="lead">{s['lead']}</p>
<p class="pd-price">{vnd(p['price'])}{f' <i class="off">-{p["off"]}%</i>' if p['off'] else ''}</p>
<a class="btn" href="{buy(p)}" {EXT}>Mua trên Shopee</a><p class="sub">Giá ghi nhận ngày {NGAY}. Mẫu, số lượng và khuyến mại mới nhất xem trên Shopee.</p></div></div>
<div class="text">{nhanh}<h2>{s['h2']}</h2><ul>{"".join(f"<li>{i}</li>" for i in s['items'])}</ul>{br}
{chon}<h2>Hợp với ai</h2><p>{s['who']}</p>
{wish}
{faq(f)}</div>
<div class="sec-h"><h2>SẢN PHẨM KHÁC</h2><a href="/#tat-ca">Xem thêm</a></div><div class="grid flat five">{"".join(map(card, others[:5]))}</div>'''
    prod = {"@type": "Product", "name": s["h1"], "description": s["desc"], "image": U + "/" + p["img"], "sku": p["id"], "url": U + url(p), "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "VND", "url": buy(p), "seller": {"@id": U + "/#shop"}}}
    if s["brand"]: prod["brand"] = {"@type": "Brand", "name": "Meow trenmay"}
    page(url(p), s["h1"] + " | Buổi Trưa Hè", s["desc"], p["img"], body, ld(prod, ORG, crumb(("Trang chủ", "/"), (s["h1"], url(p))), faqld(f)), "product")
    urls.append(url(p))

b = f"/bai-viet/{BAI['slug']}/"
dip = "".join(f'<h2>{t}</h2><ul>{"".join(f"<li>{w}</li>" for w in SP[i]["wish"])}</ul><p>Thiệp hợp dịp này: <a href="{url(BY[i])}">{SP[i]["h1"]}</a>.</p>' for t, i in BAI["dip"])
body = f'''<nav class="crumb" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/bai-viet/">Bài viết</a></nav>
<div class="text"><h1>{BAI['title']}</h1><p class="lead">{BAI['lead']}</p>
<h2>Cách viết thiệp trong bốn bước</h2><ol>{"".join(f"<li>{x}</li>" for x in BAI['steps'])}</ol>
{dip}
{faq(BAI['faq'])}</div>
<div class="sec-h"><h2>THIỆP CỦA SHOP</h2><a href="/#dm-thiep">Xem thêm</a></div><div class="grid flat five">{"".join(card(p) for p in P[:5])}</div>'''
art = {"@type": "Article", "headline": BAI["title"], "description": BAI["desc"], "image": f"{U}/{P[0]['img']}", "datePublished": "2026-12-25", "inLanguage": "vi", "author": {"@id": U + "/#shop"}, "publisher": {"@id": U + "/#shop"}, "mainEntityOfPage": U + b}
page(b, BAI["title"] + " | Buổi Trưa Hè", BAI["desc"], P[0]["img"], body, ld(art, ORG, crumb(("Trang chủ", "/"), (BAI["title"], b)), faqld(BAI["faq"])), "article"); urls.append(b)

def dien(s):
    s = re.sub(r"\[\[gia:(\d+)\]\]", lambda m: vnd(BY[m[1]]["price"]), s)
    s = re.sub(r"\[\[sp:(\d+)\|([^\]]+)\]\]", lambda m: f'<a href="{url(BY[m[1]])}">{m[2]}</a>', s)
    return s.replace("[[ngay]]", NGAY)
for k in BAI_KHAC:
    b2 = f"/bai-viet/{k['slug']}/"; f = [(q, dien(a)) for q, a in k["faq"]]; im = BY[k["img"]]["img"]
    body = f'''<nav class="crumb" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › <a href="/bai-viet/">Bài viết</a></nav>
<div class="text"><h1>{k['title']}</h1><p class="lead">{dien(k['lead'])}</p>
<img class="art-img" src="/{im}" alt="{esc(SP[k['img']]['h1'])} của Buổi Trưa Hè" width="1024" height="1024">
{dien(k['than'])}
{faq(f)}</div>
<div class="sec-h"><h2>SẢN PHẨM CỦA SHOP</h2><a href="/#tat-ca">Xem thêm</a></div><div class="grid flat five">{"".join(card(p) for p in P[-5:])}</div>'''
    ar = {**art, "headline": k["title"], "description": k["desc"], "image": f"{U}/{im}", "datePublished": k["ngay"], "mainEntityOfPage": U + b2}
    page(b2, k.get("tt", k["nut"] + ": gợi ý quà nhỏ") + " | Buổi Trưa Hè", k["desc"], im, body, ld(ar, ORG, crumb(("Trang chủ", "/"), (k["title"], b2)), faqld(f)), "article"); urls.append(b2)

# Trang tự thiết kế thiệp (mẫu lấy từ thiet-ke-thiep/js/du-lieu.js)
TK = "/thiet-ke-thiep/"; dl = (R/"thiet-ke-thiep/js/du-lieu.js").read_text("utf-8")
DS_MAU = re.findall(r"\bm\('([\w-]+)', '([^']+)', '(\w+)'", dl); DS_DIP = dict(re.findall(r"^\s+(\w+): \{ ten: '([^']+)'", dl, re.M))
assert len(DS_MAU) == len(set(DS_MAU)) and all(d in DS_DIP for _, _, d in DS_MAU)
phong = "\n".join(re.findall(r'<link rel="(?:preconnect|stylesheet)" href="https://fonts[^>]*>', (R/"thiet-ke-thiep/xem.html").read_text("utf-8")))
t3 = "Tự thiết kế thiệp chúc mừng online miễn phí"
d3 = f"Tự làm thiệp online miễn phí với {len(DS_MAU)} mẫu Tết, sinh nhật, Valentine, 8/3. Thêm tên, lời chúc, nhạc rồi gửi link hoặc tải ảnh."
f3 = [(q, a) for q, a in HOI_THIET_KE]
kich = "".join(f'<script defer src="js/{x}.js"></script>' for x in ("tranh", "tranh-them", "du-lieu", "ve", "chung", "lam-thiep", "trang"))
luoi = "".join(f'<button type="button" class="tk-mau" data-id="{i}" data-dip="{d}"><canvas width="360" height="640" data-mau="{i}" aria-hidden="true"></canvas><span class="an">Thiết kế thiệp {DS_DIP[d]}: </span>{n}</button>' for i, n, d in DS_MAU)
page(TK, t3 + " | Buổi Trưa Hè", d3, "thiet-ke-thiep/anh-bia.jpg", f'''<nav class="crumb" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › Tự thiết kế thiệp</nav>
<section class="tk-dau"><div><h1>Tự thiết kế thiệp, gửi người thương</h1><p class="lead">Chọn một trong {len(DS_MAU)} mẫu, viết tên và lời chúc, thêm sticker, hiệu ứng, nhạc. Gửi bằng link, ảnh hoặc clip. Miễn phí, không cần đăng nhập.</p><button type="button" class="btn" id="bat-dau">Bắt đầu thiết kế</button></div><img src="anh-bia.jpg" alt="Ba mẫu thiệp Tết, sinh nhật và Valentine làm trên trang Buổi Trưa Hè" width="1200" height="630"></section>
<div class="sec-h"><h2>CHỌN MẪU THIỆP</h2></div><div id="loc" role="group" aria-label="Lọc mẫu theo dịp"></div>
<div class="tk-luoi">{luoi}</div>
<div class="text"><h2>Cách làm thiệp online trong 4 bước</h2><ol>{"".join(f"<li>{x}</li>" for x in BUOC_THIET_KE)}</ol>{faq(f3)}</div>
<div class="sec-h"><h2>THIỆP GIẤY ĐỂ VIẾT TAY</h2><a href="/#dm-thiep">Xem thêm</a></div><div class="grid flat five">{"".join(card(p) for p in P[:5])}</div>
<dialog class="hop" id="hop" aria-labelledby="hop-ten"><header><h2 id="hop-ten"></h2><button class="x" type="button" aria-label="Đóng">✕</button></header><div class="than" id="hop-than"></div></dialog>
<dialog class="lam" id="lam" aria-label="Thiết kế thiệp"></dialog><div id="bao" popover="manual" role="status"></div>''',
  phong + '\n<link rel="stylesheet" href="tk.css">\n' + ld({"@type": "WebApplication", "name": t3, "url": U + TK, "applicationCategory": "DesignApplication", "operatingSystem": "Web", "inLanguage": "vi", "description": d3, "image": U + TK + "anh-bia.jpg", "offers": {"@type": "Offer", "price": 0, "priceCurrency": "VND"}, "publisher": {"@id": U + "/#shop"}}, ORG, crumb(("Trang chủ", "/"), (t3, TK)), faqld(f3)) + kich, "website"); urls.append(TK)

# Trang tổng hợp bài viết
ds = [(k["slug"], k["title"], k["desc"]) for k in reversed(BAI_KHAC)] + [(BAI["slug"], BAI["title"], BAI["desc"])]
td = "Bài viết: lời chúc, quà tặng, thư tay"; md = "Các bài hướng dẫn của Buổi Trưa Hè: mẫu lời chúc theo dịp, gợi ý quà tặng nhỏ, cách viết thiệp và chọn bao thư."
page("/bai-viet/", td + " | Buổi Trưa Hè", md, P[0]["img"], f'''<nav class="crumb" aria-label="Đường dẫn"><a href="/">Trang chủ</a> › Bài viết</nav>
<div class="text"><h1>{td}</h1><p class="lead">{md}</p>{"".join(f'<h2><a href="/bai-viet/{a}/">{x}</a></h2><p>{y}</p>' for a, x, y in ds)}</div>''', ld(ORG, {"@type": "CollectionPage", "name": td, "url": U + "/bai-viet/"}, crumb(("Trang chủ", "/"), ("Bài viết", "/bai-viet/"))), "website"); urls.append("/bai-viet/")

# Trang chủ: chèn vào giữa các dấu <!--x--> ... <!--/x-->
hd = [(q, a.replace("{ngay}", NGAY)) for q, a in HOI_DAP]
def put(k, v):
    global idx
    idx, n = re.subn(rf"<!--{k}-->.*?<!--/{k}-->", lambda m: f"<!--{k}-->{v}<!--/{k}-->", idx, flags=re.S); assert n == 1, k
put("ld", ld(ORG, {"@type": "WebSite", "name": "Buổi Trưa Hè", "alternateName": ["buoitruahe", "buoitruahe.shop"], "url": U + "/", "inLanguage": "vi", "publisher": {"@id": U + "/#shop"}}, {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": U + url(p), "name": SP[p["id"]]["h1"]} for i, p in enumerate(P)]}, faqld(hd)))
put("sp", f'<div class="wrap"><h1>Buổi Trưa Hè – Thiệp và văn phòng phẩm</h1><h2>Sản phẩm của shop</h2><div class="grid flat">{"".join(map(card, P))}</div></div>')
put("gt", f'<section class="wrap about"><div class="sec-h"><h2>VỀ BUỔI TRƯA HÈ</h2></div><div class="text"><p>{GIOI_THIEU}</p>{faq(hd)}<h2>Tự thiết kế thiệp</h2><p><a href="{TK}">Làm thiệp chúc mừng online miễn phí</a> với {len(DS_MAU)} mẫu, gửi bằng link, ảnh hoặc clip.</p><h2>Bài viết</h2><ul><li><a href="{b}">{BAI["title"]}</a></li>{"".join(f'<li><a href="/bai-viet/{k["slug"]}/">{k["title"]}</a></li>' for k in BAI_KHAC)}</ul></div></section>')
(R/"index.html").write_text(idx, "utf-8", newline="\n")
# Gắn số phiên bản theo nội dung tệp, để trình duyệt không dùng bản cũ sau khi cập nhật
import hashlib
def pb(m, thu):
    tep = (R if m[2][0] == "/" else thu)/m[2].lstrip("/")
    return f'{m[1]}="{m[2]}?v={hashlib.sha1(tep.read_bytes().replace(bytes([13]), b"")).hexdigest()[:8]}"'
for h in R.rglob("*.html"):
    s = h.read_text("utf-8"); n = re.sub(r'(href|src)="((?!https?:|data:)[^"?#]+\.(?:css|js))(?:\?v=\w+)?"', lambda m: pb(m, h.parent), s)
    if n != s: h.write_text(n, "utf-8", newline="\n")
d = datetime.date.today().isoformat()
(R/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{U}{u}</loc><lastmod>{d}</lastmod></url>\n" for u in urls) + "</urlset>\n", "utf-8")
(R/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n", "utf-8")
for p in P:
    s = SP[p["id"]]; print(len(s["h1"] + " | Buổi Trưa Hè"), len(s["desc"]), p["slug"])
print(len(urls), "trang")
