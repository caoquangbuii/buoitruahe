/* Tiện ích giao diện dùng chung. Chữ người dùng nhập luôn vào DOM bằng textContent. */
(function () {
  'use strict';
  function tao(the, thuoc = {}, ...con) {
    const e = document.createElement(the);
    for (const [k, v] of Object.entries(thuoc)) { if (v === undefined || v === null || v === false) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'class') e.className = v; else if (k === 'value' || k === 'checked') e[k] = v; else e.setAttribute(k, v === true ? '' : v); }
    e.append(...con.flat().filter((c) => c !== null && c !== undefined && c !== false)); return e;
  }
  const nut = (chu, bam, lop = 'nut', them = {}) => tao('button', { type: 'button', class: lop, onclick: bam, ...them }, chu);
  function nhap(nhan, thuoc = {}, kieu = 'input') { const i = tao(kieu, thuoc); const l = tao('label', { class: 'o-nhap' }, nhan, i); l.o = i; return l; }
  function chon(nhan, muc, them = {}) { const s = tao('select', them, muc.map(([v, t]) => tao('option', { value: v }, t))); const l = tao('label', { class: 'o-nhap' }, nhan, s); l.o = s; return l; }
  let hen;
  function bao(chu) { const b = document.getElementById('bao'); b.textContent = chu; if (b.hidePopover) { try { b.hidePopover(); } catch { /* chưa mở */ } b.showPopover(); } clearTimeout(hen); hen = setTimeout(() => { try { b.hidePopover(); } catch { /* đã đóng */ } }, 3200); }
  const hop = document.getElementById('hop');
  function moHop(ten, ...con) { document.getElementById('hop-ten').textContent = ten; document.getElementById('hop-than').replaceChildren(...con.flat().filter(Boolean)); if (!hop.open) hop.showModal(); hop.scrollTop = 0; }
  if (hop) { hop.querySelector('.x').onclick = () => hop.close(); hop.addEventListener('click', (e) => { if (e.target === hop) hop.close(); }); }
  async function chepBao(s, chu = 'Đã chép link') { bao((await window.DL.chep(s)) ? chu : 'Không chép được, bạn chọn rồi chép tay nhé'); }
  function oLink(link) { return tao('div', {}, nhap('Link', { value: link, readonly: true, onfocus: (e) => e.target.select() }), tao('div', { class: 'hang' }, nut('Chép link', () => chepBao(link), 'nut do'), navigator.share && nut('Chia sẻ…', () => navigator.share({ url: link }).catch(() => {})), tao('a', { class: 'nut', href: link, target: '_blank', rel: 'noopener' }, 'Xem thử'))); }
  /* Vẽ thiệp nhỏ khi cuộn tới */
  const ve = (c) => { mat.unobserve(c); if (c.daVe) return; c.daVe = true; window.Ve.veTinh(c, c.thiep || window.DL.thiepMoi(c.dataset.mau), 360).catch((e) => console.error(e)); };
  const mat = new IntersectionObserver((ds) => ds.forEach((d) => d.isIntersecting && ve(d.target)), { rootMargin: '300px' });
  /* Trang mở ở thẻ nền thì trình duyệt chưa báo cuộn: vẽ sẵn để quay lại là có hình */
  setTimeout(() => document.querySelectorAll('canvas[data-mau]').forEach((c) => c.offsetParent && c.getBoundingClientRect().top < innerHeight && ve(c)), 1200);
  function nho(id, thiep) { const c = tao('canvas', { width: 360, height: 640, 'data-mau': id, 'aria-hidden': 'true' }); if (thiep) c.thiep = thiep; mat.observe(c); return c; }
  window.UI = { tao, nut, nhap, chon, bao, moHop, hop, chepBao, oLink, nho, mat };
})();
