# Tạo toàn bộ trang web từ js/data.js (giá, sản phẩm), noi_dung.py, noi_dung_trang.py và khung.py.
# Chạy từ thư mục gốc của trang: python cong-cu/tao_trang.py
import re, json, html, datetime, hashlib, unicodedata
from khung import *
from noi_dung import *
from noi_dung_trang import *
from noi_dung_dip import *
from danh_muc_sap_co import DS_SAP_CO
from noi_dung_handmade import BAI_HANDMADE
from noi_dung_the_chuc import BAI_THE_CHUC
from bo_bookmark import BO_DS
import time
from noi_dung_tet import BAI_TET
from noi_dung_tet_tre import BAI_TET_TRE
from noi_dung_ong_tao import BAI_ONG_TAO
from noi_dung_ngay_30 import BAI_NGAY_30
from noi_dung_hot_tet import BAI_HOT_TET, BAI_JUNK
BAI_TET = BAI_TET + BAI_TET_TRE + BAI_ONG_TAO + BAI_NGAY_30 + BAI_HOT_TET
from noi_dung_nha_cua import BAI_NHA_CUA
from noi_dung_sinh_nhat import BAI_SINH_NHAT
from noi_dung_valentine import BAI_VALENTINE
from noi_dung_giay_to_vui import BAI_GIAY_TO
from noi_dung_thu_postcard import BAI_THU
from noi_dung_dong_vien import BAI_DONG_VIEN
from noi_dung_hot import BAI_HOT
from noi_dung_ca_phe import BAI_CA_PHE
from noi_dung_ban_than import BAI_BAN_THAN
from noi_dung_thi_tot import BAI_THI_TOT
from noi_dung_thiep_nam_moi import BAI_THIEP_NAM_MOI
from noi_dung_viet_bookcard import BAI_VIET_BOOKCARD
from noi_dung_thang_1 import BAI_THANG_1
from noi_dung_thang_1b import BAI_THANG_1B
from noi_dung_bookmark_vui import BAI_BOOKMARK_VUI
from bang_tin import BANG_TIN
BAI_KHAC = BAI_KHAC + BAI_NHA_CUA + BAI_HANDMADE + BAI_THE_CHUC + BAI_TET + BAI_VALENTINE + BAI_SINH_NHAT + BAI_GIAY_TO + BAI_THU + BAI_DONG_VIEN + BAI_HOT + BAI_CA_PHE + BAI_BAN_THAN + BAI_THI_TOT + BAI_THIEP_NAM_MOI + BAI_VIET_BOOKCARD + BAI_THANG_1 + BAI_THANG_1B + BAI_BOOKMARK_VUI + BAI_JUNK
# Windows đôi khi khoá tệp vừa ghi (quét virus, lập chỉ mục) và báo lỗi: chờ rồi ghi lại, tối đa khoảng 6 giây
def ghi(tep, chu):
    for lan in range(12):
        try: return tep.write_text(chu, "utf-8", newline="\n")
        except OSError:
            if lan == 11: raise
            time.sleep(.5)
R = GOC; U = "https://buoitruahe.shop"; HOM_NAY = datetime.date.today().isoformat()
js = (R/"js/data.js").read_text("utf-8")
g = lambda k, s: (re.search(r"\b" + k + r': "([^"]*)"', s) or [0, ""])[1]
NGAY, SHOPID = g("priceDate", js), g("shopId", js)

# ---------- Dữ liệu ----------
P = []
for line in re.findall(r'^\s*\{ id: "\d+".*$', js, re.M):
    p = {k: g(k, line) for k in ("id", "cat", "slug", "short", "name", "img")}
    p["price"] = int(re.search(r"price: (\d+)", line)[1]); o = re.search(r"off: (\d+)", line); p["off"] = o and o[1]
    assert p["slug"] == SP[p["id"]]["slug"] and p["id"] in BANG and p["id"] in THEM, p["id"]; P.append(p)
assert len(P) == len(SP)
BY = {p["id"]: p for p in P}
CAT = [dict(id=a, ten=html.escape(b), banner=[html.escape(c), html.escape(d)], art=e) for a, b, c, d, e in re.findall(r'\{ id: "([\w-]+)", name: "([^"]+)", banner: \["([^"]+)", "([^"]+)"\], art: "(\w+)" \}', js)]
trong = lambda c: [p for p in P if p["cat"] == c["id"]]
CO, SAP = [c for c in CAT if trong(c)], [c for c in CAT if not trong(c)]
SAP_HIEN = []  # 30/12/2026 anh duyệt ẩn danh mục chưa có hàng. Muốn hiện lại: SAP_HIEN = SAP, và bỏ trang đó khỏi AN_GOOGLE
AN_GOOGLE = {"/bai-viet/thong-tac-bon-rua-bat/", "/danh-muc/handmade/"}  # vẫn mở được bằng đường dẫn, nhưng noindex, không vào sitemap và llms.txt
assert sum(len(trong(c)) for c in CO) == len(P)

vnd = lambda n: f"{n:,}".replace(",", ".") + "₫"
esc = html.escape
txt = lambda s: html.unescape(re.sub("<[^>]+>", "", s))
url = lambda p: f"/san-pham/{p['slug']}/"
buy = lambda p: f"https://shopee.vn/product/{SHOPID}/{p['id']}"
h1sp = lambda p: SP[p["id"]]["h1"]
webp = lambda p, co: "/" + p["img"].replace("images/", f"images/{co}/").replace(".jpg", ".webp")
nho = lambda p: webp(p, "nho")
def cat_url(c):
    ds = trong(c); return f"/danh-muc/{c['id']}/" if len(ds) > 1 else url(ds[0]) if ds else f"/danh-muc/{c['id']}/" if c["id"] in DS_SAP_CO else SPM + "#sap-co"
def dien(s):
    s = re.sub(r"\[\[gia:(\d+)\]\]", lambda m: vnd(BY[m[1]]["price"]), s)
    s = re.sub(r"\[\[sp:(\d+)\|([^\]]+)\]\]", lambda m: f'<a href="{url(BY[m[1]])}">{m[2]}</a>', s)
    return s.replace("[[so-mau]]", str(DS_MAU_SO)).replace("[[ngay]]", NGAY).replace("{ngay}", NGAY)
dienf = lambda f: [(q, dien(a)) for q, a in f]

DS_MAU_SO = len(re.findall(r"\bm\('([\w-]+)', '([^']+)', '(\w+)'", (R/"thiet-ke-thiep/js/du-lieu.js").read_text("utf-8")))
NHOM = [(c["ten"], cat_url(c), [(p["short"], url(p)) for p in trong(c)] if len(trong(c)) > 1 else []) for c in CO] + ([(b["nhan"], b["u"], []) for b in BO_DS]) + ([("DANH MỤC SẮP CÓ", SPM + "#sap-co", [(DS_SAP_CO[c["id"]]["ten"], cat_url(c)) for c in SAP_HIEN if c["id"] in DS_SAP_CO])] if SAP_HIEN else [])
LIEN_HE = [f"{t}: " + (f'<a href="tel:+84{re.sub(r"[^0-9]", "", g(k, js))[1:]}"><b>{esc(g(k, js))}</b></a>' if k == "phone" else esc(g(k, js))) for t, k in (("Địa chỉ", "address"), ("Điện thoại", "phone"), ("Zalo", "zalo"), ("Email", "email")) if g(k, js)]
BAI_VIET = [dict(slug=BAI["slug"], title=BAI["title"], desc=BAI["desc"], ngay="2026-12-25", nut="Viết gì trong thiệp", img=P[0]["id"])] + BAI_KHAC
MOI_NHAT = sorted(reversed(BAI_VIET), key=lambda k: k["ngay"], reverse=True)
DAU, CHAN = dau_trang(NHOM), chan_trang(NHOM, [(k["nut"], f"/bai-viet/{k['slug']}/") for k in MOI_NHAT[:3]], LIEN_HE, [(k["nut"] + " online", f"{TK}{k['slug']}/") for k in DIP_TRANG[:4]])

# ---------- Dữ liệu cho máy tìm kiếm ----------
SHOP_ID = {"@id": U + "/#shop"}
ORG = {"@type": "OnlineStore", **SHOP_ID, "name": "Buổi Trưa Hè", "alternateName": ["Buổi Trưa Hè shop", "buoitruahe", "buoitruahe.shop"], "url": U + "/", "logo": U + "/images/logo.webp", "image": U + "/images/logo.webp", "description": txt(GIOI_THIEU),
       "disambiguatingDescription": "Shop thiệp và văn phòng phẩm tại TP. Hồ Chí Minh, không phải bài thơ cùng tên.", "address": {"@type": "PostalAddress", "streetAddress": "Số 6 Bế Văn Đàn, phường Tân Bình", "addressLocality": "TP. Hồ Chí Minh", "addressCountry": "VN"}, "telephone": "+84867259148", "contactPoint": {"@type": "ContactPoint", "telephone": "+84867259148", "contactType": "customer service", "areaServed": "VN", "availableLanguage": "vi"}, "sameAs": [SHOPEE, FACEBOOK, YOUTUBE, TIKTOK]}
