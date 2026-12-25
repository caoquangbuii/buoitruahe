const $ = (s, el = document) => el.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const money = n => n.toLocaleString("vi-VN") + "₫";
const fold = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
const main = $("#main");
let query = "";
const itemsOf = c => PRODUCTS.filter(p => p.cat === c.id);
const ready = CATEGORIES.filter(c => itemsOf(c).length), soon = CATEGORIES.filter(c => !itemsOf(c).length);
const catOf = p => CATEGORIES.find(c => c.id === p.cat);
const pageUrl = p => `/san-pham/${p.slug}/`;
const buyUrl = p => `https://shopee.vn/product/${SHOP.shopId}/${p.id}`;
const ext = 'target="_blank" rel="noopener"';
const photo = (p, alt = "") => `<img src="${p.img}" alt="${esc(alt)}" loading="lazy">`;

/* ---------- Khối giao diện ---------- */
const card = p => `<article class="card"><a href="${pageUrl(p)}" data-product="${p.id}"><span class="pic">${photo(p)}${p.off ? `<i class="tag">-${p.off}%</i>` : ""}</span>
  <strong>${money(p.price)}</strong><h3>${esc(p.name)}</h3></a></article>`;
const heading = (t, href, tag = "h2") => `<div class="sec-h"><${tag}>${esc(t)}</${tag}>${href ? `<a href="${href}" aria-label="Xem thêm ${esc(t)}">Xem thêm</a>` : ""}</div>`;
const grad = (id, a, b) => `<defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs>`;
const shopBanner = `<a class="cat-ban" href="#tat-ca" aria-label="Tất cả sản phẩm"><svg viewBox="0 0 234 580" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${grad("sbn", "#fff3cc", "#f7cf70")}<rect width="234" height="580" fill="url(#sbn)"/>
  <g fill="#fff" opacity=".35"><circle cx="30" cy="60" r="34"/><circle cx="190" cy="30" r="46"/><circle cx="205" cy="250" r="30"/><circle cx="22" cy="400" r="22"/></g>
  <text x="117" y="104" class="ban-t">GỬI LỜI</text><text x="117" y="150" class="ban-t">THƯƠNG</text>${cut("envelope", 1, 17, 180, 1)}${cut("card", 3, 17, 360, 1)}</svg></a>`;
const TILE = [["#e6f2d6", "#a9d08a"], ["#fff3cc", "#f7cf70"], ["#fdf0e0", "#f3c193"]];
const tile = (c, i) => `<a class="tile" href="#dm-${c.id}" aria-label="${esc(c.name)}"><svg viewBox="0 0 380 190" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${grad("t" + i, ...TILE[i % 3])}<rect width="380" height="190" fill="url(#t${i})"/><circle cx="300" cy="95" r="92" fill="#fff" opacity=".35"/>
  ${cut(c.art, [1, 4, 0][i % 3], 212, 12, .84)}<text x="24" y="88" class="tile-t">${esc(c.banner[0])}</text><text x="24" y="120" class="tile-t">${esc(c.banner[1])}</text></svg>${itemsOf(c).length ? "" : "<small>Đang cập nhật</small>"}</a>`;

const SLIDES = [
  { t: ["TỰ THIẾT KẾ", "THIỆP CỦA BẠN"], s: "49 mẫu, gửi bằng link, miễn phí", href: "/thiet-ke-thiep/", bg: ["#dcecc6", "#a5cf86"], cta: "LÀM THIỆP", art: () => `<svg x="372" y="56" width="330" height="301" viewBox="90 30 1020 600" preserveAspectRatio="xMidYMid slice"><image href="/thiet-ke-thiep/anh-bia.jpg" width="1200" height="630"/></svg>` },
  { t: ["GỬI LỜI CHÚC", "BẰNG TẤM THIỆP XINH"], s: "Sinh nhật, Giáng sinh, tình yêu, bạn bè", href: "#dm-thiep", bg: ["#e9f4da", "#a5cf86"], art: () => cut("card", 1, 440, 90, 1.2, -4) + cut("envelope", 3, 384, 226, .8) + cut("gift", 0, 576, 226, .66) },
  { t: ["ĐỌC TỚI ĐÂU", "ĐÁNH DẤU TỚI ĐÓ"], s: "Bookmark nhựa cứng dễ thương", href: "#dm-bookmark", bg: ["#fff3cc", "#f7cb63"], art: () => cut("bookmark", 0, 424, 74, 1.35) + cut("notebook", 1, 566, 226, .7, 8) },
  { t: ["THƯ TAY", "VẪN LUÔN ĐẶC BIỆT"], s: "Bao thư trắng nắp xéo A6 dày dặn", href: "#dm-phong-bi", bg: ["#fdf6e3", "#f5c9a0"], art: () => cut("envelope", 4, 424, 74, 1.3) + cut("fountain", 0, 560, 210, .8) },
];
const slide = (s, i) => `<a class="slide" href="${s.href}" aria-label="${s.t.join(" ")}. ${s.s}"><svg viewBox="0 0 702 413" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${grad("s" + i, ...s.bg)}<rect width="702" height="413" fill="url(#s${i})"/>
  <g fill="#fff" opacity=".3"><circle cx="560" cy="200" r="170"/><circle cx="40" cy="380" r="90"/><circle cx="330" cy="20" r="54"/></g>${s.art()}
  <text x="34" y="150" class="hero-t">${s.t[0]}</text><text x="34" y="198" class="hero-t two">${s.t[1]}</text><text x="36" y="244" class="hero-s">${s.s}</text>
  <rect x="34" y="276" width="150" height="44" rx="22" fill="#34743a"/><text x="109" y="304" class="hero-b">${s.cta || "XEM NGAY"}  ›</text></svg></a>`;
