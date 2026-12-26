/* Bài đã hẹn giờ trên fanpage: đến giờ thì hiện luôn trên web, không cần đăng tay. */
(() => {
  const o = document.querySelector("[data-tin]"); if (!o) return;
  const loai = o.dataset.tin;
  fetch("/bang-tin/sap-dang.json", { cache: "no-cache" }).then(r => r.json()).then(ds => {
    ds.filter(b => Date.parse(b.gio) <= Date.now()).forEach(b => {
      if (o.querySelector(loai === "bai" ? `#bai-${b.so}` : `[href$="#bai-${b.so}"]`)) return;
      o.insertAdjacentHTML("afterbegin", b[loai]);
      if (loai === "nho" && o.children.length > 4) o.lastElementChild.remove();
    });
    const dich = loai === "bai" && location.hash && document.getElementById(location.hash.slice(1)); if (dich) dich.scrollIntoView();
  }).catch(() => {});
})();