SITE = {"@type": "WebSite", "@id": U + "/#website", "name": "Buổi Trưa Hè", "alternateName": ["Buổi Trưa Hè shop", "buoitruahe", "buoitruahe.shop"], "url": U + "/", "inLanguage": "vi", "publisher": SHOP_ID}
ld = lambda *a: '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [ORG, SITE, *a]}, ensure_ascii=False).replace("</", "<\\/") + "</script>"
faqld = lambda f: {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in f]}
ds_ld = lambda ds: {"@type": "ItemList", "numberOfItems": len(ds), "itemListElement": [{"@type": "ListItem", "position": n + 1, "url": U + url(p), "name": h1sp(p)} for n, p in enumerate(ds)]}

# ---------- Khối giao diện ----------
faq = lambda f: '<h2>Câu hỏi thường gặp</h2>' + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in f)
def card(p, tag="h3"):
    c = next(c for c in CAT if c["id"] == p["cat"])
    return f'<article class="card" data-gia="{p["price"]}" data-tim="{esc(p["name"] + " " + h1sp(p) + " ")}{c["ten"]}"><a href="{url(p)}"><span class="pic"><img src="{nho(p)}" alt="{esc(h1sp(p))}" width="440" height="440" loading="lazy">{f"""<i class="tag">-{p["off"]}%</i>""" if p["off"] else ""}</span><strong>{vnd(p["price"])}</strong><{tag}>{h1sp(p)}</{tag}></a></article>'
luoi = lambda ds, lop="flat": f'<div class="grid {lop}">{"".join(map(card, ds))}</div>'
dau = lambda t, u="", chu="Xem thêm": f'<div class="sec-h"><h2>{t}</h2>{f"""<a href="{u}">{chu}</a>""" if u else ""}</div>'
def bang(ds):
    return '<div class="cuon"><table><thead><tr><th>Sản phẩm</th><th>Giá</th><th>Hợp dịp</th><th>Điểm đáng chú ý</th></tr></thead><tbody>' + "".join(f'<tr><td><a href="{url(p)}">{h1sp(p)}</a></td><td>{vnd(p["price"])}</td><td>{BANG[p["id"]][0]}</td><td>{BANG[p["id"]][1]}</td></tr>' for p in ds) + f"</tbody></table></div><p>Giá ghi nhận trên Shopee ngày {NGAY}, chưa gồm phí giao hàng. Giá mới nhất xem trên Shopee.</p>"
bai_lq = lambda ds: '<h2>Đọc thêm</h2><ul>' + "".join(f'<li><a href="/bai-viet/{k["slug"]}/">{k["title"]}</a></li>' for k in ds) + "</ul>" if ds else ""

# ---------- Mục lục: gắn id cho từng h2 và chèn danh sách bấm nhảy tới sau đoạn mở đầu ----------
def neo(t):
    t = unicodedata.normalize("NFD", txt(t).lower().replace("đ", "d")); t = "".join(c for c in t if not unicodedata.combining(c))
    return "-".join(re.sub(r"[^a-z0-9]+", " ", t).split()[:8])
def muc_luc(s):
    chinh, phu, con = s.partition("<!--phu-->"); ds = []
    def gan(m):
        a = re.search(r'id="([^"]+)"', m[1]); ma = a[1] if a else neo(m[2])
        assert ma not in [x for x, _ in ds], ma
        ds.append((ma, txt(m[2]))); return m[0] if a else f'<h2 id="{ma}"{m[1]}>{m[2]}</h2>'
    chinh = re.sub(r"<h2([^>]*)>(.*?)</h2>", gan, chinh)
    if len(ds) < 3: return s
    nav = '<nav class="muc-luc" aria-label="Mục lục"><b>Trong bài này</b><ol>' + "".join(f'<li><a href="#{a}">{esc(t)}</a></li>' for a, t in ds) + "</ol></nav>"
    return re.sub(r'(<p class="lead">.*?</p>)', lambda m: m[1] + nav, chinh, count=1, flags=re.S) + phu + con

def o_bo(b):
    w, h = b["kt"]
    return f'{dau(b["nhan"], b["u"], "Chọn mẫu")}<div class="bo-bm{" ngang" if b.get("ngang") else " bon" if len(b["mau"]) in (4, 8) else ""}{" sau" if b.get("ngang") and len(b["mau"]) == 6 else ""}">' + "".join(f'<a href="{b["u"]}#{m}"><img src="/{b["ab"]}{m}.jpg" alt="{b["loai"]} {esc(t)}" width="{w}" height="{h}" loading="lazy"><b>{t}</b></a>' for m, t, *_ in b["mau"]) + "</div>"

def tu_khoa(k): return f'<div class="tu-khoa"><b>Từ khóa:</b><ul>{"".join(f"<li>{x}</li>" for x in k["tk"])}</ul></div>' if k.get("tk") else ""

# ---------- Bảng tin, giống bài trên fanpage ----------
GIO = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime("%Y-%m-%dT%H:%M")
TIN = sorted((b for b in BANG_TIN if b["da_hen"]), key=lambda b: b["gio"], reverse=True)
THE6 = [(m, t) for b in BO_DS if b["u"].endswith("the-loi-chuc-trua-he/") for m, t, *_ in b["mau"]]
def tin_chu(s):
    s = re.sub(r"https://buoitruahe\.shop(/[^\s<]*)", r'<a href="\1">buoitruahe.shop\1</a>', esc(s, quote=False))
    return "".join(f"<p>{d.strip().replace(chr(10), '<br>')}</p>" for d in s.split("\n\n"))
def tin_anh(b):
    if b["so"] == 0: return '<div class="tin-6">' + "".join(f'<img src="/images/the-loi-chuc-moi/{m}.jpg" alt="Thẻ lời chúc {esc(t)}" loading="lazy">' for m, t in THE6) + "</div>"
    if b["so"] == 2:
        v = next(k for k in BAI_KHAC if k["slug"] == "loi-chuc-nam-moi-2027")["video"]
        return f'<a class="mo-video" href="https://www.youtube.com/shorts/{v["id"]}" {EXT} data-video="{v["id"]}" aria-label="Xem video: {esc(v["ten"])}"><img src="/images/video/nam-moi.webp" alt="" width="405" height="720" loading="lazy"><i aria-hidden="true">▶</i></a>'
    im = f'<img src="/images/bang-tin/{b["anh"]}.jpg" alt="{esc(b["ten"])}" width="1200" height="1200" loading="lazy">'
    return f'<a href="{b["link"]}" {EXT} aria-label="Xem video trên Facebook">{im}</a>' if b.get("link") else im
def tin(b):
    ng, gi = b["gio"].split("T")
    return f'<article class="tin" id="bai-{b["so"]}"><div class="tin-hinh">{tin_anh(b)}</div><div class="text"><h2>{b["ten"]}</h2><p class="ngay"><time datetime="{b["gio"]}+07:00">{"/".join(reversed(ng.split("-")))}</time></p>{tin_chu(b["chu"])}<a class="btn fb" href="{FACEBOOK}" {EXT}>Bình luận trên fanpage</a></div></article>'
def tin_nho(b):
    im = "/images/the-loi-chuc-moi/bia.jpg" if b["so"] == 0 else "/images/video/nam-moi.webp" if b["so"] == 2 else f'/images/bang-tin/nho/{b["anh"]}.jpg'
    return f'<a href="{BT_U}#bai-{b["so"]}"><img src="{im}" alt="" loading="lazy"><b>{b["ten"]}</b></a>'
TIN_RA, TIN_CHO = [b for b in TIN if b["gio"] <= GIO], [b for b in reversed(TIN) if b["gio"] > GIO]
JS_TIN = '<script defer src="/js/bang-tin.js"></script>'

