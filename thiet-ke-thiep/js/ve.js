/* Vẽ thiệp lên canvas (toạ độ gốc 360 x 640), hiệu ứng động và nhạc. */
(function () {
  'use strict';
  const { mau, DIP, MAU_LOC, muaNay, ngayToi } = window.DL;
  const daTai = new Map();
  function taiPhong(ten, chu) {
    const k = ten + '|' + [...new Set(chu)].sort().join('');
    if (!daTai.has(k)) daTai.set(k, Promise.race([document.fonts.load(`40px "${ten}"`, chu || 'a').catch(() => {}), new Promise((r) => setTimeout(r, 4000))]));
    return daTai.get(k);
  }
  const phong = (ten, co, kieu = '') => `${kieu} ${co}px "${ten}", "Times New Roman", serif`;
  function ngatDong(x, chu, rong) {
    const ra = [];
    chu.split('\n').forEach((doan) => { let d = ''; doan.split(/\s+/).forEach((t) => { const thu = d ? d + ' ' + t : t; if (d && x.measureText(thu).width > rong) { ra.push(d); d = t; } else d = thu; }); ra.push(d); });
    return ra;
  }
  const luc = (o) => ({ mua: muaNay(), dip: `${DIP[o.d].ten} ${(ngayToi(o.d) || new Date()).getFullYear()}`, ngay: new Date().toLocaleDateString('vi-VN'), tu: o.kt, khong: '' })[o.k];
  /* Bản để gửi: chốt dòng thời gian, mở lúc nào cũng thấy như nhau */
  const chot = (o) => (o.k === 'khong' ? o : { ...o, k: 'tu', kt: luc(o) });
  function dongKy(o) {
    const ai = `${o.g || o.x[1]} gửi ${o.n || o.x[0]}`;
    const l = luc(o); return l ? `${l} · ${ai}` : ai;
  }
  function veDau(x, o, px, py) {
    const chu = (o.s || (o.g || o.c || 'T').trim()[0] || 'T').toUpperCase(), c = 34;
    x.save(); x.translate(px + c / 2, py); x.rotate(-0.06); x.fillStyle = '#c8281e'; x.strokeStyle = '#fff3e0'; x.lineWidth = 1.4;
    x.beginPath(); if (o.sv) x.roundRect(-c / 2, -c / 2, c, c, 3); else x.arc(0, 0, c / 2, 0, 7); x.fill();
    x.beginPath(); if (o.sv) x.roundRect(-c / 2 + 3.5, -c / 2 + 3.5, c - 7, c - 7, 2); else x.arc(0, 0, c / 2 - 3.5, 0, 7); x.stroke();
    x.fillStyle = '#fff3e0'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.font = phong('Playfair Display', [19, 19, 13, 10, 8][Math.min(4, chu.length)], '700'); x.fillText(chu, 0, 1); x.restore();
  }
  /* Chuẩn bị ảnh và phông trước, để vẽ từng khung hình không phải chờ */
  async function chuanBi(o, rong) {
    const a = mau(o.m);
    const [nen, ...st] = await Promise.all([window.Tranh.anhCanh(a.tranh || a.id, rong <= 400 ? 360 : 1080), ...o.st.map((t) => window.Tranh.anhSticker(t[0])), taiPhong(o.f, o.c), taiPhong(o.fl, o.l + dongKy(o) + DIP[o.d].ten + 'gửi ·'), document.fonts.load('700 20px "Playfair Display"', 'AĐ').catch(() => {})]);
    return { nen, st: st.slice(0, o.st.length) };
  }
  function veKhung(cv, o, cb, t = null) {
    const x = cv.getContext('2d'), tl = cv.width / 360, a = mau(o.m), co = a.co || 1;
    x.setTransform(tl, 0, 0, tl, 0, 0); x.clearRect(0, 0, 360, 640);
    x.filter = MAU_LOC[o.ml][1]; x.drawImage(cb.nen, 0, 0, 360, 640); x.filter = 'none';
    x.textAlign = 'center'; x.textBaseline = 'alphabetic'; x.lineJoin = 'round';
    x.fillStyle = a.t; x.font = phong(o.fl, 11 * co, '600'); x.fillText(`${o.nd || DIP[o.d].ten} · gửi ${o.n || o.x[0]}`, 180, a.y + 8);
    let s = 62 * co; x.font = phong(o.f, s); const w = x.measureText(o.c).width; if (w > a.r) { s *= a.r / w; x.font = phong(o.f, s); }
    x.fillText(o.c, 180, a.y + 14 + 50 * co);
    x.fillStyle = a.c; let cl = 15 * co, d; const tren = a.y + 98 * co, cao = a.k[1] - 24 - tren;
    do { x.font = phong(o.fl, cl, '500'); d = ngatDong(x, o.l, a.r); cl -= 0.5; } while (d.length * cl * 1.32 > cao && cl > 7.5);
    d.forEach((c, i) => x.fillText(c, 180, tren + 4 + i * (cl + 0.5) * 1.32));
    x.textAlign = 'right'; x.fillStyle = a.t; let ck = 12 * co; const ky = dongKy(o); x.font = phong(o.fl, ck, '500'); const kw = x.measureText(ky).width, toiDa = a.k[0] - (180 - a.r / 2) + 12; if (kw > toiDa) { ck *= toiDa / kw; x.font = phong(o.fl, ck, '500'); }
    x.fillText(ky, a.k[0], a.k[1] + 4); veDau(x, o, a.k[0] + 7, a.k[1]);
    o.st.forEach((q, i) => { if (cb.st[i]) x.drawImage(cb.st[i], q[1] - 40 * q[3], q[2] - 40 * q[3], 80 * q[3], 80 * q[3]); });
    if (t !== null) o.e.forEach((e) => HU[e]?.(x, t));
  }
  const g = (i, k) => { const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return v - Math.floor(v); };
  const roi = (x, t, n, ve, nhanh) => { for (let i = 0; i < n; i++) { const v = nhanh * (0.6 + g(i, 3) * 0.8), y = ((g(i, 1) * 680 + t * v) % 680) - 20, px = g(i, 2) * 360 + Math.sin(t * 0.8 + i) * 14; x.save(); x.translate(px, y); ve(i); x.restore(); } };
  const HU = {
    tuyet: (x, t) => roi(x, t, 60, (i) => { x.globalAlpha = 0.55 + g(i, 4) * 0.45; x.fillStyle = '#fff'; x.beginPath(); x.arc(0, 0, 1 + g(i, 5) * 3, 0, 7); x.fill(); }, 34),
    la: (x, t) => roi(x, t, 18, (i) => { x.rotate(t + i); x.fillStyle = ['#d9742b', '#c8372d', '#e0a93c'][i % 3]; x.beginPath(); x.ellipse(0, 0, 8, 4, 0, 0, 7); x.fill(); }, 40),
    dao: (x, t) => roi(x, t, 26, (i) => { x.rotate(t * 1.2 + i); x.fillStyle = i % 2 ? '#ff9ec0' : '#ffd0de'; x.beginPath(); x.ellipse(0, 0, 6, 3.6, 0, 0, 7); x.fill(); }, 36),
    giay: (x, t) => roi(x, t, 46, (i) => { x.rotate(t * 2 + i); x.scale(1, Math.cos(t * 3 + i)); x.fillStyle = ['#ff5a4d', '#ffd257', '#5ad1a4', '#6bb8ff', '#ff9ed0'][i % 5]; x.fillRect(-4, -2.5, 8, 5); }, 60),
    sao: (x, t) => { for (let i = 0; i < 26; i++) { const a = Math.max(0, Math.sin(t * 2 + i * 1.7)), r = 2 + g(i, 3) * 5; x.save(); x.translate(g(i, 1) * 360, g(i, 2) * 640); x.globalAlpha = a; x.fillStyle = '#fff'; x.beginPath(); x.moveTo(0, -r); x.quadraticCurveTo(0, 0, r, 0); x.quadraticCurveTo(0, 0, 0, r); x.quadraticCurveTo(0, 0, -r, 0); x.quadraticCurveTo(0, 0, 0, -r); x.fill(); x.restore(); } },
    vang: (x, t) => { for (let i = 0; i < 60; i++) { x.save(); x.globalAlpha = Math.max(0, Math.sin(t * 3 + i * 2.3)) * 0.9; x.fillStyle = i % 3 ? '#ffd257' : '#fff1b8'; x.beginPath(); x.arc(g(i, 1) * 360, (g(i, 2) * 640 + t * 12) % 640, 0.8 + g(i, 3) * 1.8, 0, 7); x.fill(); x.restore(); } },
    phao: (x, t) => { for (let k = 0; k < 4; k++) { const ck = t / 2.4 + k * 0.25, v = Math.floor(ck), p = ck - v, cx = 50 + g(v, k + 1) * 260, cy = 60 + g(v, k + 7) * 260; x.save(); x.globalAlpha = 1 - p; x.strokeStyle = ['#ffd257', '#ff8fa8', '#7fd6e8', '#fff'][(v + k) % 4]; x.lineWidth = 2; x.lineCap = 'round'; for (let i = 0; i < 18; i++) { const a = (i / 18) * Math.PI * 2, r = 72 * Math.sqrt(p); x.beginPath(); x.moveTo(cx + Math.cos(a) * r * 0.75, cy + Math.sin(a) * r * 0.75 + p * p * 26); x.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r + p * p * 26); x.stroke(); } x.restore(); } }
  };
  async function veTinh(cv, o, rong = 360, hieuUng = false) {
    const cb = await chuanBi(o, rong); cv.width = rong; cv.height = Math.round((rong * 16) / 9); veKhung(cv, o, cb, hieuUng ? 1.7 : null); return cv;
  }
  const itDong = () => window.DL.kho.doc('itDong', false) || matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* Thiệp động: gọi cap(o) khi thiệp đổi, dung() khi đóng */
  function may(cv, rong = 720) {
    let o = null, cb = null, lan = 0, raf = 0;
    cv.width = rong; cv.height = (rong * 16) / 9;
    const vong = (ms) => { raf = 0; if (!o || !cb) return; veKhung(cv, o, cb, itDong() ? 1.7 : ms / 1000); if (!itDong() && o.e.length) raf = requestAnimationFrame(vong); };
    return {
      async cap(moi) { const l = ++lan; const ban = structuredClone(moi), c = await chuanBi(ban, rong); if (l !== lan) return; o = ban; cb = c; cancelAnimationFrame(raf); vong(performance.now()); },
      dung() { lan++; cancelAnimationFrame(raf); o = null; }
    };
  }

  /* Nhạc: mỗi tiếng một nốt, thanh điệu quyết định cao độ */
  const THANH = [['\u0301', 4], ['\u0303', 5], ['\u0309', 1], ['\u0300', 0], ['\u0323', -1]], THANG = [0, 2, 4, 7, 9, 12, 14, 16];
  let ac = null, dangKeu = [];
  function not(chu, kieu) {
    return chu.split(/\s+/).filter((c) => /\p{L}/u.test(c)).slice(0, 40).map((c, i) => { const f = c.normalize('NFD'), b = (THANH.find(([k]) => f.includes(k)) || [0, 2])[1]; const n = Math.max(0, Math.min(7, b + 1 + Math.round(g(i + 1, kieu + 1) * 2))); return { cao: 392 * 2 ** (THANG[n] / 12), dai: /[.,!?]$/.test(c) ? 0.72 : 0.36 }; });
  }
  function tat() { dangKeu.forEach((n) => { try { n.stop(); } catch { /* đã dừng */ } }); dangKeu = []; }
  function choi(o, toi) {
    ac = ac || new AudioContext(); ac.resume(); tat();
    const [song, tan] = [['sine', 1.1], ['triangle', 0.7], ['sine', 0.5], ['sawtooth', 0.6]][o.nh ?? 0], am = window.DL.kho.doc('amLuong', 100) / 100, ra = ac.createGain(), loc = ac.createBiquadFilter();
    loc.type = 'lowpass'; loc.frequency.value = song === 'sawtooth' ? 1300 : 4200; ra.gain.value = 0.22 * am; loc.connect(ra); ra.connect(ac.destination); if (toi) ra.connect(toi(ac));
    let t = ac.currentTime + 0.08;
    not(o.l, o.nc).forEach((n, i) => { [[n.cao, 1], ...(i % 4 === 0 ? [[n.cao / 2, 0.5]] : [])].forEach(([f, v]) => { const s = ac.createOscillator(), e = ac.createGain(); s.type = song; s.frequency.value = f; e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(v, t + (o.nh === 2 ? 0.09 : 0.012)); e.gain.exponentialRampToValueAtTime(0.001, t + n.dai + tan); s.connect(e); e.connect(loc); s.start(t); s.stop(t + n.dai + tan); dangKeu.push(s); }); t += n.dai; });
    return t - ac.currentTime;
  }
  async function quayClip(o, giay = 7) {
    if (!window.MediaRecorder || !HTMLCanvasElement.prototype.captureStream) throw new Error('Trình duyệt này chưa quay được clip.');
    const cv = document.createElement('canvas'), cb = await chuanBi(o, 720); cv.width = 720; cv.height = 1280; veKhung(cv, o, cb, 0);
    const dong = cv.captureStream(30); let het = giay;
    if (o.nh !== null) het = Math.min(18, Math.max(giay, choi(o, (c) => { const d = c.createMediaStreamDestination(); dong.addTrack(d.stream.getAudioTracks()[0]); return d; }) + 0.6));
    const loai = ['video/mp4;codecs=avc1.42E01E,mp4a.40.2', 'video/webm;codecs=vp9,opus', 'video/webm'].find((l) => MediaRecorder.isTypeSupported(l)) || '', q = new MediaRecorder(dong, loai ? { mimeType: loai, videoBitsPerSecond: 5e6 } : {}), manh = [];
    q.ondataavailable = (e) => e.data.size && manh.push(e.data);
    return new Promise((xong, hong) => {
      const dau = performance.now(); q.onerror = () => hong(new Error('Quay clip bị lỗi.')); q.onstop = () => { tat(); xong(new Blob(manh, { type: q.mimeType })); }; q.start(500);
      const nhip = setInterval(() => { const t = (performance.now() - dau) / 1000; if (t > het) { clearInterval(nhip); q.stop(); return; } veKhung(cv, o, cb, t); }, 33);
    });
  }
  const xuatAnh = async (o) => { const cv = await veTinh(document.createElement('canvas'), o, 1080, true); return new Promise((r, h) => cv.toBlob((b) => (b ? r(b) : h(new Error('Không xuất được ảnh.'))), 'image/png')); };
  window.Ve = { veTinh, may, choi, tat, quayClip, xuatAnh, itDong, dongKy, chot };
})();
