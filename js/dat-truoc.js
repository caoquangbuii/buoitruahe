/* Đặt trước bookmark, thẻ lời chúc: khách chọn số lượng, trang soạn sẵn lời nhắn rồi mở Messenger của fanpage. Không gửi hay lưu dữ liệu. */
(() => {
  const khung = document.getElementById("dat-truoc"); if (!khung) return;
  const o = [...document.querySelectorAll(".so-luong")], tin = khung.querySelector("textarea"), nut = khung.querySelector(".btn"), bao = khung.querySelector("[role=status]"), tong = khung.querySelector("b"), { dv, goi } = khung.dataset, gia = +khung.dataset.gia, bo = (khung.dataset.bo || "").split(",").filter(Boolean).map((x) => x.split(":").map(Number)), goc = nut.href;
  const tien = (n) => n.toString().replace(/\B(?=(\d{3})+$)/g, ".") + "₫";
  const tinh = (n) => { let t = 0; for (const [c, g] of bo) { t += Math.floor(n / c) * g; n %= c; } return t + n * gia; }; // giá theo bộ, bộ lớn trước
  const so = (x) => Math.min(99, Math.max(0, parseInt(x.querySelector("input").value, 10) || 0));
  const ve = () => {
    const chon = o.map((x) => [x.dataset.ten, so(x)]).filter(([, n]) => n), t = chon.reduce((a, [, n]) => a + n, 0);
    o.forEach((x) => { x.querySelector("[data-buoc='-1']").disabled = !so(x); });
    tong.textContent = t ? `Bạn đang chọn ${t} ${dv}, tạm tính ${tien(tinh(t))}` : "Bạn chưa chọn mẫu nào";
    tin.value = t ? `Chào shop, mình muốn đặt trước ${goi}:\n${chon.map(([a, n]) => `- ${a}: ${n} ${dv}`).join("\n")}\nTổng: ${t} ${dv}${tinh(t) < t * gia ? " (giá theo bộ)" : " x " + tien(gia)} = ${tien(tinh(t))}, chưa gồm phí giao hàng.\nShop báo giúp mình phí giao và cách thanh toán nhé.` : "";
    tin.hidden = !t; nut.href = goc + (t ? "?text=" + encodeURIComponent(tin.value) : ""); nut.classList.toggle("tat", !t); nut.setAttribute("aria-disabled", String(!t)); bao.textContent = "";
  };
  o.forEach((x) => {
    const v = x.querySelector("input");
    x.addEventListener("click", (e) => { const b = e.target.closest("[data-buoc]"); if (b) { v.value = Math.min(99, Math.max(0, so(x) + +b.dataset.buoc)); ve(); } });
    v.addEventListener("input", ve); v.addEventListener("change", () => { v.value = so(x); ve(); });
  });
  const chepCu = () => { tin.focus(); tin.select(); try { return document.execCommand("copy"); } catch { return false; } };
  nut.addEventListener("click", (e) => {
    if (!tin.value) { e.preventDefault(); bao.textContent = "Bạn chọn số lượng ở ít nhất một mẫu trước nhé."; return; }
    const xong = (ok) => { bao.textContent = ok ? "Đang mở Messenger của fanpage. Nếu ô chat trống, bạn dán vào: lời nhắn đã được chép sẵn." : "Máy chưa chép được. Bạn giữ vào ô lời nhắn để chép, rồi dán vào Messenger của fanpage."; };
    if (chepCu()) xong(true); else if (navigator.clipboard) navigator.clipboard.writeText(tin.value).then(() => xong(true), () => xong(false)); else xong(false);
  });
  ve();
})();