# ---------- Ghi trang ----------
SO = R/"cong-cu/ngay-sua.json"; so = json.loads(SO.read_text("utf-8")) if SO.exists() else {}
urls = []  # (đường dẫn, ảnh, tiêu đề, mô tả)
vn = lambda d: "/".join(reversed(d.split("-")))
def page(path, title, desc, img, body, data=(), typ="website", them="", home=False, crumb=(), script="", dang="", tk=()):
    """Phần nội dung trước <!--phu--> quyết định ngày sửa. {{SUA}}, {{SUA_VN}} được thay bằng ngày đó."""
    chinh = re.sub(r"\s+", " ", title + desc + txt(body.split("<!--phu-->")[0])); ma = hashlib.sha1(chinh.encode()).hexdigest()[:12]
    if so.get(path, [""])[0] != ma: so[path] = [ma, HOM_NAY]
    sua = max(so[path][1], dang)
    vet = [("Trang chủ", "/"), *crumb]
    duong = "" if home or not crumb else '<nav class="crumb" aria-label="Đường dẫn">' + " › ".join(f'<a href="{u}">{t}</a>' for t, u in vet[:-1]) + f' › <span aria-current="page">{vet[-1][0]}</span></nav>'
    data = list(data) + ([{"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": txt(t), "item": U + u} for n, (t, u) in enumerate(vet)]}] if crumb else [])
    out = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{f'<meta name="keywords" content="{esc(", ".join(tk))}">' + chr(10) if tk else ""}<meta name="robots" content="{"noindex" if path == "/404.html" else "noindex, follow" if path in AN_GOOGLE else "index, follow, max-image-preview:large, max-snippet:-1"}">
{'<meta name="msvalidate.01" content="B9B020619F0AFE08196ACEF528B5D510">' + chr(10) if home else ""}{f'<link rel="canonical" href="{U}{path}">' + chr(10) if path != "/404.html" else ""}<meta property="og:type" content="{typ}">
<meta property="og:site_name" content="Buổi Trưa Hè">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{U}{path}">
<meta property="og:image" content="{U}/{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/css/style.css">
{them}{ld(*data)}
</head>
<body{' class="is-home"' if home else ""}>
{DAU}
<main id="main" tabindex="-1"{"" if home else ' class="wrap art"'}>
{duong}{body}
</main>
{CHAN}
{'<script defer src="/js/art.js"></script>' if "data-cut" in body or "data-art" in body else ""}<script defer src="/js/app.js"></script>{script}
</body>
</html>
'''.replace("{{SUA}}", sua).replace("{{SUA_VN}}", vn(sua))
    assert "[[" not in out and "{{" not in out, path
    f = R/path.strip("/"); f = f if path.endswith(".html") else f/"index.html"
    f.parent.mkdir(parents=True, exist_ok=True); ghi(f, out)
    if path != "/404.html" and path not in AN_GOOGLE: urls.append((path, img, txt(title).replace(" | Buổi Trưa Hè", ""), desc))
TEN = " | Buổi Trưa Hè"

# ---------- Trang chủ ----------
cut = lambda *a: f'<g data-cut="{",".join(map(str, a))}"></g>'
grad = lambda i, a, b: f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
u_thiep, u_bt, u_bm = "/danh-muc/thiep/", url(BY[BT]), url(BY[BM])
SLIDES = [
 (("TỰ THIẾT KẾ", "THIỆP CỦA BẠN"), f"{DS_MAU_SO} mẫu, gửi bằng link, miễn phí", TK, ("#dcecc6", "#a5cf86"), "LÀM THIỆP", '<svg x="372" y="56" width="330" height="301" viewBox="90 30 1020 600" preserveAspectRatio="xMidYMid slice"><image href="/thiet-ke-thiep/anh-bia.jpg" width="1200" height="630"/></svg>'),
 (("GỬI LỜI CHÚC", "BẰNG TẤM THIỆP XINH"), "Sinh nhật, Giáng sinh, tình yêu, bạn bè", u_thiep, ("#e9f4da", "#a5cf86"), "XEM NGAY", cut("card", 1, 440, 90, 1.2, -4) + cut("envelope", 3, 384, 226, .8) + cut("gift", 0, 576, 226, .66)),
 (("ĐỌC TỚI ĐÂU", "ĐÁNH DẤU TỚI ĐÓ"), "Bookmark nhựa cứng dễ thương", u_bm, ("#fff3cc", "#f7cb63"), "XEM NGAY", cut("bookmark", 0, 424, 74, 1.35) + cut("notebook", 1, 566, 226, .7, 8)),
 (("THƯ TAY", "VẪN LUÔN ĐẶC BIỆT"), "Bao thư trắng nắp xéo A6 dày dặn", u_bt, ("#fdf6e3", "#f5c9a0"), "XEM NGAY", cut("envelope", 4, 424, 74, 1.3) + cut("fountain", 0, 560, 210, .8))]
# Chúc mừng năm mới, tự ẩn từ 8/1/2027 (data-het trong app.js). Hình: ../thiet-ke-nam-moi-2027/ve_bia_trang_chu.py
SLIDE_NM = f'<a class="slide" data-het="2027-01-08" href="{TK}nam-moi/"><img src="/images/nam-moi-2027/bia-trang-chu.jpg" alt="Buổi Trưa Hè chúc mừng năm mới 2027, bấm để làm thiệp năm mới miễn phí" width="1404" height="826"></a>'
def slide(n, s):
    (a, b), c, u, bg, nut, hinh = s
    return f'''<a class="slide" href="{u}" aria-label="{a} {b}. {c}"><svg viewBox="0 0 702 413" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{grad(f"s{n}", *bg)}<rect width="702" height="413" fill="url(#s{n})"/><g fill="#fff" opacity=".3"><circle cx="560" cy="200" r="170"/><circle cx="40" cy="380" r="90"/><circle cx="330" cy="20" r="54"/></g>{hinh}<text x="34" y="150" class="hero-t">{a}</text><text x="34" y="198" class="hero-t two">{b}</text><text x="36" y="244" class="hero-s">{c}</text><rect x="34" y="276" width="150" height="44" rx="22" fill="#34743a"/><text x="109" y="304" class="hero-b">{nut}  ›</text></svg></a>'''
def ben(n, a, b, thuoc, hinh):
    return f'<a {thuoc} aria-label="{a} {b}"><svg viewBox="0 0 228 191" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{grad(f"sd{n}", "#4f9345", "#b5d89a")}<rect width="228" height="191" fill="url(#sd{n})"/><circle cx="190" cy="40" r="60" fill="#fff" opacity=".18"/>{hinh}<text x="16" y="50" class="side-t">{a}</text><text x="16" y="78" class="side-t">{b}</text></svg></a>'
MAU_O = [("#e6f2d6", "#a9d08a"), ("#fff3cc", "#f7cf70"), ("#fdf0e0", "#f3c193")]
def o_dm(n, c):
    return f'<a class="tile" href="{cat_url(c)}" aria-label="{c["ten"]}{"" if trong(c) else ", sắp có"}"><svg viewBox="0 0 380 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{grad(f"t{n}", *MAU_O[n % 3])}<rect width="380" height="190" fill="url(#t{n})"/><circle cx="300" cy="95" r="92" fill="#fff" opacity=".35"/>{cut(c["art"], [1, 4, 0][n % 3], 212, 12, .84)}<text x="24" y="88" class="tile-t">{c["banner"][0]}</text><text x="24" y="120" class="tile-t">{c["banner"][1]}</text></svg>{"" if trong(c) else "<small>Sắp có</small>"}</a>'
dv = lambda ic, t, d: f"<li>{i(ic)}<div><b>{t}</b><p>{d}</p></div></li>"
bia = f'<a class="cat-ban" href="{SPM}" aria-label="Tất cả sản phẩm"><svg viewBox="0 0 234 580" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{grad("sbn", "#fff3cc", "#f7cf70")}<rect width="234" height="580" fill="url(#sbn)"/><g fill="#fff" opacity=".35"><circle cx="30" cy="60" r="34"/><circle cx="190" cy="30" r="46"/><circle cx="205" cy="250" r="30"/><circle cx="22" cy="400" r="22"/></g><text x="117" y="104" class="ban-t">GỬI LỜI</text><text x="117" y="150" class="ban-t">THƯƠNG</text>{cut("envelope", 1, 17, 180, 1)}{cut("card", 3, 17, 360, 1)}</svg></a>'
the_bai = lambda k: f'<a class="bai" href="/bai-viet/{k["slug"]}/"><img src="{"/" + k["nho"] if "nho" in k else nho(BY[k["img"]])}" alt="" width="440" height="440" loading="lazy"><span><b>{k["title"]}</b><i>{k["desc"]}</i></span></a>'
from bo_bookmark import HOI_TET
hd = dienf([*HOI_DAP, HOI_TET])
def o_dip(tru=""):
    return '<div class="o-dip">' + "".join(f'<a href="{TK}{k["slug"]}/"><img src="/images/dip/{k["slug"]}.webp" alt="" width="600" height="315" loading="lazy"><b>{k["nut"]}</b></a>' for k in DIP_TRANG if k["slug"] != tru) + "</div>"
PHIM = [({**DIP_TRANG[[k["slug"] for k in DIP_TRANG].index("tet")], "u": f"{TK}tet/", "di": "Chọn mẫu làm thiệp"}, "thiep-tet"), (BAI_TET[0], "cung-giao-thua-ngang"), (BO_DS[0], "phieu-qua")] + [(next(k for k in BAI_KHAC if k["slug"] == s), a) for s, a in (("lam-thiep-online-gui-zalo", "tet"), ("loi-chuc-nam-moi-2027", "nam-moi"))]
def yt(v): return "https://www.youtube.com/" + ("watch?v=" if v.get("ngang") else "shorts/") + v["id"]
def o_video(x):
    v = x[0]["video"]
    ng = v.get("ngang"); return f'<div><a class="mo-video{" ngang" if ng else ""}" href="{yt(v)}" {EXT} data-video="{v["id"]}" aria-label="Xem video: {esc(v["ten"])}"><img src="/images/video/{x[1]}.webp" alt="" width="{720 if ng else 405}" height="{405 if ng else 720}" loading="lazy"><i aria-hidden="true">▶</i></a><p><b>{v["ten"]}</b><span>{v["mo"]}</span><a class="more" href="{x[0].get("u") or "/bai-viet/" + x[0]["slug"] + "/"}">{x[0].get("di") or ("Chọn mẫu và đặt trước" if "u" in x[0] else "Đọc bài hướng dẫn")}</a></p></div>'
page("/", "Buổi Trưa Hè (buoitruahe) – Shop thiệp, bao thư, bookmark", "Buổi Trưa Hè bán thiệp sinh nhật, Giáng sinh, tình yêu, thẻ lời chúc, bao thư A6 và bookmark hình hoạt hình, giá 6.000₫ đến 26.000₫, đặt qua Shopee.", P[0]["img"], f'''<div class="wrap"><div class="hero"><div class="slider" role="region" aria-label="Nổi bật"><div class="track">{SLIDE_NM}{"".join(slide(n, s) for n, s in enumerate(SLIDES))}</div>
<button class="arr prev" aria-label="Banner trước">‹</button><button class="arr next" aria-label="Banner sau">›</button><button class="pause" aria-label="Dừng băng chuyền">❚❚</button></div>
<div class="side">{ben(0, "GHÉ SHOP", "TRÊN SHOPEE", f'href="{SHOPEE}" {EXT}', cut("tote", 3, 104, 78, .6))}{ben(1, "BAO THƯ A6", "ĐANG GIẢM GIÁ", f'href="{u_bt}"', cut("envelope", 1, 104, 78, .6))}</div></div>
<div class="mo-dau"><h1>Buổi Trưa Hè – Thiệp và văn phòng phẩm</h1><p>{GIOI_THIEU}</p><p><b>Kênh chính thức:</b> <a href="{SHOPEE}" {EXT}>Shopee</a>, <a href="{FACEBOOK}" {EXT}>Facebook</a>, <a href="{TIKTOK}" {EXT}>TikTok</a>, <a href="{YOUTUBE}" {EXT}>YouTube</a>, điện thoại <a href="tel:+84867259148">0867 259 148</a>. <b>Địa chỉ:</b> Số 6 Bế Văn Đàn, phường Tân Bình, TP. Hồ Chí Minh.</p><p class="bao-tet" data-het="2027-02-15"><b>Shop phục vụ xuyên Tết Đinh Mùi 2027.</b> <a href="{HD}#tet">Mua hàng dịp Tết</a></p></div>
<ul class="services">{dv("badge", "4,9/5 trên Shopee", f"Từ 21 lượt đánh giá của khách mua, ghi nhận ngày {NGAY}")}{dv("chat", "Lời chúc cho mọi dịp", "Sinh nhật, Giáng sinh, tốt nghiệp, tình yêu và bạn bè")}{dv("box", "Đặt hàng qua Shopee", "Thanh toán và giao hàng ngay trong ứng dụng quen thuộc")}</ul></div>
<section class="wrap"><a class="tk-moi" href="{TK}"><span><b>Tự thiết kế thiệp online</b><i>Chọn một trong {DS_MAU_SO} mẫu, viết lời chúc rồi gửi bằng link hoặc ảnh. Miễn phí.</i><em class="btn">Làm thiệp ngay</em></span><img src="/thiet-ke-thiep/anh-bia.jpg" alt="" width="1200" height="630"></a></section>
<section class="wrap">{dau("THIỆP ONLINE THEO DỊP", TK, "Xem tất cả mẫu")}{o_dip()}</section>
<section class="wrap">{dau("SẢN PHẨM CỦA SHOP", SPM, "Xem bảng giá")}<div class="grid">{bia}{"".join(map(card, P))}</div></section>
{"".join(f'<section class="wrap">{o_bo(b)}</section>' for b in BO_DS)}
<section class="wrap">{dau("DANH MỤC")}<div class="tiles">{"".join(o_dm(n, c) for n, c in enumerate(CO))}</div>{f"""<div class="tiles more-cats">{"".join(o_dm(n + len(CO), c) for n, c in enumerate(SAP_HIEN))}</div>""" if SAP_HIEN else ""}</section>
<section class="wrap">{dau("VIDEO CỦA SHOP", YOUTUBE, "Kênh YouTube")}<div class="phim">{"".join(map(o_video, PHIM))}</div></section>
<section class="wrap">{dau("BẢNG TIN TỪ FANPAGE", BT_U, "Xem tất cả")}<div class="tin-ds" data-tin="nho">{"".join(map(tin_nho, TIN_RA[:4]))}</div><div class="dai-fb"><div><h2>Theo dõi Buổi Trưa Hè trên Facebook</h2><p>Xem mẫu mới và nhắn tin cho shop tại fanpage chính thức facebook.com/buoitruahe.shop.</p></div><a class="btn fb" href="{FACEBOOK}" {EXT}>Mở fanpage</a></div><div class="dai-fb dai-tt"><div><h2>Buổi Trưa Hè có trên TikTok</h2><p>Xem video ngắn của shop tại kênh TikTok chính thức @buoitruahe_.</p></div><a class="btn tt" href="{TIKTOK}" {EXT}>Mở TikTok</a></div></section>
<section class="wrap">{dau("BÀI VIẾT", BV)}<div class="ds-bai">{"".join(map(the_bai, MOI_NHAT[:4]))}</div></section>
<section class="wrap">{dau("HỎI ĐÁP VỀ SHOP", HD, "Cách mua hàng")}<div class="text hoi">{"".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in hd)}</div></section>''', [ds_ld(P), faqld(hd)], home=True, script=JS_TIN)

# ---------- Tất cả sản phẩm ----------
k = TAT_CA; f = dienf(k["faq"])
page(SPM, k["title"] + TEN, k["desc"], P[0]["img"], f'''<div class="text"><h1>{k["h1"]}</h1><p class="lead">{dien(k["lead"])}</p></div>
<div class="list-bar"><span><span id="dem">{len(P)} sản phẩm</span> <a class="more" id="xoa-tim" href="{SPM}" hidden>Xem tất cả</a></span><label hidden>Sắp xếp <select id="sort"><option value="">Mặc định</option><option value="up">Giá thấp đến cao</option><option value="down">Giá cao đến thấp</option></select></label></div>
<div class="grid flat" id="ds-sp">{"".join(card(p, "h2") for p in P)}</div><p class="empty" id="khong-co" hidden>Không tìm thấy sản phẩm phù hợp. Thử từ khóa ngắn hơn hoặc <a href="{SPM}">xem tất cả sản phẩm</a>.</p>
<div class="text rong"><h2>Bảng giá và công dụng</h2>{bang(P)}{faq(f)}
{f"""<h2 id="sap-co">Danh mục sắp có</h2><p>Các nhóm hàng dưới đây chưa có sản phẩm trên trang. Bạn ghé <a href="{SHOPEE}" {EXT}>gian hàng Shopee</a> để xem hàng mới nhất.</p><ul class="cot">{"".join(f"<li>" + (f"<a href='{cat_url(c)}'>{c['ten'].capitalize()}</a>" if c["id"] in DS_SAP_CO else c["ten"].capitalize().replace(" diy", " DIY")) + "</li>" for c in SAP_HIEN)}</ul>""" if SAP_HIEN else ""}</div>''',
  [{"@type": "CollectionPage", "name": k["h1"], "description": k["desc"], "url": U + SPM, "mainEntity": ds_ld(P)}, faqld(f)], crumb=[("Sản phẩm", SPM)])

# ---------- Danh mục có từ 2 sản phẩm ----------
for c in CO:
    ds = trong(c)
    if len(ds) < 2: continue
    k = DANH_MUC.get(c["id"]) or dict(ten=txt(c["ten"]).capitalize(), h1=txt(c["ten"]).capitalize(), desc=f"{txt(c['ten']).capitalize()} của Buổi Trưa Hè: {len(ds)} sản phẩm kèm giá, đặt qua Shopee.", lead=f"Buổi Trưa Hè có {len(ds)} sản phẩm trong nhóm này, đặt hàng qua Shopee.", than="", faq=[])
    f = dienf(k["faq"]); u = cat_url(c)
    page(u, k.get("title", k["h1"]) + TEN, k["desc"], ds[0]["img"], f'''<div class="text"><h1>{k["h1"]}</h1><p class="lead">{dien(k["lead"])}</p></div>
