/* Trang tự thiết kế thiệp: lọc mẫu theo dịp và mở trình chỉnh thiệp. */
(function () {
  'use strict';
  const { DIP } = DL, { nut } = UI, mau = [...document.querySelectorAll('.tk-mau')], loc = document.getElementById('loc');
  const xa = (d) => { const n = DL.ngayToi(d); return n ? DL.conNgay(n) : 999; };
  const thuTu = Object.keys(DIP).sort((a, b) => xa(a) - xa(b));
  mau.forEach((b) => { UI.mat.observe(b.querySelector('canvas')); b.onclick = () => LamThiep.mo(DL.thiepMoi(b.dataset.id)); });
  function chon(d) {
    mau.forEach((b) => { b.hidden = d !== 'all' && b.dataset.dip !== d; });
    [...loc.children].forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.dip === d)));
  }
  loc.append(...thuTu.map((d) => nut([DIP[d].ten, xa(d) < 61 && UI.tao('small', {}, DL.chuConNgay(DL.ngayToi(d)))].filter(Boolean), () => chon(d), '', { 'data-dip': d })), nut('Tất cả', () => chon('all'), '', { 'data-dip': 'all' }));
  chon(thuTu[0]);
  document.getElementById('bat-dau').onclick = () => { const cu = DL.sachThiep(DL.kho.doc('nhap', null)); LamThiep.mo(cu || DL.thiepMoi(mau.find((b) => !b.hidden).dataset.id)); };
  function theoLink() {
    const g = (location.hash.match(/^#lam-thiep=(.+)$/) || [])[1], o = g && DL.sachThiep(DL.mo(g));
    if (o) LamThiep.mo(o);
  }
  addEventListener('hashchange', theoLink); theoLink();
})();