const sideBan = (t1, t2, attrs, pic, i) => `<a ${attrs} aria-label="${t1} ${t2}"><svg viewBox="0 0 228 191" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${grad("sd" + i, "#4f9345", "#b5d89a")}<rect width="228" height="191" fill="url(#sd${i})"/><circle cx="190" cy="40" r="60" fill="#fff" opacity=".18"/>${pic}<text x="16" y="50" class="side-t">${t1}</text><text x="16" y="78" class="side-t">${t2}</text></svg></a>`;
const service = (i, t, d) => `<li><svg class="i"><use href="#i-${i}"/></svg><div><h2>${t}</h2><p>${d}</p></div></li>`;

function home() {
  main.innerHTML = `<h1 class="sr">Buổi Trưa Hè – Thiệp và văn phòng phẩm</h1>
  <div class="wrap"><div class="hero"><div class="slider" role="region" aria-label="Sản phẩm nổi bật"><div class="track">${SLIDES.map(slide).join("")}</div>
    <button class="arr prev" aria-label="Banner trước">‹</button><button class="arr next" aria-label="Banner sau">›</button><button class="pause" aria-label="Dừng băng chuyền">❚❚</button></div>
    <div class="side">${sideBan("GHÉ SHOP", "TRÊN SHOPEE", `href="${SHOP.shopee}" ${ext}`, cut("tote", 3, 104, 78, .6), 0)}${sideBan("BAO THƯ A6", "ĐANG GIẢM GIÁ", 'href="#giam-gia"', cut("envelope", 1, 104, 78, .6), 1)}</div></div>
    <ul class="services">${service("badge", "4,9/5 trên Shopee", "Điểm trung bình từ 21 lượt đánh giá của khách mua")}${service("chat", "Lời chúc cho mọi dịp", "Sinh nhật, Giáng sinh, tốt nghiệp, tình yêu và bạn bè")}${service("box", "Đặt hàng qua Shopee", "Thanh toán và giao hàng ngay trong ứng dụng quen thuộc")}</ul></div>
  <section class="wrap"><a class="tk-moi" href="/thiet-ke-thiep/"><span><b>Tự thiết kế thiệp online</b><i>Chọn mẫu, viết lời chúc rồi gửi bằng link hoặc ảnh. Miễn phí.</i><em class="btn">Làm thiệp ngay</em></span><img src="/thiet-ke-thiep/anh-bia.jpg" alt="" width="1200" height="630"></a></section>
  <section class="wrap">${heading("SẢN PHẨM CỦA SHOP", "#tat-ca")}<div class="grid">${shopBanner}${PRODUCTS.map(card).join("")}</div></section>
  <section class="wrap">${heading("DANH MỤC")}<div class="tiles">${ready.map(tile).join("")}</div>${soon.length ? `<div class="tiles more-cats">${soon.map((c, i) => tile(c, i + ready.length)).join("")}</div>` : ""}</section>
  <section class="wrap">${heading("THÔNG TIN CẦN BIẾT")}<div class="info"><a class="info-big" href="#trang-mua-hang"><svg viewBox="0 0 560 230" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="560" height="230" fill="#eef6e2"/><circle cx="430" cy="115" r="130" fill="#fff" opacity=".5"/>${cut("clipboard", 0, 330, 10, 1)}<text x="34" y="106" class="info-t">Đặt hàng</text><text x="34" y="150" class="info-t">trong 3 bước</text></svg><b>Hướng dẫn mua hàng</b></a>
    <ul>${[["van-chuyen", "house", 4], ["doi-tra", "gift", 3]].map(([id, a, c]) => `<li><a href="#trang-${id}"><span>${art(a, c, "")}</span>${PAGES[id].title}</a></li>`).join("")}<li><a href="${SHOP.shopee}" ${ext}><span>${art("tote", 0, "")}</span>Gian hàng Buổi Trưa Hè trên Shopee</a></li></ul></div></section>`;
  startSlider();
}
function listing(title, list) {
  main.innerHTML = `<section class="wrap page">${heading(title, "", "h1")}<div class="list-bar"><span>${list.length} sản phẩm</span>
    <label>Sắp xếp <select id="sort"><option value="">Mặc định</option><option value="up">Giá thấp đến cao</option><option value="down">Giá cao đến thấp</option></select></label></div><div class="grid flat" id="list"></div></section>`;
  const draw = () => {
    const v = $("#sort").value, l = [...list];
    if (v) l.sort((a, b) => v === "up" ? a.price - b.price : b.price - a.price);
    $("#list").innerHTML = l.map(card).join("") || `<p class="empty">Không tìm thấy sản phẩm phù hợp. Thử từ khóa ngắn hơn hoặc <a href="#tat-ca">xem tất cả sản phẩm</a>.</p>`;
  };
  $("#sort").onchange = draw; draw();
}
function emptyCat(c) {
  main.innerHTML = `<section class="wrap page short">${heading(c.name, "", "h1")}<div class="soon"><span>${art(c.art, 0, "")}</span><div><h2>Đang cập nhật sản phẩm</h2><p>Danh mục này chưa có sản phẩm trên trang. Bạn ghé gian hàng Shopee để xem hàng mới nhất nhé.</p>
    <p><a class="btn" href="${SHOP.shopee}" ${ext}>Xem gian hàng Shopee</a></p></div></div></section><section class="wrap">${heading("ĐANG CÓ TẠI SHOP", "#tat-ca")}<div class="grid flat five">${PRODUCTS.slice(-5).map(card).join("")}</div></section>`;
}
function textPage({ title, steps, text, link }) {
  main.innerHTML = `<section class="wrap page">${heading(title, "", "h1")}<div class="text">${steps ? `<ol>${steps.map(l => `<li>${esc(l)}</li>`).join("")}</ol><p><a class="btn" href="${SHOP.shopee}" ${ext}>Mở gian hàng Shopee</a></p>` : `<p>${esc(text)}</p>`}${link ? `<p><a class="more" href="${link[1]}" ${ext}>${esc(link[0])}</a></p>` : ""}</div></section>`;
}