<div class="grid flat">{"".join(card(p, "h2") for p in ds)}</div>
<div class="text rong"><h2>So sánh giá và dịp phù hợp</h2>{bang(ds)}{dien(k["than"])}{faq(f) if f else ""}<!--phu-->{bai_lq(MOI_NHAT[:4])}</div>''',
      [{"@type": "CollectionPage", "name": k["h1"], "description": k["desc"], "url": U + u, "mainEntity": ds_ld(ds)}] + ([faqld(f)] if f else []), crumb=[("Sản phẩm", SPM), (esc(k["ten"]), u)])

# ---------- Danh mục sắp có, đã có danh sách tên hàng ----------
for c in SAP:
    if c["id"] not in DS_SAP_CO: continue
    k = DS_SAP_CO[c["id"]]; u = cat_url(c); mon = [m for _, _, ds in k["nhom"] for m in ds]
    assert len(mon) == len(set(mon)), "tên hàng bị trùng"
    d = lambda s: s.replace("{so}", str(len(mon))).replace("{nhom}", str(len(k["nhom"])))
    page(u, k["h1"] + TEN, d(k["desc"]), "images/bai/do-handmade-de-lam.jpg", muc_luc(f'''<div class="text"><h1>{k["h1"]}</h1><p class="lead">{d(k["lead"])}</p>
{"".join(f"<h2>{t}</h2><p>{mt}</p><ul class='cot'>{''.join(f'<li>{m}</li>' for m in ds)}</ul>" for t, mt, ds in k["nhom"])}
<h2>Muốn mua thì hỏi ở đâu?</h2><p>Các món này chưa đăng bán trên Shopee. Bạn cần món nào thì nhắn tên món cho fanpage, shop báo lại có hàng hay chưa và giá bao nhiêu.</p><p><a class="btn fb" href="{NHAN_TIN}" {EXT}>Nhắn fanpage hỏi hàng</a></p><p>Chưa biết bắt đầu từ đâu, bạn xem <a href="/bai-viet/do-handmade-de-lam/">8 món đồ handmade dễ làm cho người mới</a>. Món nào có hàng sẽ được đăng kèm giá và ảnh. Bạn xem hàng đang bán tại <a href="{SPM}">trang sản phẩm</a> hoặc <a href="{SHOPEE}" {EXT}>gian hàng Shopee của shop</a>.</p></div>
<!--phu-->{dau("SẢN PHẨM ĐANG BÁN", SPM)}{luoi(P[:5], "flat five")}'''), [{"@type": "WebPage", "name": k["h1"], "description": d(k["desc"]), "url": U + u, "about": SHOP_ID}], crumb=[("Sản phẩm", SPM), (k["ten"], u)])

# Bài có video: khoá video = dict(id, ten, mo, ngay, dai), chỗ đặt trong bài ghi [[video]]
def video(k):
    v = k.get("video")
    if v and "tep" in v:  # clip để thẳng trên web: video/<tep>.mp4 và .jpg
        return f'''<h2 id="video">{v["dau"]}</h2><video class="video-doc{" ngang" if v.get("ngang") else ""}" controls playsinline preload="none" poster="/video/{v["tep"]}.jpg" src="/video/{v["tep"]}.mp4" title="{esc(v["ten"])}"></video>
