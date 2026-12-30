/* Mọi nội dung đã có sẵn trong HTML. Tệp này chỉ thêm hình trang trí, băng chuyền, menu và bộ lọc. */
(() => {
  const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];

  /* Đường dẫn kiểu cũ (#...) chuyển sang trang thật */
  const doiDuongCu = () => {
    if (location.pathname !== "/" || location.hash.length < 2) return;
    const h = location.hash.slice(1), hd = "/huong-dan-mua-hang/", cu = {
      "tat-ca": "/san-pham/", "tim-kiem": "/san-pham/", "giam-gia": "/san-pham/bao-thu-trang-a6/", "dm-thiep": "/danh-muc/thiep/", "dm-phong-bi": "/san-pham/bao-thu-trang-a6/",
      "dm-bookmark": "/san-pham/bookmark-nhua/", "trang-mua-hang": hd, "trang-van-chuyen": hd + "#van-chuyen", "trang-doi-tra": hd + "#doi-tra" };
    const toi = cu[h] || (h.startsWith("dm-") ? "/san-pham/#sap-co" : "");
    if (toi) location.replace(toi);
  };
  doiDuongCu(); addEventListener("hashchange", doiDuongCu);

  /* Ảnh tải hụt vì mạng yếu: tự tải lại 3 lần, và tải lại khi có mạng trở lại hoặc khách quay lại trang */
  const hut = new Set(), taiLai = a => {
    if (!hut.has(a) || !a.isConnected) return;
    const u = new URL(a.src); u.searchParams.set("lai", Date.now()); a.removeAttribute("srcset"); a.src = u.href;
  };
  const anhHut = a => {
    if (!a.src || new URL(a.src).origin !== location.origin) return;
    hut.add(a); const n = a.dataset.lan = +(a.dataset.lan || 0) + 1;
    if (n <= 3) setTimeout(taiLai, [1000, 3000, 8000][n - 1], a);
  };
  document.addEventListener("error", e => { if (e.target instanceof HTMLImageElement) anhHut(e.target); }, true);
  document.addEventListener("load", e => hut.delete(e.target), true);
  $$("img").forEach(a => { if (a.complete && !a.naturalWidth) anhHut(a); });
  const thuHet = () => hut.forEach(a => { if (a.dataset.lan > 3) { a.dataset.lan = 0; taiLai(a); } });
  addEventListener("online", thuHet); addEventListener("pageshow", thuHet);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) thuHet(); });

  /* Đếm lượt xem bằng Cloudflare Web Analytics, không cookie. Không chạy khi đường dẫn có nội dung thiệp; trang xem.html không dùng tệp này. */
  if (location.hostname === "buoitruahe.shop" && !location.hash.includes("thiep")) {
    const d = document.createElement("script"); d.type = "module"; d.src = "https://static.cloudflareinsights.com/beacon.min.js";
    d.dataset.cfBeacon = '{"token": "632bf2f7284e44cda29dbab94ef4dbf5", "spa": false}'; document.body.append(d);
  }

  /* Hình trang trí vẽ bằng js/art.js */
  if (typeof cut === "function") {
    $$("[data-cut]").forEach(g => { const [ten, ...so] = g.dataset.cut.split(","); g.innerHTML = cut(ten, ...so.map(Number)); });
    $$("[data-art]").forEach(e => { const [ten, mau] = e.dataset.art.split(","); e.innerHTML = art(ten, +mau, ""); });
  }

  /* Menu danh mục */
  const nut = [$("#burger"), $("#catToggle")];
  const menu = mo => { document.body.classList.toggle("menu", mo); nut.forEach(b => b.setAttribute("aria-expanded", mo)); };
  nut.forEach(b => b.onclick = () => menu(!document.body.classList.contains("menu")));
  document.addEventListener("click", e => { if (!e.target.closest("#cats, #burger, #catToggle")) menu(false); });
  document.addEventListener("keydown", e => { if (e.key === "Escape") menu(false); });

  document.querySelectorAll("[data-het]").forEach((x) => { if (Date.now() >= Date.parse(x.dataset.het + "T00:00+07:00")) x.remove(); }); // thông báo theo dịp, tự ẩn khi hết hạn

  /* Băng chuyền trang chủ */
  const box = $(".slider");
  if (box) {
    const track = $(".track", box), pause = $(".pause", box), n = track.children.length;
    let at = 0, chay = !matchMedia("(prefers-reduced-motion: reduce)").matches, timer, x0;
    const go = k => { at = (k + n) % n; track.style.transform = `translateX(-${at * 100}%)`; [...track.children].forEach((s, j) => s.tabIndex = j === at ? 0 : -1); };
    const run = () => { clearInterval(timer); if (chay) timer = setInterval(() => go(at + 1), 5000); pause.textContent = chay ? "❚❚" : "▶"; pause.setAttribute("aria-label", chay ? "Dừng băng chuyền" : "Chạy băng chuyền"); };
    $(".prev", box).onclick = () => { go(at - 1); run(); };
    $(".next", box).onclick = () => { go(at + 1); run(); };
    pause.onclick = () => { chay = !chay; run(); };
    box.onmouseenter = () => clearInterval(timer); box.onmouseleave = run;
    box.addEventListener("touchstart", e => x0 = e.touches[0].clientX, { passive: true });
    box.addEventListener("touchend", e => { const d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 40) { go(at + (d < 0 ? 1 : -1)); run(); } });
    go(0); run();
  }

  /* Video chỉ tải khi bấm xem */
  $$(".mo-video").forEach(a => a.onclick = e => {
    if (e.ctrlKey || e.metaKey) return;
    e.preventDefault();
    const f = document.createElement("iframe");
    f.className = "video-doc" + (a.classList.contains("ngang") ? " ngang" : ""); f.title = a.getAttribute("aria-label"); f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen"; f.allowFullscreen = true;
    f.src = `https://www.youtube-nocookie.com/embed/${a.dataset.video}?autoplay=1&playsinline=1`;
    a.replaceWith(f); f.focus();
  });

  /* Tìm và sắp xếp ở trang Tất cả sản phẩm */
  const ds = $("#ds-sp");
  if (ds) {
    const fold = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/g, "d");
    const the = $$(".card", ds), q = (new URLSearchParams(location.search).get("q") || "").trim(), tu = fold(q).split(/\s+/).filter(Boolean);
    const hien = the.filter(c => { const s = fold(c.dataset.tim); c.hidden = !tu.every(w => s.includes(w)); return !c.hidden; });
    $("#dem").textContent = q ? `${hien.length} kết quả cho “${q}”` : `${the.length} sản phẩm`;
    if (q) { $(".search").q.value = q; $("#xoa-tim").hidden = false; }
    $("#khong-co").hidden = hien.length > 0; ds.hidden = !hien.length;
    const sx = $("#sort"), goc = [...the]; sx.closest("label").hidden = false;
    sx.onchange = () => ds.append(...(sx.value ? [...goc].sort((a, b) => (sx.value === "up" ? 1 : -1) * (a.dataset.gia - b.dataset.gia)) : goc));
  }
})();