/* ---------- Băng chuyền ---------- */
let timer;
function startSlider() {
  const box = $(".slider"), track = $(".track"), pause = $(".pause");
  let at = 0, playing = !matchMedia("(prefers-reduced-motion: reduce)").matches;
  const go = n => { at = (n + SLIDES.length) % SLIDES.length; track.style.transform = `translateX(-${at * 100}%)`; [...track.children].forEach((s, i) => s.tabIndex = i === at ? 0 : -1); };
  const run = () => { clearInterval(timer); if (playing) timer = setInterval(() => go(at + 1), 5000); pause.textContent = playing ? "❚❚" : "▶"; pause.setAttribute("aria-label", playing ? "Dừng băng chuyền" : "Chạy băng chuyền"); };
  $(".prev").onclick = () => { go(at - 1); run(); };
  $(".next").onclick = () => { go(at + 1); run(); };
  pause.onclick = () => { playing = !playing; run(); };
  box.onmouseenter = () => clearInterval(timer); box.onmouseleave = run;
  let x0 = null;
  box.ontouchstart = e => x0 = e.touches[0].clientX;
  box.ontouchend = e => { const d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 40) { go(at + (d < 0 ? 1 : -1)); run(); } };
  go(0); run();
}

/* ---------- Chi tiết sản phẩm ---------- */
const dlg = $("#product");
function openProduct(id) {
  const p = PRODUCTS.find(p => p.id === id); if (!p) return;
  const c = catOf(p);
  dlg.innerHTML = `<button class="x" data-close aria-label="Đóng">×</button><div class="pd"><div class="pd-pic">${photo(p, p.name)}</div><div>
    <a class="pd-cat" href="#dm-${c.id}">${esc(c.name)}</a><h2>${esc(p.name)}</h2><p class="pd-price">${money(p.price)}${p.off ? ` <i class="off">-${p.off}%</i>` : ""}</p>
    <a class="btn" href="${buyUrl(p)}" ${ext}>Mua trên Shopee</a> <a class="more" href="${pageUrl(p)}">Xem chi tiết</a><p class="sub">Giá ghi nhận ngày ${SHOP.priceDate}. Mẫu, giá và khuyến mại mới nhất xem trên Shopee.</p></div></div>`;
  if (!dlg.open) dlg.showModal();
}