<p>{v["mo"]} Xem thêm clip Tết trên <a href="{YOUTUBE}" {EXT}>kênh YouTube của shop</a>.</p>'''
    return f'''<h2 id="video">{v.get("dau", "Xem video hướng dẫn")}</h2><iframe class="video-doc{" ngang" if v.get("ngang") else ""}" src="https://www.youtube-nocookie.com/embed/{v["id"]}" title="{esc(v["ten"])}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>
<p>{v["mo"]} <a href="{yt(v)}" {EXT}>Xem trên YouTube</a>.</p>''' if v else ""
def video_ld(k):
    v = k.get("video")
    if v and "tep" in v: return [{"@type": "VideoObject", "name": v["ten"], "description": v["mo"], "thumbnailUrl": f"{U}/video/{v['tep']}.jpg", "uploadDate": v["ngay"], "duration": v["dai"], "contentUrl": f"{U}/video/{v['tep']}.mp4", "inLanguage": "vi", "publisher": SHOP_ID}]
    return [{"@type": "VideoObject", "name": v["ten"], "description": v["mo"], "thumbnailUrl": f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg", "uploadDate": v["ngay"], "duration": v["dai"], "embedUrl": f"https://www.youtube.com/embed/{v['id']}", "inLanguage": "vi", "publisher": SHOP_ID}] if v else []

# ---------- Các bộ shop tự thiết kế, nhận đặt trước ----------
XEM = lambda k: k.get("xem", ("/bai-viet/the-loi-chuc-de-thuong/", "cách chọn câu chúc theo người nhận", "có lời nhắn viết kèm cho từng mẫu"))
def mat_sau(k, m, t): return f'<img class="mat-sau" src="/{k["ab"]}{m}-mat-sau.jpg" alt="Mặt sau {k["loai"].lower()} {esc(t)}: 8 dòng kẻ để viết tay" width="{k["kt"][0]}" height="{k["kt"][1]}" loading="lazy">' if m in k.get("sau", ()) else ""
def mat_lung(k):
    if "lung" not in k: return ""
    f, alt, t, mt = k["lung"]
    return f'<h2 id="mat-sau">{t}</h2><div class="mat-lung"><img src="/{k["ab"]}{f}" alt="{esc(alt)}" width="{k["kt"][0]}" height="{k["kt"][1]}" loading="lazy"><p>{mt}</p></div>'
def dau_bo(k):
    chu = f'<h1>{k["h1"]}</h1><p class="lead">{k["lead"]}</p>'
    if "bia2" not in k: return f'<div class="text">{chu}</div>'
    f, alt = k["bia2"]
    return f'<div class="dau-bo"><img src="/{k["ab"]}{f}" alt="{esc(alt)}" width="1000" height="1000" fetchpriority="high"><div>{chu}<p>{f'<a class="btn" href="https://shopee.vn/product/{SHOPID}/{k["shopee"][0]}" {EXT}>{k["shopee"][1]}</a> ' if "shopee" in k else ""}<a class="btn{" light" if "shopee" in k else ""}" href="#{k["mau"][0][0]}">Chọn mẫu</a> <a class="btn fb" href="{NHAN_TIN}" {EXT}>Nhắn shop</a></p><p class="nho">Shop in theo đơn và báo ngày gửi khi bạn chốt đơn. Hình là bản thiết kế, màu in thật có thể hơi khác.</p></div></div>'
def anh_mau(k, n, m, t, mt):
    lz = " loading=lazy" if n or "mo" in k else ""
    if "mo" in k: return f'<img src="/{k["ab"]}{m}-hai-mat.jpg" alt="{k["loai"]} {esc(t)}, mặt trước và mặt sau: {esc(mt)}" width="1000" height="1000"{lz}>'
    return f'<img src="/{k["ab"]}{m}.jpg" alt="{k["loai"]} {esc(t)}: {esc(mt)}" width="{k["kt"][0]}" height="{k["kt"][1]}"{lz}>{mat_sau(k, m, t)}'
def mo_ta(k):
    if "dung" not in k: return ""
    ul = lambda x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
    return f'<h2 id="dung-sao">Dùng sao cho vui?</h2>{ul(k["dung"])}<h2 id="tang-ai">Hợp tặng ai?</h2>{ul(k["tang"])}<h2 id="thong-tin">Thông tin sản phẩm</h2>{ul(k["tt"])}<p>{k["moi"]}</p>'
for k in BO_DS:
    bm = BY[k["sp"]]; GB = k.get("gia", bm["price"]); (w, h), dv, ab = k["kt"], k["dv"], k["ab"]; tg = lambda s: s.replace("{gia}", vnd(GB)).replace("{ngay}", NGAY)
    k = {**k, "desc": tg(k["desc"]), "lead": tg(k["lead"]), "faq": [(q, tg(a)) for q, a in k["faq"]]}
    if "tt" in k: k["tt"] = [tg(x) for x in k["tt"]]
    page(k["u"], k["title"] + TEN, k["desc"], ab + "bia.jpg", f'''{dau_bo(k)}
