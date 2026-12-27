# Khung chung của mọi trang: đầu trang, menu, chân trang, biểu tượng.
import pathlib
GOC = pathlib.Path(__file__).resolve().parent.parent
EXT = 'target="_blank" rel="noopener"'
SHOPEE = "https://shopee.vn/buoitruahe"
YOUTUBE = "https://www.youtube.com/@buoitruahe"
TIKTOK = "https://www.tiktok.com/@buoitruahe_"
FACEBOOK = "https://www.facebook.com/buoitruahe.shop"
NHAN_TIN = "https://m.me/buoitruahe.shop"
LOGO = '<svg viewBox="355 375 1590 1255" aria-hidden="true"><image href="/images/logo-nho.webp" width="2000" height="2000"/></svg><small>Thiệp &amp; văn phòng phẩm</small>'
i = lambda ten: f'<svg class="i" aria-hidden="true"><use href="#i-{ten}"/></svg>'
HD, SPM, TK, BV, GT, RT = "/huong-dan-mua-hang/", "/san-pham/", "/thiet-ke-thiep/", "/bai-viet/", "/gioi-thieu/", "/quyen-rieng-tu/"
BT_U = "/bang-tin/"
BIEU_TUONG = (GOC/"cong-cu/bieu-tuong.svg").read_text("utf-8")

def dau_trang(nhom):
    """nhom: [(tên, đường dẫn, [(tên, đường dẫn), ...]), ...]"""
    muc = "".join(f'<a href="{u}"><b>{t}</b></a>' + "".join(f'<a class="subcat" href="{v}">{s}</a>' for s, v in con) for t, u, con in nhom)
    return f'''<a class="skip" href="#main">Đến nội dung chính</a>
<header class="wrap head">
  <a class="logo" href="/" aria-label="Buổi Trưa Hè, về trang chủ">{LOGO}</a>
  <form class="search" action="{SPM}" role="search"><input name="q" type="search" placeholder="Bạn tìm gì..." aria-label="Tìm sản phẩm" autocomplete="off"><button aria-label="Tìm kiếm">{i("search")}</button></form>
  <a class="head-link help" href="{HD}"><b>Hỗ trợ</b><span>Cách đặt hàng</span></a>
  <a class="head-link help fb" href="{FACEBOOK}" {EXT}><b>Facebook</b><span>Fanpage của shop</span></a>
  <a class="head-link cart" href="{SHOPEE}" {EXT}><span class="cart-i">{i("cart")}</span><span class="cart-t"><b>Mua trên Shopee</b><span>shopee.vn/buoitruahe</span></span></a>
  <button class="burger" id="burger" aria-label="Mở danh mục" aria-expanded="false" aria-controls="cats">{i("menu")}</button>
</header>
<div class="wrap"><div class="bar">
  <button class="bar-cat" id="catToggle" aria-expanded="false" aria-controls="cats">{i("menu")}DANH MỤC SẢN PHẨM</button>
  <nav class="bar-nav" aria-label="Menu chính"><a href="{SPM}">SẢN PHẨM</a><a href="{TK}">TỰ THIẾT KẾ THIỆP</a><a href="{BV}">BÀI VIẾT</a><a href="{BT_U}">BẢNG TIN</a><a href="{HD}">CÁCH MUA HÀNG</a><a href="{GT}">GIỚI THIỆU</a></nav>
  <nav class="cats" id="cats" aria-label="Danh mục sản phẩm">{muc}<div class="chi-dt"><a href="{TK}"><b>TỰ THIẾT KẾ THIỆP</b></a><a href="{BV}"><b>BÀI VIẾT</b></a><a href="{BT_U}"><b>BẢNG TIN</b></a><a href="{GT}"><b>GIỚI THIỆU SHOP</b></a><a href="{FACEBOOK}" {EXT}><b>FANPAGE FACEBOOK</b></a><a href="{TIKTOK}" {EXT}><b>KÊNH TIKTOK</b></a></div></nav>
</div></div>'''

def chan_trang(nhom, bai, lien_he, dip):
    li = lambda ds: "<ul>" + "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in ds) + "</ul>"
    sp = [("Tất cả sản phẩm, bảng giá", SPM)] + [(t.capitalize(), u) for t, u, _ in nhom if "#" not in u] + [("Tự thiết kế thiệp online", TK)] + dip
    tt = [("Giới thiệu shop", GT), ("Hướng dẫn mua hàng", HD), ("Vận chuyển", HD + "#van-chuyen"), ("Đổi trả và hoàn tiền", HD + "#doi-tra"), ("Quyền riêng tư", RT), ("Bảng tin", BT_U), ("Tất cả bài viết", BV)] + bai
    return f'''<footer class="foot"><div class="wrap foot-in">
  <section><h2>BUỔI TRƯA HÈ</h2><a class="logo big" href="/" aria-label="Về trang chủ">{LOGO}</a>{"".join(f"<p>{x}</p>" for x in lien_he)}</section>
  <section><h2>SẢN PHẨM</h2>{li(sp)}</section>
  <section><h2>THÔNG TIN</h2>{li(tt)}</section>
  <section><h2>GHÉ SHOP TRÊN SHOPEE</h2><p>Xem mẫu mới, nhắn tin và đặt hàng tại gian hàng Buổi Trưa Hè.</p><a class="btn light" href="{SHOPEE}" {EXT}>Mở Shopee</a><h2 class="theo-doi">THEO DÕI SHOP</h2><a class="btn fb" href="{FACEBOOK}" {EXT}>Fanpage Facebook</a> <a class="btn tt" href="{TIKTOK}" {EXT}>TikTok @buoitruahe_</a><p style="margin-top:14px"><a href="{YOUTUBE}" {EXT}>Kênh YouTube @buoitruahe</a></p></section>
</div></footer>
<nav class="tabs" aria-label="Điều hướng nhanh"><a href="/">{i("home")}Trang chủ</a><a href="{TK}">{i("pen")}Làm thiệp</a><a href="{SPM}">{i("grid")}Sản phẩm</a><a href="{SHOPEE}" {EXT}>{i("cart")}Shopee</a><a href="{HD}">{i("help")}Hỗ trợ</a></nav>
{BIEU_TUONG}'''