/* ---------- Sự kiện ---------- */
const menu = open => { document.body.classList.toggle("menu", open); $("#burger").setAttribute("aria-expanded", open); $("#catToggle").setAttribute("aria-expanded", open || document.body.classList.contains("is-home")); };
document.addEventListener("click", e => {
  const t = s => e.target.closest(s), el = t("[data-product]");
  if (el && !(e.ctrlKey || e.metaKey || e.shiftKey)) { e.preventDefault(); menu(false); return openProduct(el.dataset.product); }
  if (e.target === dlg || t("[data-close]")) dlg.close();
  if (document.body.classList.contains("menu") && !t("#cats") && !t("#burger") && !t("#catToggle")) menu(false);
});
document.addEventListener("keydown", e => { if (e.key === "Escape") menu(false); });
$("#burger").onclick = $("#catToggle").onclick = () => menu(!document.body.classList.contains("menu"));
$("#search").onsubmit = e => { e.preventDefault(); const q = e.target.q.value.trim(); if (!q) return; query = q; if (location.hash === "#tim-kiem") route(); else location.hash = "#tim-kiem"; };

function route() {
  if (location.hash === "#main") return;
  clearInterval(timer); menu(false); if (dlg.open) dlg.close();
  const h = location.hash.slice(1);
  const [, a, arg] = h === "tim-kiem" ? [0, "tim", query] : h.startsWith("dm-") ? [0, "danh-muc", h.slice(3)] : h.startsWith("trang-") && h !== "trang-chu" ? [0, "trang", h.slice(6)] : [0, h === "trang-chu" ? "" : h, ""];
  const isHome = !a; document.body.classList.toggle("is-home", isHome);
  $("#catToggle").setAttribute("aria-expanded", isHome);
  const c = CATEGORIES.find(c => c.id === arg);
  if (isHome) home();
  else if (a === "danh-muc" && c) itemsOf(c).length ? listing(c.name, itemsOf(c)) : emptyCat(c);
  else if (a === "tat-ca") listing("TẤT CẢ SẢN PHẨM", PRODUCTS);
  else if (a === "giam-gia") listing("ĐANG GIẢM GIÁ", PRODUCTS.filter(p => p.off));
  else if (a === "tim") { const words = fold(arg).split(/\s+/).filter(Boolean); $("#search").q.value = arg; listing(`KẾT QUẢ CHO “${arg}”`, PRODUCTS.filter(p => { const s = fold(`${p.name} ${p.short} ${catOf(p).name}`); return words.every(w => s.includes(w)); })); }
  else if (a === "trang" && Object.hasOwn(PAGES, arg)) textPage(PAGES[arg]);
  else textPage({ title: "Không tìm thấy trang", text: "Địa chỉ này không tồn tại. Chọn một danh mục hoặc quay về trang chủ." });
  document.title = isHome ? "Buổi Trưa Hè (buoitruahe) – Shop thiệp, bao thư, bookmark" : $("h1", main).textContent + " – Buổi Trưa Hè";
  scrollTo(0, 0);
}
$("#cats").innerHTML = CATEGORIES.map(c => `<a href="#dm-${c.id}"><b>${esc(c.name)}</b></a>${itemsOf(c).map(p => `<a class="subcat" href="${pageUrl(p)}" data-product="${p.id}">${esc(p.short)}</a>`).join("")}`).join("");
const info = [["Địa chỉ: ", SHOP.address], ["Điện thoại: ", SHOP.phone], ["Zalo: ", SHOP.zalo], ["Email: ", SHOP.email]].filter(x => x[1]);
$("#contact").innerHTML = info.map(([k, v]) => `<p>${k}${esc(v)}</p>`).join("");
addEventListener("hashchange", route);
route();