<div class="bo-bm to{" vuong" if "mo" in k else ""}{" ngang" if k.get("ngang") else " bon" if len(k["mau"]) in (4, 8) else ""}">{"".join(f'<section id="{m}">{anh_mau(k, n, m, t, mt)}<h2>{t}</h2>{f'<p>{k["mo"][m]}</p>' if "mo" in k else f"<p>{mt}</p><p>{hop}</p>"}<p class="pd-price">{vnd(GB)}</p><div class="so-luong" data-ten="{esc(t)}"><button type="button" data-buoc="-1" aria-label="Bớt một {dv} mẫu {esc(t)}">−</button><input type="number" min="0" max="99" value="0" inputmode="numeric" autocomplete="off" aria-label="Số lượng mẫu {esc(t)}"><button type="button" data-buoc="1" aria-label="Thêm một {dv} mẫu {esc(t)}">+</button></div></section>' for n, (m, t, mt, hop) in enumerate(k["mau"]))}</div>
<div class="dat-truoc" id="dat-truoc" data-gia="{GB}" data-bo="{",".join(f"{n}:{g}" for n, g in k.get("goi_gia", {}).items())}" data-dv="{dv}" data-goi="{k["goi"]}"><b aria-live="polite">Bạn chưa chọn mẫu nào</b><textarea rows="9" readonly hidden aria-label="Lời nhắn gửi shop"></textarea><a class="btn fb" href="{NHAN_TIN}" {EXT}>Nhắn fanpage để đặt mẫu</a><p role="status"></p></div>
<div class="text">{mo_ta(k)}{mat_lung(k)}{video(k)}<h2>Đặt trước như thế nào?</h2><ol>{"".join(f"<li>{x}</li>" for x in k["buoc"])}</ol>{faq(k["faq"])}<h2>Chưa biết chọn mẫu nào?</h2><p>Bạn xem bài <a href="{XEM(k)[0]}">{XEM(k)[1]}</a>, {XEM(k)[2]}.</p><h2>Cần {k["loai"].lower()} ngay?</h2><p>Bạn xem <a href="{url(bm)}">{h1sp(bm)[0].lower() + h1sp(bm)[1:]}</a> có sẵn, giá {vnd(bm["price"])}, ghi nhận trên Shopee ngày {NGAY}.</p>{tu_khoa(k)}</div>''',
  [{"@type": "CollectionPage", "name": k["h1"], "description": k["desc"], "url": U + k["u"], "publisher": SHOP_ID, "image": [f"{U}/{ab}{x}" for x in k.get("bia2", ())[:1]] + [f"{U}/{ab}{m}-hai-mat.jpg" for m in k.get("mo", ())] + [f"{U}/{ab}{m}.jpg" for m, *_ in k["mau"]] + [f"{U}/{ab}{m}-mat-sau.jpg" for m in k.get("sau", ())] + [f"{U}/{ab}{x}" for x in k.get("lung", ())[:1]]}, faqld(k["faq"])] + video_ld(k), crumb=[("Sản phẩm", SPM), (k["ten"], k["u"])], script='<script defer src="/js/dat-truoc.js"></script>', tk=k.get("tk", ()))

# ---------- Từng sản phẩm ----------
# Khối tạo tin cậy trên trang sản phẩm: chỉ ghi điều kiểm được
AN_TAM = f'''<section class="an-tam"><h2>An tâm khi mua</h2><ul>
<li><b>Shop được 4,9/5 trên Shopee</b>, từ 21 lượt đánh giá, ghi nhận ngày {NGAY}.</li>
<li><b>Thanh toán trên Shopee.</b> Trang web này không thu tiền.</li>
<li><b>Đổi trả theo Shopee.</b> Hàng chưa đúng thì gửi yêu cầu ngay trong đơn. <a href="{HD}#doi-tra">Xem cách đổi trả</a></li>
<li><b>Chưa chắc chọn mẫu nào?</b> Gọi <a href="tel:+84867259148">0867 259 148</a> hoặc <a href="https://m.me/buoitruahe.shop" {EXT}>nhắn shop gợi ý</a></li>
</ul></section>'''
for p in P:
    s, m, u = SP[p["id"]], THEM[p["id"]], url(p); ten = m.get("ten"); c = next(c for c in CAT if c["id"] == p["cat"])
    gia = f"{vnd(p['price'])}, ghi nhận ngày {NGAY}. Giá và khuyến mại mới nhất xem trên Shopee."
    f = [(q, a.replace("{gia}", gia)) for q, a in s["faq"] + m["faq"]] + [(f"Mua {p['short'][0].lower() + p['short'][1:]} ở đâu?", f'Bạn đặt tại gian hàng Buổi Trưa Hè trên Shopee. Chọn mẫu, số lượng rồi thanh toán trên Shopee. Xem <a href="{HD}">hướng dẫn mua hàng</a>.')]
    others = [o for o in P if o is not p and o["cat"] == p["cat"]] + [o for o in P if o["cat"] != p["cat"]]
    wish = "<h2>Gợi ý lời chúc để viết</h2><ul>" + "".join(f"<li>{w}</li>" for w in s["wish"]) + '</ul><p>Xem thêm <a href="/bai-viet/%s/">%s</a>.</p>' % s.get("bai_chuc", ("viet-gi-trong-thiep", "cách viết thiệp và lời chúc theo từng dịp")) if s["wish"] else ""
    nhanh = "<h2>Thông tin nhanh</h2><table><tbody>" + "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in [("Loại", m["loai"]), ("Giá", f"{vnd(p['price'])} (ngày {NGAY})"), ("Dịp phù hợp", m["dip"])] + ([("Tên in trên sản phẩm", "Meow trenmay")] if s["brand"] else []) + [("Nơi bán", f'<a href="{buy(p)}" {EXT}>Shopee Buổi Trưa Hè</a>')]) + "</tbody></table>"
    chon = f"<h2>{'Đựng được giấy gì?' if ten else 'Nên chọn mẫu nào?'}</h2><table><thead><tr><th>{ten or 'Bạn tặng cho'}</th><th>{m.get('goi', 'Mẫu gợi ý')}</th></tr></thead><tbody>" + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in m["chon"]) + "</tbody></table>" + ("" if ten else "<p>Mẫu còn hàng xem ở phần phân loại trên Shopee.</p>")
    lq = [k for k in BAI_KHAC if f"[[sp:{p['id']}|" in k["than"] + k["lead"]]
    body = f'''<div class="art-top"><img src="{webp(p, "lon")}" alt="{esc(s['h1'])}: {esc(txt(s['items'][0]).rstrip('.'))}" width="1024" height="1024" fetchpriority="high">
