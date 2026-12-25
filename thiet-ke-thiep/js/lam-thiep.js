/* Trình làm thiệp: xem trước bên trái, các ngăn chỉnh bên phải. */
(function () {
  'use strict';
  const { DIP, MAU, LOI, XUNG, PHONG_TIEU, PHONG_LOI, MAU_LOC, HIEU_UNG } = DL, { tao, nut, nhap, bao } = UI;
  const hop = document.getElementById('lam');
  let o = null, cu = [], the = 'Lời', may = null, keo = null, hen = 0;

  const cv = tao('canvas', { role: 'img', tabindex: '0' });
  const nHoan = nut('↶', () => { if (cu.length) { o = cu.pop(); veLai(); } }, 'n', { 'aria-label': 'Hoàn tác' });
  const nDip = nut('', () => mo('Dịp'), 'n'), nAi = nut('', () => mo('Gửi ai'), 'n');
  const thanh = tao('nav', { class: 'the', 'aria-label': 'Ngăn chỉnh thiệp' }), noi = tao('div', { class: 'noi' }), ngan = tao('aside', { class: 'ngan' }, thanh, noi);
  hop.append(
    tao('header', {}, tao('h2', {}, 'Thiết kế thiệp', tao('span', {}, 'Buổi Trưa Hè')), nHoan, nut('✦ Đổi ngẫu nhiên', goiY, 'n'), nut('Gửi', gui, 'n do'), nut('✕', () => hop.close(), 'n', { 'aria-label': 'Đóng' })),
    tao('div', { class: 'ban' }, tao('div', { class: 'hang' }, nDip, nAi, nut('▶', xemTu, 'n day', { 'aria-label': 'Nghe nhạc và xem thiệp động' })), tao('div', { class: 'khung' }, cv), nut('Mẫu', () => mo('Mẫu'), 'n mau-nut')), ngan);

  function doi(sua, veNgan = true) { cu.push(structuredClone(o)); if (cu.length > 40) cu.shift(); sua(o); veLai(veNgan); }
  /* Gõ chữ: gộp cả lượt gõ thành một bước hoàn tác */
  function go(khoa, gt) { if (!hen) cu.push(structuredClone(o)); clearTimeout(hen); hen = setTimeout(() => { hen = 0; }, 900); o[khoa] = gt; if (khoa === 'l') o.i = -1; veLai(false); }
  function veLai(veNgan = true) {
    nHoan.disabled = !cu.length; nDip.textContent = DIP[o.d].ten + ' ▾'; nAi.textContent = `Gửi ${o.n || o.x[0]} ▾`;
    cv.setAttribute('aria-label', `Thiệp ${DIP[o.d].ten} gửi ${o.n || o.x[0]}: ${o.c}. ${o.l}`);
    may?.cap(o).catch((e) => { console.error(e); bao('Chưa vẽ được thiệp, thử mẫu khác nhé'); }); DL.kho.ghi('nhap', o); if (veNgan) { const t = noi.scrollTop; veNoi(); noi.scrollTop = t; }
  }
  function mo(ten) { the = ten; ngan.classList.remove('gon'); veNoi(); noi.scrollTop = 0; }

  const tieu = (t) => tao('h3', {}, t), hang = (...c) => tao('div', { class: 'hang' }, ...c);
  const chip = (chu, bat, bam, them) => nut(chu, bam, 'n', { 'aria-pressed': String(!!bat), ...them });
  const viet = (nhan, khoa, dai, them = {}) => nhap(nhan, { value: o[khoa], maxlength: dai, oninput: (e) => go(khoa, e.target.value), ...them });
  const doiXung = (x) => doi((t) => { t.x = [...x]; if (t.i >= 0) t.l = DL.ghepLoi(LOI[t.d][t.i], t.x); });
  const chonXung = () => [tieu('Xưng hô'), hang(...XUNG.map((x) => chip(`Gọi ${x[0]}, xưng ${x[1]}`, x[0] === o.x[0] && x[1] === o.x[1], () => doiXung(x))))];
  const chonGui = () => [viet('Tên bạn (không bắt buộc, tối đa 24 ký tự)', 'g', 24, { placeholder: 'Ví dụ: Lan' }), tao('p', { class: 'phu' }, 'Hiện trên phong bì và thiệp để người nhận biết ai gửi. Để trống vẫn gửi được.')];
  const chonNhan = () => viet('Tên người nhận (không bắt buộc, tối đa 24 ký tự)', 'n', 24, { placeholder: 'Ví dụ: Bà Nội' });

  const NGAN = {
    'Lời': () => [tieu('Lời chúc'), ...LOI[o.d].map((c, i) => nut(DL.ghepLoi(c, o.x), () => doi((t) => { t.i = i; t.l = DL.ghepLoi(c, t.x); }), 'cau', { 'aria-pressed': String(o.i === i) })), nhap('Lời trên thiệp', { rows: 4, maxlength: 320, value: o.l, oninput: (e) => go('l', e.target.value) }, 'textarea'), ...chonXung()],
    'Chữ': () => [tieu('Chữ thư pháp'), viet('Tự viết (tối đa 24 ký tự)', 'c', 24), tieu('Hợp dịp ' + DIP[o.d].ten), hang(...DIP[o.d].chu.map((c) => chip(c, o.c === c, () => doi((t) => { t.c = c; })))), tieu('Lối viết'), tao('div', { class: 'luoi' }, PHONG_TIEU.map((f) => nut(tao('span', { class: 'pc', style: `font-family:"${f}"` }, o.c || 'Chữ'), () => doi((t) => { t.f = f; }), 'the-mau', { 'aria-pressed': String(o.f === f), 'aria-label': 'Lối viết ' + f })))],
    'Ký tên': () => [tieu('Ký tên'), hang(...[['mua', DL.muaNay()], ['dip', DIP[o.d].ten], ['ngay', 'Ngày hôm nay'], ['tu', 'Tự ghi'], ['khong', 'Không hiện']].map(([k, t]) => chip(t, o.k === k, () => doi((q) => { q.k = k; })))), o.k === 'tu' && viet('Dòng thời gian', 'kt', 40, { placeholder: 'Ví dụ: Đêm 24, Hà Nội' }), tieu('Người gửi, người nhận'), chonGui(), chonNhan(), tieu('Con dấu'), viet('Chữ khắc trên dấu (1 – 4 chữ cái)', 's', 4), hang(chip('Dấu vuông', o.sv, () => doi((t) => { t.sv = 1; })), chip('Dấu tròn', !o.sv, () => doi((t) => { t.sv = 0; })))],
    'Nhạc': () => [tieu('Nhạc từ lời chúc'), tao('p', { class: 'phu' }, 'Mỗi tiếng trong lời chúc thành một nốt; thanh điệu quyết định nốt cao hay thấp.'), hang(chip('Không nhạc', o.nh === null, () => { Ve.tat(); doi((t) => { t.nh = null; }); }), ...['Hộp nhạc', 'Đàn tranh', 'Sáo trúc', 'Ghi-ta'].map((t, i) => chip(t, o.nh === i, () => { doi((q) => { q.nh = i; }); Ve.choi(o); }))), tieu('Nghe'), hang(nut('▶ Nghe thử', () => { if (o.nh === null) doi((t) => { t.nh = 0; }); Ve.choi(o); }, 'n'), nut('Giai điệu khác', () => { doi((t) => { t.nh ??= 0; t.nc = (t.nc + 1) % 1000; }); Ve.choi(o); }, 'n'), nut('Dừng', Ve.tat, 'n'))],
    'Phông': () => [tieu('Phông chữ lời chúc'), tao('div', { class: 'luoi' }, PHONG_LOI.map((f) => nut([tao('span', { style: `font:18px/24px "${f}"` }, 'Mùa lễ an lành'), tao('small', {}, tao('br'), f)], () => doi((t) => { t.fl = f; }), 'the-mau', { 'aria-pressed': String(o.fl === f) })))],
    'Hiệu ứng': () => [tieu('Hiệu ứng (tối đa 2)'), hang(chip('Không', !o.e.length, () => doi((t) => { t.e = []; })), ...HIEU_UNG.map(([k, t]) => chip(t, o.e.includes(k), () => { if (!o.e.includes(k) && o.e.length >= 2) return bao('Chọn tối đa 2 hiệu ứng, bỏ bớt một cái nhé'); doi((q) => { q.e = q.e.includes(k) ? q.e.filter((v) => v !== k) : [...q.e, k]; }); }))), Ve.itDong() && tao('p', { class: 'phu' }, 'Máy đang bật giảm chuyển động nên hiệu ứng đứng yên.')],
    'Màu': () => [tieu('Kiểu màu'), hang(...MAU_LOC.map(([t], i) => chip(t, o.ml === i, () => doi((q) => { q.ml = i; }))))],
    'Sticker': () => [tieu('Sticker (tối đa 3)'), tao('p', { class: 'phu' }, 'Chạm để thêm, rồi kéo sticker trên thiệp tới chỗ bạn thích.'), ...o.st.map((s, i) => hang(tao('b', {}, Tranh.STICKER[s[0]][0]), nut('−', () => doi((t) => { t.st[i][3] = Math.max(0.5, t.st[i][3] - 0.2); }), 'n', { 'aria-label': 'Thu nhỏ' }), nut('+', () => doi((t) => { t.st[i][3] = Math.min(2, t.st[i][3] + 0.2); }), 'n', { 'aria-label': 'Phóng to' }), nut('Bỏ', () => doi((t) => { t.st.splice(i, 1); }), 'n'))), tao('div', { class: 'luoi' }, Object.entries(Tranh.STICKER).map(([k, [ten]]) => { const b = nut(ten, () => { if (o.st.length >= 3) return bao('Thiệp đã đủ 3 sticker, bỏ bớt một cái nhé'); doi((t) => { t.st.push([k, 90 + t.st.length * 90, 330, 1]); }); }, 'the-mau'); const h = tao('span'); h.innerHTML = Tranh.svgSticker(k, 64); b.prepend(h); return b; }))],
    'Mẫu': () => [tieu('Mẫu ' + DIP[o.d].ten), hang(nut('Ngẫu nhiên', () => { const c = MAU.filter((a) => a.dip === o.d && a.id !== o.m); if (c.length) doiMau(c[Math.floor(Math.random() * c.length)]); }, 'n')), tao('div', { class: 'luoi' }, MAU.filter((a) => a.dip === o.d).map((a) => nut([UI.nho(a.id), a.ten], () => doiMau(a), 'the-mau', { 'aria-pressed': String(o.m === a.id) })))],
    'Dịp': () => [tieu('Dịp gì?'), hang(...Object.entries(DIP).map(([k, d]) => chip(d.ten, o.d === k, () => doi((t) => { const a = MAU.find((v) => v.dip === k), m = DL.thiepMoi(a.id, t.x); Object.assign(t, { m: m.m, d: m.d, c: m.c, l: m.l, i: m.i, e: m.e }); }))))],
    'Gửi ai': () => [tieu('Gửi ai'), chonNhan(), ...chonXung(), tieu('Người gửi'), chonGui()]
  };
  const doiMau = (a) => doi((t) => { t.m = a.id; if (MAU.some((v) => v.chu === t.c)) t.c = a.chu; });
  function veNoi() {
    thanh.replaceChildren(...['Lời', 'Chữ', 'Mẫu', 'Sticker', 'Ký tên', 'Nhạc', 'Phông', 'Hiệu ứng', ...('filter' in CanvasRenderingContext2D.prototype ? ['Màu'] : [])].map((t) => nut(t, () => { if (the === t && matchMedia('(max-width: 800px)').matches) ngan.classList.toggle('gon'); else mo(t); }, '', { 'aria-selected': String(the === t) })));
    noi.replaceChildren(...NGAN[the]().flat().filter(Boolean));
  }
  function goiY() {
    const lay = (d) => d[Math.floor(Math.random() * d.length)];
    doi((t) => { const a = lay(MAU.filter((v) => v.dip === t.d)); t.m = a.id; t.c = lay(DIP[t.d].chu); t.i = Math.floor(Math.random() * LOI[t.d].length); t.l = DL.ghepLoi(LOI[t.d][t.i], t.x); t.f = lay(PHONG_TIEU.slice(0, 6)); t.e = [lay(HIEU_UNG)[0]]; t.ml = Math.random() < 0.7 ? 0 : 1 + Math.floor(Math.random() * 5); });
  }
  function xemTu() { if (o.nh !== null) Ve.choi(o); else bao('Thiệp chưa có nhạc, thêm ở ngăn Nhạc nhé'); veLai(false); }

  /* Chạm vào thiệp: kéo sticker, hoặc mở ngăn của phần vừa chạm */
  const diem = (e) => { const r = cv.getBoundingClientRect(); return [((e.clientX - r.left) / r.width) * 360, ((e.clientY - r.top) / r.height) * 640]; };
  cv.addEventListener('pointerdown', (e) => { const [x, y] = diem(e); const i = o.st.findLastIndex((s) => Math.hypot(s[1] - x, s[2] - y) < 42 * s[3]); keo = { i, x, y, di: false, truoc: structuredClone(o) }; if (i >= 0) cv.setPointerCapture(e.pointerId); });
  cv.addEventListener('pointermove', (e) => { if (!keo || keo.i < 0) return; const [x, y] = diem(e); if (Math.hypot(x - keo.x, y - keo.y) > 3) keo.di = true; if (!keo.di) return; o.st[keo.i][1] = Math.round(Math.min(340, Math.max(20, x))); o.st[keo.i][2] = Math.round(Math.min(620, Math.max(20, y))); may.cap(o); });
  cv.addEventListener('pointerup', (e) => { if (!keo) return; const k = keo; keo = null; if (k.di) { cu.push(k.truoc); veLai(false); return; } if (k.i >= 0) return mo('Sticker'); const [, y] = diem(e), a = DL.mau(o.m), co = a.co || 1; mo(y < a.y - 12 ? 'Mẫu' : y < a.y + 14 ? 'Gửi ai' : y < a.y + 70 * co ? 'Chữ' : y < a.k[1] - 20 ? 'Lời' : y < a.k[1] + 24 ? 'Ký tên' : 'Mẫu'); });
  cv.addEventListener('pointercancel', () => { keo = null; });

  function gui() {
    if (!o.l.trim() && !o.c.trim()) return bao('Thiệp chưa có chữ nào, viết vài lời nhé');
    const link = DL.linkThiep(Ve.chot(o)), ten = 'thiep-' + o.d, tt = tao('p', { class: 'phu', role: 'status' });
    const lam = (chu, viec) => async (e) => { const b = e.currentTarget; b.disabled = true; tt.textContent = chu; try { await viec(); tt.textContent = 'Xong, tệp đã nằm trong mục tải về.'; } catch (l) { console.error(l); tt.textContent = l.message; } b.disabled = false; };
    UI.moHop('Gửi thiệp', tao('p', {}, 'Chép link này gửi qua Zalo, Messenger hoặc tin nhắn. Người nhận mở phong bì để xem thiệp. Nội dung nằm ngay trong link, nên ai có link cũng đọc được.'), UI.oLink(link), location.protocol === 'file:' || ['localhost', '127.0.0.1'].includes(location.hostname) ? tao('p', { class: 'trong' }, 'Trang đang chạy trên máy này, nên link chỉ mở được ở đây. Khi trang được đưa lên mạng, link sẽ mở được ở mọi máy. Còn ảnh và clip thì gửi được ngay.') : null, tao('h3', {}, 'Tải về'), tao('div', { class: 'hang' }, nut('Tải ảnh PNG', lam('Đang vẽ ảnh…', async () => DL.taiTep(await Ve.xuatAnh(o), ten + '.png'))), nut('Tải clip', lam('Đang quay clip, giữ trang này mở nhé…', async () => { const b = await Ve.quayClip(o); DL.taiTep(b, ten + (b.type.includes('mp4') ? '.mp4' : '.webm')); }))), tt, tao('h3', {}, 'Muốn tặng thiệp giấy?'), tao('p', {}, 'Shop có thiệp postcard để bạn tự tay viết lời chúc này lên.'), tao('a', { class: 'nut', href: '/danh-muc/thiep/' }, 'Xem thiệp giấy của shop'));
  }
  hop.addEventListener('close', () => { Ve.tat(); may?.dung(); may = null; if (location.hash.startsWith('#lam-thiep')) history.replaceState(null, '', location.pathname + location.search); });
  window.LamThiep = { mo(thiep, ngan1 = 'Lời') { o = thiep; cu = []; the = ngan1; ngan.classList.toggle('gon', matchMedia('(max-width: 800px)').matches); if (!hop.open) hop.showModal(); may?.dung(); may = Ve.may(cv); veLai(); noi.scrollTop = 0; } };
})();
