/* Dữ liệu: dịp, mẫu, lời chúc, phông, và cách đóng gói thiệp vào link. */
(function () {
  'use strict';
  const NOI = document.currentScript.src; /* để link thiệp đúng cả ở trang từng dịp */
  const DIP = {
    gs: { ten: 'Giáng sinh', ngay: [25, 12], chu: ['Bình Yên', 'An Lành', 'Lung Linh', 'Giáng Sinh', 'Ấm Áp', 'Noel', 'Bình An', 'Bên Nhau', 'Sum Vầy', 'Yêu Thương', 'Phép Màu', 'Ngàn Sao'] },
    nm: { ten: 'Năm mới', ngay: [1, 1], chu: ['Vui', 'Năm Mới', 'Rực Rỡ', 'Khởi Đầu', 'May Mắn', 'Bình An', 'Hy Vọng'] },
    tet: { ten: 'Tết Nguyên đán', tet: true, chu: ['Xuân', 'Phúc', 'Lộc', 'Thọ', 'An Khang', 'Đoàn Viên', 'Sum Vầy', 'Phát Tài'] },
    tn: { ten: 'Lễ tình nhân 14/2', ngay: [14, 2], chu: ['Chung Đôi', 'Yêu', 'Thương', 'Bên Nhau', 'Hẹn Hò'] },
    pn: { ten: 'Ngày 8/3', ngay: [8, 3], chu: ['Rạng Rỡ', 'Trân Quý', 'Dịu Dàng', 'Yêu Thương'] },
    sn: { ten: 'Sinh nhật', chu: ['Điều Ước', 'Tuổi Mới', 'Vui', 'Rạng Rỡ'] },
    co: { ten: 'Cảm ơn', chu: ['Trân Quý', 'Cảm Ơn', 'Biết Ơn', 'Thương Mến'] }
  };
  /* Mùng 1 Tết theo dương lịch */
  const MUNG_MOT = ['2026-02-17', '2027-02-06', '2028-01-26', '2029-02-13', '2030-02-03', '2031-01-23', '2032-02-11', '2033-01-31', '2034-02-19', '2035-02-08'];

  /* y: đỉnh khối chữ; r: bề rộng; t/c: màu tiêu đề/lời; k: vị trí dòng ký [x phải, y] */
  const S = '#ffe3a3', T = '#fff6e6', D = '#2b1d14';
  const m = (id, ten, dip, chu, loi, o) => ({ id, ten, dip, chu, loi, y: 56, r: 250, t: S, c: T, k: [282, 276], ...o });
  const MAU = [
    m('gs-pho-tuyet', 'Phố đêm tuyết', 'gs', 'Bình Yên', 6), m('gs-vong-la', 'Vòng nguyệt quế', 'gs', 'An Lành', 0, { y: 172, r: 176, k: [220, 326], co: 0.8 }), m('gs-cay-den', 'Cây thông trăm đèn', 'gs', 'Lung Linh', 1), m('gs-hop-qua', 'Hộp quà nơ đỏ', 'gs', 'Món Quà', 3, { y: 66, r: 236, k: [262, 274] }),
    m('gs-cua-so', 'Cửa sổ ấm', 'gs', 'Ấm', 4, { y: 70, r: 236, k: [268, 278] }), m('gs-ao-len', 'Áo len Noel', 'gs', 'Noel', 0, { y: 142, t: '#fff2df', k: [282, 350] }), m('gs-cho-thong', 'Chở thông về nhà', 'gs', 'Về Nhà', 5, { t: D, c: '#4a3424' }), m('gs-qua-chau', 'Quả châu đỏ rượu vang', 'gs', 'Giáng Sinh', 1, { y: 212, r: 218, k: [230, 388], co: 0.88 }),
    m('gs-tuan-loc', 'Xe tuần lộc qua phố', 'gs', 'Phép Màu', 3), m('gs-banh-gung', 'Bánh quy gừng', 'gs', 'Ngọt Ngào', 3, { y: 126, r: 240, t: '#c8304a', c: '#5a2a2a', k: [270, 346] }), m('gs-ngo-sao', 'Ngõ sao', 'gs', 'Ngàn Sao', 2, { y: 62 }), m('gs-buu-thiep', 'Bưu thiếp xưa', 'gs', 'Nhớ Nhau', 6, { y: 360, t: '#1f6650', c: '#4a3424', k: [282, 580] }),
    m('gs-lo-suoi', 'Bên lò sưởi', 'gs', 'Quây Quần', 2, { y: 60 }), m('gs-hai-dua', 'Hai đứa mình', 'gs', 'Bên Nhau', 4), m('gs-nguoi-tuyet', 'Người tuyết và các bạn', 'gs', 'Vui', 5, { t: '#a3245a', c: '#5a2a3a' }), m('gs-net-den', 'Một nét đèn', 'gs', 'An', 0, { y: 428, k: [282, 600] }),
    m('gs-cau-tuyet', 'Quả cầu tuyết', 'gs', 'Trong Veo', 1), m('gs-kinh-mau', 'Kính màu', 'gs', 'Đêm Thánh', 0, { y: 78, r: 220, k: [262, 304] }), m('gs-sai-gon', 'Noel Sài Gòn', 'gs', 'Rộn Ràng', 2, { k: [282, 250] }), m('gs-chu-noel', 'Chữ NOEL phủ tuyết', 'gs', 'Đón Noel', 5),
    m('gs-ha-noi', 'Noel Hà Nội', 'gs', 'Đêm Đông', 4), m('gs-da-lat', 'Đà Lạt rừng thông', 'gs', 'Thương', 6, { t: '#fff', c: '#fff' }), m('gs-tau-qua', 'Tàu chở quà', 'gs', 'Quà Noel', 3), m('gs-rung-hat', 'Rừng hát', 'gs', 'Chuông Ngân', 1),
    m('nm-bong-so', 'Bóng số 2027', 'nm', 'Vui', 0, { t: '#ffd98a' }), m('nm-phao-hoa', 'Pháo hoa thành phố', 'nm', 'Năm Mới', 1), m('tet-san-nha', 'Sân nhà ngày Tết', 'tet', 'Xuân', 0, { t: D, c: '#4a3424' }), m('tet-hoa-mai', 'Cành mai vàng', 'tet', 'An Khang', 1, { y: 60 }),
    m('tn-doi-chim', 'Đôi chim trên dây', 'tn', 'Chung Đôi', 0, { t: '#8f2a22', c: '#5a2a1a' }), m('tn-thu-tim', 'Thư tình', 'tn', 'Yêu', 1), m('pn-bo-hoa', 'Bó hoa tháng Ba', 'pn', 'Rạng Rỡ', 0, { tranh: 'co-bo-hoa' }), m('sn-thoi-nen', 'Thổi nến', 'sn', 'Điều Ước', 0, { y: 84, k: [282, 300] }),
    m('sn-meo-bong', 'Mèo và bóng bay', 'sn', 'Tuổi Mới', 1, { t: '#1f6a7a', c: '#24424a' }), m('co-hoa', 'Tách hoa', 'co', 'Trân Quý', 0, { y: 296, t: D, c: '#4a3424', k: [282, 544] }), m('co-bo-hoa', 'Bó hoa', 'co', 'Biết Ơn', 1),
    m('tet-de-xuan', 'Dê con đón Tết', 'tet', 'Xuân', 4, { t: '#a3241c', c: '#4a3424' }), m('tet-mua-lan', 'Múa lân đầu ngõ', 'tet', 'Phát Tài', 5, { k: [282, 290] }), m('tet-banh-chung', 'Đêm nấu bánh chưng', 'tet', 'Đoàn Viên', 6), m('tet-mam-qua', 'Mâm ngũ quả', 'tet', 'Phúc', 1, { y: 60, r: 240 }), m('tet-thuyen-hoa', 'Thuyền hoa về chợ', 'tet', 'Lộc', 7, { t: '#8f2a22', c: '#4a2a1a' }), m('tet-cau-doi', 'Câu đối trước hiên', 'tet', 'An Khang', 3, { t: '#a3241c', c: '#4a3424' }),
    m('nm-dong-ho', 'Đồng hồ nửa đêm', 'nm', 'Khởi Đầu', 4), m('nm-binh-minh', 'Bình minh đầu năm', 'nm', 'Hy Vọng', 5, { k: [282, 262] }), m('nm-khinh-khi', 'Khinh khí cầu', 'nm', 'Bay Xa', 3, { t: '#1b3f66', c: '#1b2f4a', k: [282, 268] }), m('nm-to-lich', 'Tờ lịch đầu tiên', 'nm', 'May Mắn', 6, { t: '#a3241c', c: '#4a2a1a' }),
    m('sn-ten-lua', 'Tên lửa mừng tuổi', 'sn', 'Bay Cao', 3), m('sn-tiec-gau', 'Tiệc của các bạn nhỏ', 'sn', 'Vui', 2, { t: '#a3245a', c: '#5a2a3a' }), m('sn-vuon-dem', 'Tiệc vườn đom đóm', 'sn', 'Rạng Rỡ', 4), m('sn-banh-cup', 'Bánh cupcake', 'sn', 'Ngọt Ngào', 5, { t: '#a3304a', c: '#24424a', k: [282, 262] }),
    m('tn-meo-trang', 'Hai mèo ngắm trăng', 'tn', 'Bên Nhau', 3), m('tn-cay-tim', 'Cây trái tim', 'tn', 'Thương', 4, { t: '#a3243c', c: '#5a2a2a' }), m('tn-bong-tim', 'Chùm bóng trái tim', 'tn', 'Hẹn Hò', 5, { t: '#a3243c', c: '#24424a', k: [282, 270] }), m('tn-hop-keo', 'Hộp sô cô la', 'tn', 'Ngọt Ngào', 6),
    m('pn-xe-hoa', 'Xe hoa đầu phố', 'pn', 'Dịu Dàng', 3, { t: '#a3341c', c: '#4a2a1a' }), m('pn-cua-so', 'Cửa sổ nắng', 'pn', 'Yêu Thương', 4, { t: '#1f6650', c: '#24423a', k: [282, 268] }), m('pn-ao-dai', 'Áo dài tháng Ba', 'pn', 'Trân Quý', 5, { t: '#a32a5a', c: '#5a2a3a' })
  ];

  /* {g}: gọi người nhận, {x}: xưng của người gửi */
  const LOI = {
    gs: ['Nhân dịp Giáng sinh, {x} chúc {g} một mùa lễ an lành, đủ đầy tiếng cười. Hẹn gặp {g} thật sớm.', '{x} chúc {g} đêm Giáng sinh lung linh, bên cạnh toàn người mình thương. Nhớ {g} nhiều.', 'Cuối năm rồi, {x} mong {g} được nghỉ ngơi, thảnh thơi và vui như ngày còn bé.', 'Gửi {g} một hộp quà nhỏ đựng thật nhiều điều dễ thương. {x} luôn ở đây nhé.', 'Ngoài kia trời lạnh, {x} mong trong lòng {g} luôn ấm. Nhớ ăn ngon, ngủ ngon.', 'Đường về nhà cuối năm là đường đẹp nhất. {x} chúc {g} một mùa Noel sum vầy.', 'Tối nay {x} nghĩ tới {g} và mong mọi điều bình yên sẽ ghé nhà {g}. Ôm {g} một cái thật chặt.'],
    nm: ['Năm mới tới rồi! {x} chúc {g} mười hai tháng khoẻ mạnh, vui nhiều hơn lo.', '{x} chúc {g} năm mới có thêm nhiều khởi đầu đẹp và những người đồng hành tử tế.', 'Cảm ơn {g} vì một năm đã qua. Năm mới, {x} mong {g} luôn rạng rỡ.', 'Chúc {g} năm mới dám mơ, dám làm, và lúc mệt thì nhớ gọi {x}.', 'Kim đồng hồ vừa sang năm mới, người đầu tiên {x} muốn chúc là {g}. Bình an nhé!', 'Mặt trời đầu năm đã lên. {x} chúc {g} mỗi sáng thức dậy đều có điều để mong chờ.', 'Tờ lịch đầu tiên còn trắng tinh. {x} chúc {g} viết lên đó thật nhiều ngày vui.'],
    tet: ['Tết đến, {x} kính chúc {g} một mùa xuân an lành, trong nhà luôn rộn tiếng cười.', 'Năm mới {x} chúc {g} sức khoẻ dồi dào, vạn sự hanh thông, xuân về đủ lộc.', 'Hoa đã nở trước sân, {x} chúc {g} một cái Tết đoàn viên và ấm áp.', '{x} chúc {g} năm mới tâm an, nhà yên, việc gì cũng trôi chảy.', 'Năm Mùi tới, {x} chúc {g} thong dong, no ấm và gặp toàn chuyện lành.', 'Trống lân rộn ràng đầu ngõ, {x} chúc {g} một năm phát tài, phát lộc, phát cả tiếng cười.', 'Bên nồi bánh chưng đêm nay, {x} nhớ {g} nhiều. Chúc {g} một cái Tết sum vầy.', '{x} gửi {g} một thuyền hoa đầy nắng. Chúc {g} năm mới lộc biếc, mai vàng, lòng phơi phới.'],
    tn: ['Đi đâu cũng được, miễn là có {g} bên cạnh. {x} thương {g} nhiều lắm.', 'Cảm ơn {g} đã làm những ngày bình thường của {x} thành ngày đáng nhớ.', '{x} chúc hai đứa mình thêm nhiều mùa hoa nữa, vẫn nắm tay như hôm nay.', 'Đêm nay trăng đẹp, mà {x} chỉ mải nhìn {g}. Mình cứ ngồi cạnh nhau thế này nhé.', '{x} trồng một cây toàn trái tim, chiếc lá nào cũng ghi tên {g}.', 'Cuối tuần này {g} rảnh không? {x} muốn rủ {g} đi đâu đó thật vui, chỉ hai đứa mình.', 'Sô cô la rồi sẽ hết, còn {x} thì vẫn thương {g} hoài. Valentine ngọt ngào nhé!'],
    pn: ['Ngày 8/3, {x} chúc {g} luôn rạng rỡ, được yêu thương và được là chính mình.', '{x} gửi {g} một bó hoa và lời cảm ơn vì mọi dịu dàng {g} dành cho {x}.', 'Chúc {g} hôm nay thật vui, và cả những ngày sau cũng vậy.', '{x} chở tới một xe đầy hoa. {g} cứ chọn bó đẹp nhất, vì {g} xứng đáng mà.', 'Chúc {g} mỗi sáng mở cửa đều thấy nắng, thấy hoa và thấy lòng nhẹ tênh.', 'Nhân ngày 8/3, {x} chúc {g} luôn khoẻ, luôn xinh và luôn được trân trọng.'],
    sn: ['Chúc mừng sinh nhật {g}! {x} mong điều {g} ước trước ngọn nến hôm nay sẽ thành thật.', 'Tuổi mới, {x} chúc {g} khoẻ mạnh, nhiều niềm vui và luôn có người ở bên.', 'Hôm nay là ngày của {g}. {x} chúc {g} cười thật nhiều, ăn bánh thật no!', 'Thêm một tuổi là thêm một chuyến bay mới. {x} chúc {g} bay thật cao, thật xa.', 'Đom đóm thắp đèn, bạn bè đông đủ. {x} chúc {g} một tuổi mới rực rỡ và ấm áp.', '{x} chúc {g} tuổi mới ngọt như bánh, sáng như nến, và nhẹ như bóng bay.'],
    co: ['Cảm ơn {g} vì đã luôn ở đó. Những điều {g} làm, {x} đều nhớ.', 'Một lời cảm ơn thì ngắn, nhưng lòng biết ơn {x} dành cho {g} thì dài lắm.', 'Nhờ có {g} mà mọi việc nhẹ hơn nhiều. {x} cảm ơn {g} thật lòng.']
  };
  const XUNG = [['bạn', 'mình'], ['cậu', 'tớ'], ['anh', 'em'], ['chị', 'em'], ['em', 'anh'], ['em', 'chị'], ['bố mẹ', 'con'], ['ông bà', 'cháu'], ['thầy cô', 'em'], ['cô chú', 'cháu'], ['con', 'bố mẹ'], ['mọi người', 'mình'], ['quý khách', 'chúng tôi']];
  const PHONG_TIEU = ['Water Brush', 'Kolker Brush', 'Great Vibes', 'Ephesis', 'Dancing Script', 'Charm', 'Playfair Display', 'Yeseva One', 'Prata', 'Patrick Hand'];
  const PHONG_LOI = ['EB Garamond', 'Playfair Display', 'Prata', 'Be Vietnam Pro', 'Quicksand', 'Patrick Hand', 'Dancing Script'];
  const MAU_LOC = [['Gốc', 'none'], ['Ấm áp', 'sepia(.28) saturate(1.2)'], ['Rực rỡ', 'saturate(1.55) contrast(1.05)'], ['Nhạt màu', 'saturate(.6) brightness(1.08)'], ['Đen trắng', 'grayscale(1) contrast(1.15)'], ['Hồng nhẹ', 'hue-rotate(-18deg) brightness(1.06)'], ['Phim bạc màu', 'sepia(.45) contrast(.9) brightness(1.06)'], ['Xanh đêm', 'hue-rotate(200deg) saturate(.8)'], ['Bạc hà', 'hue-rotate(110deg) saturate(.75)'], ['Tím mơ', 'hue-rotate(270deg) saturate(.85)']];
  const HIEU_UNG = [['tuyet', 'Tuyết rơi'], ['sao', 'Sao nhấp nháy'], ['vang', 'Lấp lánh vàng'], ['phao', 'Pháo hoa'], ['la', 'Lá thu rơi'], ['giay', 'Confetti rơi'], ['dao', 'Cánh đào bay']];

  const mau = (id) => MAU.find((x) => x.id === id) || MAU[0];
  const hoaDau = (s) => s.replace(/(^\s*|[.!?]\s+)(\p{L})/gu, (_, a, b) => a + b.toUpperCase());
  const ghepLoi = (cau, [g, x]) => hoaDau(cau.replaceAll('{g}', g).replaceAll('{x}', x));
  function muaNay(d = new Date()) {
    const t = d.getMonth() + 1; return (t <= 3 ? 'Xuân' : t <= 6 ? 'Hạ' : t <= 9 ? 'Thu' : 'Đông') + ' ' + d.getFullYear();
  }
  const homNay = () => { const d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()); };
  function ngayToi(dip) {
    const nay = homNay(), o = DIP[dip];
    if (o.tet) { const c = MUNG_MOT.map((s) => { const [a, b, e] = s.split('-').map(Number); return new Date(a, b - 1, e); }).find((d) => d >= nay); return c || null; }
    if (!o.ngay) return null;
    return ngayGan(o.ngay[0], o.ngay[1]);
  }
  function ngayGan(ng, th) { const nay = homNay(); const d = new Date(nay.getFullYear(), th - 1, ng); return d >= nay ? d : new Date(nay.getFullYear() + 1, th - 1, ng); }
  const conNgay = (d) => Math.round((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - (() => { const n = homNay(); return Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()); })()) / 864e5);
  const chuConNgay = (d) => { const n = conNgay(d); return n === 0 ? 'Hôm nay' : n === 1 ? 'Ngày mai' : `Còn ${n} ngày`; };

  function thiepMoi(id, xung = 0) {
    const a = mau(id), x = typeof xung === 'number' ? XUNG[xung] : xung;
    return { m: a.id, d: a.dip, c: a.chu, l: ghepLoi(LOI[a.dip][a.loi % LOI[a.dip].length], x), i: a.loi % LOI[a.dip].length, x, n: '', g: '', k: a.dip === 'tet' || a.dip === 'nm' ? 'dip' : 'mua', kt: '', s: '', sv: 1, f: 'Water Brush', fl: 'EB Garamond', e: a.dip === 'gs' ? ['tuyet'] : [], ml: 0, st: [], nh: null, nc: 0 };
  }
  const chuoi = (v, dai) => (typeof v === 'string' ? v.slice(0, dai) : '');
  /* Link là dữ liệu người khác gửi: chỉ nhận đúng kiểu, đúng danh mục. */
  function sachThiep(o) {
    if (!o || typeof o !== 'object' || !MAU.some((a) => a.id === o.m)) return null;
    const g = thiepMoi(o.m);
    if (DIP[o.d]) g.d = o.d;
    g.c = chuoi(o.c, 24); g.l = chuoi(o.l, 320); g.n = chuoi(o.n, 24); g.g = chuoi(o.g, 24); g.kt = chuoi(o.kt, 40); g.s = chuoi(o.s, 4);
    if (Array.isArray(o.x) && o.x.length === 2) g.x = [chuoi(o.x[0], 20) || 'bạn', chuoi(o.x[1], 20) || 'mình'];
    if (['mua', 'dip', 'ngay', 'tu', 'khong'].includes(o.k)) g.k = o.k;
    g.sv = o.sv ? 1 : 0; if (o.nd) g.nd = chuoi(o.nd, 40);
    if (PHONG_TIEU.includes(o.f)) g.f = o.f; if (PHONG_LOI.includes(o.fl)) g.fl = o.fl;
    g.e = Array.isArray(o.e) ? o.e.filter((v) => HIEU_UNG.some((h) => h[0] === v)).slice(0, 2) : [];
    g.ml = MAU_LOC[o.ml] ? Number(o.ml) : 0;
    g.st = Array.isArray(o.st) ? o.st.filter((t) => Array.isArray(t) && Object.hasOwn(window.Tranh.STICKER, t[0])).slice(0, 3).map((t) => [t[0], Math.min(340, Math.max(20, +t[1] || 180)), Math.min(620, Math.max(20, +t[2] || 320)), Math.min(2, Math.max(0.5, +t[3] || 1))]) : [];
    g.nh = Number.isInteger(o.nh) && o.nh >= 0 && o.nh < 4 ? o.nh : null; g.nc = Number.isInteger(o.nc) ? Math.abs(o.nc) % 1000 : 0; g.i = -1;
    return g;
  }
  function dong(o) { const b = new TextEncoder().encode(JSON.stringify(o)); let s = ''; b.forEach((c) => { s += String.fromCharCode(c); }); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
  function mo(s) { try { const b = atob(s.replace(/-/g, '+').replace(/_/g, '/')); return JSON.parse(new TextDecoder().decode(Uint8Array.from(b, (c) => c.charCodeAt(0)))); } catch { return null; } }
  const goc = (tep) => new URL('../' + tep, NOI).href;
  const linkThiep = (o) => { const { i, ...gon } = o; return goc('xem.html') + '#t=' + dong(gon); };

  const kho = {
    doc(k, macDinh) { try { return JSON.parse(localStorage.getItem('bth.' + k)) ?? macDinh; } catch { return macDinh; } },
    ghi(k, v) { try { localStorage.setItem('bth.' + k, JSON.stringify(v)); return true; } catch { return false; } }
  };
  function taiTep(blob, ten) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = ten; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000); }
  async function chep(s) {
    try { await navigator.clipboard.writeText(s); return true; } catch { const t = document.createElement('textarea'); t.value = s; (document.querySelector('dialog[open]') || document.body).append(t); t.select(); let ok = false; try { ok = document.execCommand('copy'); } catch { /* trình duyệt chặn */ } t.remove(); return ok; }
  }
  window.DL = { DIP, MAU, LOI, XUNG, PHONG_TIEU, PHONG_LOI, MAU_LOC, HIEU_UNG, mau, ghepLoi, muaNay, ngayToi, ngayGan, conNgay, chuConNgay, thiepMoi, sachThiep, dong, mo, goc, linkThiep, kho, taiTep, chep };
})();