<div><h1>{s['h1']}</h1><p class="lead">{s['lead']}</p>
<p class="pd-price">{vnd(p['price'])}{f' <i class="off">-{p["off"]}%</i>' if p['off'] else ''}</p>
<a class="btn" href="{buy(p)}" {EXT}>Mua trên Shopee</a><p class="sub">Giá ghi nhận ngày {NGAY}. Mẫu, số lượng và khuyến mại mới nhất xem trên Shopee.</p>{AN_TAM}</div></div>
<div class="text">{nhanh}<h2>{s['h2']}</h2><ul>{"".join(f"<li>{x}</li>" for x in s['items'])}</ul>
{chon}<h2>Hợp với ai</h2><p>{s['who']}</p>
{wish}
{faq(f)}<!--phu-->{bai_lq(lq)}</div>
{"".join(o_bo(b) for b in BO_DS if b["sp"] == p["id"])}
{dau("SẢN PHẨM KHÁC", SPM)}{luoi(others[:5], "flat five")}'''
    prod = {"@type": "Product", "@id": U + u + "#san-pham", "name": s["h1"], "alternateName": p["name"], "description": s["desc"], "image": U + "/" + p["img"], "sku": p["id"], "category": txt(c["ten"]).capitalize(), "url": U + u, "offers": {"@type": "Offer", "price": p["price"], "priceCurrency": "VND", "itemCondition": "https://schema.org/NewCondition", "url": buy(p), "seller": SHOP_ID}}
    if s["brand"]: prod["brand"] = {"@type": "Brand", "name": "Meow trenmay"}
    giua = [(esc(DANH_MUC[c["id"]]["ten"]) if c["id"] in DANH_MUC else c["ten"].capitalize(), cat_url(c))] if len(trong(c)) > 1 else []
    page(u, s["h1"] + TEN, s["desc"], p["img"], body, [prod, faqld(f)], "product", crumb=[("Sản phẩm", SPM), *giua, (p["short"], u)])

# ---------- Bài viết ----------
def bai(k, than, f, ds):
    u = f"/bai-viet/{k['slug']}/"; im = k["anh"][0] if "anh" in k else BY[k["img"]]["img"]; tt = k.get("tt", k["title"])
    dong = f'<p class="ngay">Buổi Trưa Hè · Đăng <time datetime="{k["ngay"]}">{vn(k["ngay"])}</time> · Cập nhật <time datetime="{{{{SUA}}}}">{{{{SUA_VN}}}}</time></p>'
    khac = [o for o in MOI_NHAT if o["slug"] != k["slug"]][:4]
    if k.get("chum"):  # bài cùng chùm: lấy 5 bài kế tiếp, xoay vòng để bài nào cũng có đường vào
        c = [o for o in BAI_KHAC if o.get("chum") == k["chum"]]; n = [o["slug"] for o in c].index(k["slug"]); khac = c[n+1:] + c[:n]; khac = (khac + [o for o in MOI_NHAT if o not in c])[:5]
    page(u, tt + TEN, k["desc"], im, muc_luc(f'''<article class="text"><h1>{k["title"]}</h1><!--ngay--><p class="lead">{k["lead"]}</p>
{than}
{faq(f)}{tu_khoa(k)}<!--phu-->{bai_lq(khac)}</article>
{dau("SẢN PHẨM CỦA SHOP", SPM)}{luoi(ds, "flat five")}''').replace("<!--ngay-->", dong),
      [{"@type": "Article", "headline": k["title"], "description": k["desc"], "image": f"{U}/{im}", "datePublished": k["ngay"], "dateModified": "{{SUA}}", "inLanguage": "vi", "author": SHOP_ID, "publisher": SHOP_ID, "mainEntityOfPage": U + u, **({"keywords": k["tk"]} if k.get("tk") else {})}, faqld(f)] + video_ld(k), "article", crumb=[("Bài viết", BV), (k["nut"], u)], dang=k["ngay"], tk=k.get("tk", ()))
chuc_them = lambda n: ' Xem thêm <a href="/bai-viet/%s/">%s</a>.' % SP[n]["bai_chuc"] if "bai_chuc" in SP[n] else ""
dip = "".join(f'<h2>{t}</h2><ul>{"".join(f"<li>{w}</li>" for w in SP[n]["wish"])}</ul><p>Thiệp hợp dịp này: <a href="{url(BY[n])}">{SP[n]["h1"]}</a>.{chuc_them(n)}</p>' for t, n in BAI["dip"])
bai({**BAI_VIET[0], "lead": BAI["lead"]}, f'<h2>Cách viết thiệp trong bốn bước</h2><ol>{"".join(f"<li>{x}</li>" for x in BAI["steps"])}</ol>{dip}', BAI["faq"], P[:5])
for k in BAI_KHAC:
    a = k.get("anh")
    anh = f'<img class="anh-rong" src="/{a[0]}" alt="{esc(a[1])}" width="{a[2]}" height="{a[3]}">' if a else f'<img class="art-img" src="{webp(BY[k["img"]], "lon")}" alt="{esc(SP[k["img"]]["h1"])} của Buổi Trưa Hè" width="1024" height="1024" loading="lazy">'
    bai({**k, "lead": dien(k["lead"])}, anh + dien(k["than"].replace("[[video]]", video(k))), dienf(k["faq"]), P[:5] if a else P[-5:])
td, md = "Bài viết: lời chúc, quà tặng, thư tay", "Các bài hướng dẫn của Buổi Trưa Hè: mẫu lời chúc theo dịp, gợi ý quà tặng nhỏ, cách viết thiệp và chọn bao thư."
page(BV, td + TEN, md, P[0]["img"], f'<div class="text"><h1>{td}</h1><p class="lead">{md}</p></div>{dau("NGÀY TẾT VIỆT NAM 2027")}<div class="ds-bai">{"".join(map(the_bai, BAI_TET))}</div>{dau("BÀI VIẾT KHÁC")}<div class="ds-bai">{"".join(the_bai(k) for k in MOI_NHAT if k.get("chum") != "tet")}</div>',
  [{"@type": "CollectionPage", "name": td, "url": U + BV, "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "url": f"{U}/bai-viet/{k['slug']}/", "name": k["title"]} for n, k in enumerate(MOI_NHAT)]}}], crumb=[("Bài viết", BV)])

# ---------- Trang bảng tin ----------
td, md = "Bảng tin Buổi Trưa Hè", "Bài mới của Buổi Trưa Hè, đăng cùng lúc trên web và fanpage Facebook: mẫu thiệp, thẻ lời chúc, bookmark và gợi ý viết thư tay."
page(BT_U, td + TEN, md, "images/the-loi-chuc-moi/bia.jpg", f'<div class="text"><h1>{td}</h1><p class="lead">{md}</p></div><div data-tin="bai">{"".join(map(tin, TIN_RA))}</div>',
  [{"@type": "CollectionPage", "name": td, "description": md, "url": U + BT_U, "publisher": SHOP_ID, "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "url": f"{U}{BT_U}#bai-{b['so']}", "name": b["ten"]} for n, b in enumerate(TIN_RA)]}}], crumb=[("Bảng tin", BT_U)], script=JS_TIN)
ghi((R/"bang-tin/sap-dang.json"), json.dumps([dict(gio=b["gio"] + ":00+07:00", so=b["so"], bai=tin(b), nho=tin_nho(b)) for b in TIN_CHO], ensure_ascii=False, indent=0))

# ---------- Hướng dẫn mua hàng, giới thiệu ----------
k = MUA_HANG; f = dienf(k["faq"])
page(HD, k["title"] + TEN, k["desc"], P[0]["img"], f'<div class="text"><h1>{k["h1"]}</h1><p class="lead">{k["lead"]}</p><p><a class="btn" href="{SHOPEE}" {EXT}>Mở gian hàng Shopee</a></p>{dien(k["than"])}{faq(f)}</div>', [{"@type": "WebPage", "name": k["h1"], "url": U + HD, "about": SHOP_ID}, faqld(f)], crumb=[("Hướng dẫn mua hàng", HD)])
k = GIOI_THIEU_TRANG; f = dienf(k["faq"])
page(GT, k["title"] + TEN, k["desc"], P[0]["img"], f'<div class="text"><h1>{k["h1"]}</h1><p class="lead">{GIOI_THIEU}</p>{dien(k["than"])}<h2>Kênh chính thức của shop</h2><ul><li><a href="{SHOPEE}" {EXT}>Gian hàng Shopee buoitruahe</a>: đặt hàng và thanh toán.</li><li><a href="{FACEBOOK}" {EXT}>Fanpage Facebook Buổi Trưa Hè</a>: xem mẫu mới, nhắn tin.</li><li><a href="{YOUTUBE}" {EXT}>Kênh YouTube @buoitruahe</a>: video hướng dẫn làm thiệp.</li><li><a href="{TIKTOK}" {EXT}>TikTok @buoitruahe_</a>: video ngắn về thiệp và Tết.</li><li>Điện thoại <a href="tel:+84867259148">0867 259 148</a>: gọi hỏi mẫu, hỏi đơn.</li><li>Địa chỉ: Số 6 Bế Văn Đàn, phường Tân Bình, TP. Hồ Chí Minh.</li></ul>{faq(f)}</div>', [{"@type": "AboutPage", "name": k["h1"], "url": U + GT, "mainEntity": SHOP_ID}, faqld(f)], crumb=[("Giới thiệu", GT)])

# ---------- Tự thiết kế thiệp (mẫu lấy từ thiet-ke-thiep/js/du-lieu.js) ----------
dl = (R/"thiet-ke-thiep/js/du-lieu.js").read_text("utf-8")
DS_MAU = re.findall(r"\bm\('([\w-]+)', '([^']+)', '(\w+)'", dl); DS_DIP = dict(re.findall(r"^\s+(\w+): \{ ten: '([^']+)'", dl, re.M))
assert len(DS_MAU) == len(set(DS_MAU)) and all(d in DS_DIP for _, _, d in DS_MAU)
phong = "\n".join(re.findall(r'<link rel="(?:preconnect|stylesheet)" href="https://fonts[^>]*>', (R/"thiet-ke-thiep/xem.html").read_text("utf-8")))
t3 = "Tự thiết kế thiệp chúc mừng online miễn phí"
d3 = f"Tự làm thiệp online miễn phí với {len(DS_MAU)} mẫu Tết, sinh nhật, Valentine, 8/3. Thêm tên, lời chúc, nhạc rồi gửi link hoặc tải ảnh."
kich = "".join(f'<script defer src="/thiet-ke-thiep/js/{x}.js"></script>' for x in ("tranh", "tranh-them", "du-lieu", "ve", "chung", "lam-thiep", "trang"))
o_mau = lambda ma="": "".join(f'<button type="button" class="tk-mau" data-id="{a}" data-dip="{d}"><canvas width="360" height="640" data-mau="{a}" aria-hidden="true"></canvas><span class="an">Thiết kế thiệp {DS_DIP[d]}: </span>{n}</button>' for a, n, d in DS_MAU if ma in ("", d))
HOP_TK = '''<dialog class="hop" id="hop" aria-labelledby="hop-ten"><header><h2 id="hop-ten"></h2><button class="x" type="button" aria-label="Đóng">✕</button></header><div class="than" id="hop-than"></div></dialog>
<dialog class="lam" id="lam" aria-label="Thiết kế thiệp"></dialog><div id="bao" popover="manual" role="status"></div>'''
ten_dip = lambda d: next((f'<a href="{TK}{k["slug"]}/">{DS_DIP[d]}</a>' for k in DIP_TRANG if k["ma"] == d), DS_DIP[d])
theo_dip = "".join(f"<tr><td>{ten_dip(d)}</td><td>{', '.join(n for _, n, x in DS_MAU if x == d)}</td></tr>" for d in dict.fromkeys(d for _, _, d in DS_MAU))
page(TK, t3 + TEN, d3, "thiet-ke-thiep/anh-bia.jpg", f'''<section class="tk-dau"><div><h1>Tự thiết kế thiệp, gửi người thương</h1><p class="lead">Chọn một trong {len(DS_MAU)} mẫu, viết tên và lời chúc, thêm sticker, hiệu ứng, nhạc. Gửi bằng link, ảnh hoặc clip. Miễn phí, không cần đăng nhập.</p><button type="button" class="btn" id="bat-dau">Bắt đầu thiết kế</button></div><img src="anh-bia.jpg" alt="Ba mẫu thiệp Tết, sinh nhật và Valentine làm trên trang Buổi Trưa Hè" width="1200" height="630"></section>
<div class="sec-h"><h2>CHỌN MẪU THIỆP</h2></div><div id="loc" role="group" aria-label="Lọc mẫu theo dịp"></div>
<div class="tk-luoi">{o_mau()}</div>
{dau("THIỆP VÀ LỜI CHÚC THEO TỪNG DỊP")}{o_dip()}
<div class="text"><h2>Cách làm thiệp online trong 4 bước</h2><ol>{"".join(f"<li>{x}</li>" for x in BUOC_THIET_KE)}</ol>
<h2>Các mẫu thiệp theo dịp</h2><table><thead><tr><th>Dịp</th><th>Tên mẫu</th></tr></thead><tbody>{theo_dip}</tbody></table>{faq(HOI_THIET_KE)}<!--phu-->{bai_lq([k for k in MOI_NHAT if k["slug"] in ("lam-thiep-online-gui-zalo", "loi-chuc-nam-moi-2027", "viet-gi-trong-thiep")])}</div>
{dau("THIỆP GIẤY ĐỂ VIẾT TAY", u_thiep)}{luoi(P[:5], "flat five")}
{HOP_TK}''',
  [{"@type": "WebApplication", "name": t3, "url": U + TK, "applicationCategory": "DesignApplication", "operatingSystem": "Web", "inLanguage": "vi", "description": d3, "image": U + TK + "anh-bia.jpg", "offers": {"@type": "Offer", "price": 0, "priceCurrency": "VND"}, "publisher": SHOP_ID}, faqld(HOI_THIET_KE)],
  them=phong + '\n<link rel="stylesheet" href="/thiet-ke-thiep/tk.css">\n', crumb=[("Tự thiết kế thiệp", TK)], script=kich)

# ---------- Thiệp online theo từng dịp ----------
for k in DIP_TRANG:
    so_mau = sum(d == k["ma"] for *_, d in DS_MAU); so_hoa = lambda s: dien(s.replace("[[so]]", str(so_mau)))
    u = f"{TK}{k['slug']}/"; f = dienf(k["faq"]); tt, mt = so_hoa(k["title"]), so_hoa(k["desc"])
    loi = "".join(f'<h3>{t}</h3><ul class="loi-chuc" data-xung="{x}">{"".join(f"<li><span>{c}</span></li>" for c in cau)}</ul>' for t, x, cau in k["loi"])
    page(u, tt + TEN, mt, f"images/dip/{k['slug']}.jpg", f'''<section class="tk-dau"><div><h1>{k["h1"]}</h1><p class="lead">{so_hoa(k["lead"])}</p><button type="button" class="btn" id="bat-dau">Bắt đầu thiết kế</button></div><img src="/images/dip/{k["slug"]}.webp" alt="Ba mẫu {k["nut"][0].lower() + k["nut"][1:]} online của Buổi Trưa Hè" width="600" height="315" fetchpriority="high"></section>
<div class="sec-h"><h2>CHỌN MẪU {k["nut"].upper()}</h2><a href="{TK}">Mẫu dịp khác</a></div>
<div class="tk-luoi">{o_mau(k["ma"])}</div>
<div class="text">{video(k)}<h2>Nên chọn mẫu nào?</h2>{k["chon"]}
<h2>Lời chúc ngắn để ghi vào thiệp</h2><p>Bấm “Làm thiệp” cạnh câu bạn thích để đưa thẳng câu đó vào thiệp, rồi sửa lại theo ý mình.</p>{loi}
<h2>Cách làm và gửi thiệp</h2><ol>{"".join(f"<li>{x}</li>" for x in (["<b>Chọn mẫu:</b> bấm vào một mẫu ở trên."] + BUOC_THIET_KE[1:]))}</ol>
{faq(f)}<!--phu-->{bai_lq([b for b in MOI_NHAT if b["slug"] in k["bai"]] + (BAI_TET if k["slug"] == "tet" else []))}</div>
{dau("THIỆP CHO DỊP KHÁC", TK, "Tất cả mẫu")}{o_dip(k["slug"])}
{HOP_TK}''', [{"@type": "CollectionPage", "name": k["h1"], "description": mt, "url": U + u, "image": f"{U}/images/dip/{k['slug']}.jpg", "isPartOf": {"@id": U + "/#website"}, "publisher": SHOP_ID}, faqld(f)] + video_ld(k),
      them=phong + '\n<link rel="stylesheet" href="/thiet-ke-thiep/tk.css">\n', crumb=[("Tự thiết kế thiệp", TK), (k["nut"], u)], script=kich)

# ---------- Quyền riêng tư ----------
k = RIENG_TU
page(RT, k["title"], k["desc"], P[0]["img"], f'<div class="text"><h1>{k["h1"]}</h1><p class="lead">{k["lead"]}</p>{k["than"]}</div>', [{"@type": "WebPage", "name": k["h1"], "url": U + RT, "about": SHOP_ID}], crumb=[("Quyền riêng tư", RT)])

# ---------- Trang báo lỗi ----------
page("/404.html", "Không tìm thấy trang" + TEN, "Địa chỉ này không tồn tại trên buoitruahe.shop.", P[0]["img"], f'<div class="text"><h1>Không tìm thấy trang</h1><p class="lead">Địa chỉ này không tồn tại hoặc đã đổi. Bạn thử <a href="{SPM}">xem tất cả sản phẩm</a>, <a href="{TK}">tự thiết kế thiệp</a> hoặc <a href="/">về trang chủ</a>.</p></div>{dau("SẢN PHẨM CỦA SHOP", SPM)}{luoi(P[:5], "flat five")}')

# ---------- Số phiên bản cho css, js để trình duyệt không dùng bản cũ ----------
def pb(m, thu):
    tep = (R if m[2][0] == "/" else thu)/m[2].lstrip("/")
    return f'{m[1]}="{m[2]}?v={hashlib.sha1(tep.read_bytes().replace(bytes([13]), b"")).hexdigest()[:8]}"'
for h in R.rglob("*.html"):
    s = h.read_text("utf-8"); n = re.sub(r'(href|src)="((?!https?:|data:)[^"?#]+\.(?:css|js))(?:\?v=\w+)?"', lambda m: pb(m, h.parent), s)
    if n != s: ghi(h, n)

# ---------- sitemap.xml, robots.txt, llms.txt ----------
ghi(SO, json.dumps({u: so[u] for u in [*(u for u, *_ in urls), *sorted(AN_GOOGLE)] if u in so}, indent=0))
ngay = lambda u: max([so[u][1]] + [k["ngay"] for k in BAI_VIET if u == f"/bai-viet/{k['slug']}/"])
ghi((R/"sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "".join(f"<url><loc>{U}{u}</loc><lastmod>{ngay(u)}</lastmod><image:image><image:loc>{U}/{im}</image:loc></image:image></url>\n" for u, im, *_ in urls) + "</urlset>\n")
ghi((R/"robots.txt"), f"# Mọi máy tìm kiếm, kể cả máy tìm kiếm AI, đều được đọc trang này.\nUser-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n")
muc = lambda dk: "".join(f"- [{t}]({U}{u}): {d}\n" for u, _, t, d in urls if dk(u))
(R/"llms.txt").write_text(f"# Buổi Trưa Hè (buoitruahe)\n\n> {txt(GIOI_THIEU)}\n\nSản phẩm có sẵn: đặt hàng và thanh toán trên Shopee: {SHOPEE}. Bộ 8 phiếu quà tặng và 4 thiệp giấy tờ vui: mua trên Shopee hoặc nhắn fanpage. Mẫu shop tự thiết kế, chưa đăng bán trên Shopee (bookmark, thẻ lời chúc đặt trước): nhắn tin fanpage {NHAN_TIN}. Giá ghi nhận ngày {NGAY}, giá mới nhất xem trên Shopee.\n\nKênh YouTube chính thức: {YOUTUBE}\n\nTikTok chính thức: {TIKTOK}\n\nFanpage Facebook chính thức: {FACEBOOK}\n\nĐiện thoại liên hệ: 0867 259 148\n\nĐịa chỉ shop: Số 6 Bế Văn Đàn, phường Tân Bình, TP. Hồ Chí Minh\n\n## Sản phẩm\n\n"
  + "".join(f"- [{h1sp(p)}]({U}{url(p)}): {vnd(p['price'])}. {txt(BANG[p['id']][1])}. Hợp dịp: {BANG[p['id']][0]}.\n" for p in P) + "\n## Danh mục và công cụ\n\n" + muc(lambda u: u.startswith("/danh-muc/") or u == SPM or u.startswith(TK))
  + "\n## Bài hướng dẫn\n\n" + muc(lambda u: u.startswith(BV) and u != BV) + "\n## Về shop\n\n" + muc(lambda u: u in (GT, HD, BT_U, RT)), "utf-8", newline="\n")

for u, _, t, d in urls:
    if len(t) > 62 or len(d) > 158: print("dài:", len(t), len(d), u)
print(len(urls), "trang. Sau khi đẩy lên GitHub và trang đã cập nhật, chạy: python cong-cu/bao_bing.py")
