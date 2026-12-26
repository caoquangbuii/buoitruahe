"""Bài về thiệp Valentine, dẫn về thiệp tình yêu của shop. Được nối vào BAI_KHAC trong tao_trang.py.
Ngày: 14/2/2027 là Chủ nhật, mùng 9 tháng Giêng (mùng Một là thứ Bảy 6/2/2027)."""
from bo_bookmark import BO_TY
TY = "40137522044"
MUA = f"https://shopee.vn/product/294236542/{TY}"
HINH = lambda t, alt, w, h: f'<img class="anh-rong" src="/images/valentine/{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
MAU = [
 ("mai-ben-nhau", 370, "“Đưa tay đây nào, mãi bên nhau bạn nhớ”: hợp tặng crush", "Cô bé quàng khăn ôm chú mèo, phía sau là những trái tim biết cười. Câu chữ gọi “bạn” nên nhẹ nhàng, chưa chính thức quen nhau vẫn tặng được.", "Mình không giỏi nói, nên viết ra đây: mình thích bạn."),
 ("da-co-duoc-toi", 395, "“Chúc mừng bạn đã có được tôi”: hợp người yêu thích đùa", "Chú chó lái chiếc xe hồng, chở một chú mèo trắng được gói quà, thắt nơ vàng. Đây là câu đùa, nên dành cho hai người đã là một đôi.", "Quà này không đổi trả, bảo hành trọn đời nha."),
 ("mai-det-tini", 388, "“Mai đẹt tini”: hợp kỷ niệm ngày yêu nhau", "Chó và mèo mặc đồ đẹp, cầm hoa, đứng cạnh bó hoa lớn. “Mai đẹt tini” là cách đọc vui của “my destiny”, nghĩa là định mệnh của tôi.", "Đi một vòng rồi vẫn là em. Cảm ơn vì đã ở lại."),
 ("giay-chung-nhan-tinh-yeu", 394, "“Giấy chứng nhận tình yêu”: có chỗ điền tên", "Thiệp in như một tấm giấy khen, có dòng trống để viết tên người nhận. Lời in sẵn xưng “em”, gọi “anh”, nên hợp nhất khi bạn nữ tặng bạn trai.", "Giấy này có giá trị từ hôm nay, gia hạn mỗi năm vào 14/2."),
]
LOI = [
 ("Lời chúc Valentine cho người yêu, ngắn gọn", "Năm câu này ai tặng ai cũng dùng được, chỉ cần đổi cách xưng hô.", [
  "Valentine vui nhé, người mình muốn gặp nhất mỗi ngày.",
  "Cảm ơn vì đã chọn ở cạnh nhau, cả những ngày bình thường nhất.",
  "Hôm nay là 14/2, nhưng mình thương bạn cả những ngày còn lại.",
  "Không cần quà to đâu, có người ngồi ăn tối cùng là đủ rồi.",
  "Mong năm sau, ngày này, mình lại viết thiệp cho đúng một người."]),
 ("Lời chúc Valentine cho bạn gái", "Khen một điều cụ thể thì cô ấy nhớ lâu hơn là khen chung chung.", [
  "Anh thích nhất lúc em kể chuyện mà quên cả ăn. Valentine vui nhé em.",
  "Có em, đường về nhà của anh lúc nào cũng thấy gần.",
  "Hoa này rồi sẽ tàn, còn tấm thiệp này em giữ giúp anh nhé.",
  "Cảm ơn em đã kiên nhẫn với một người hay quên như anh.",
  "Chúc em Valentine thật vui. Tối nay em chọn quán, anh không cãi."]),
 ("Lời chúc Valentine cho bạn trai", "Nhiều bạn trai ít khi được nghe lời cảm ơn. Viết thẳng ra là đã đủ dễ thương.", [
  "Cảm ơn anh đã luôn chở em về tận cửa. Valentine vui nha anh.",
  "Anh không cần giỏi mọi thứ đâu, ở cạnh em là được rồi.",
  "Em ít nói lời ngọt, nên hôm nay em viết: em thương anh.",
  "Chúc anh Valentine vui, việc bớt mệt, tối ngủ ngon.",
  "Áo ấm em nhắc anh mặc, còn trái tim anh để em giữ."]),
 ("Lời chúc Valentine cho crush, lời tỏ tình viết thiệp", "Viết nhẹ, đừng ép người ta trả lời ngay. Một câu mời đi chơi dễ nhận hơn một lời hứa lớn.", [
  "Mình không giỏi nói, nên viết ra đây: mình thích bạn.",
  "Hôm nay ai cũng tặng quà, mình chỉ muốn tặng bạn một lời mời đi cà phê.",
  "Bạn không cần trả lời liền đâu. Mình chỉ muốn bạn biết có người để ý bạn.",
  "Từ ngày biết bạn, mình tự nhiên chăm đi học hơn hẳn.",
  "Nếu 14/2 này bạn rảnh, mình cũng rảnh."]),
 ("Lời chúc Valentine cho vợ, cho chồng", "Cưới lâu rồi, câu hay nhất thường là câu nhắc chuyện trong nhà.", [
  "Hôm nay để anh nấu cơm, em chỉ việc ngồi chê thôi.",
  "Cảm ơn vợ vì bữa cơm, ngọn đèn và cả những lần nhắc anh đi ngủ sớm.",
  "Chồng ơi, bao nhiêu năm rồi em vẫn thích đi chợ cùng anh.",
  "Mình cưới nhau rồi, nhưng 14/2 vẫn phải hẹn hò đó nha.",
  "Nhà mình không có gì to tát, có nhau mỗi tối là em thấy đủ."]),
 ("Lời chúc Valentine hài hước", "Chỉ dùng khi hai người đã quen kiểu đùa của nhau.", [
  "Chúc mừng bạn đã có được tôi. Hàng hiếm, xin giữ gìn cẩn thận.",
  "Yêu em tốn trà sữa thật, nhưng anh thấy vẫn lời.",
  "14/2 này mình yêu nhau tiết kiệm: một ly nước, hai ống hút.",
  "Anh là wifi của em: xa một chút là em thấy yếu liền.",
  "Tặng thiệp trước, còn quà thì mình đang giao, chậm mấy năm."]),
 ("Lời chúc Valentine cho người yêu ở xa", "Gửi thiệp trước vài ngày, hoặc chụp ảnh tấm thiệp đã viết để người ấy xem trước.", [
  "Năm nay mình ăn tối qua màn hình, năm sau mình ngồi cùng bàn nhé.",
  "Cách nhau mấy trăm cây số, nhưng tin nhắn đầu ngày vẫn là của em.",
  "Tấm thiệp này đi trước, anh sẽ tới sau.",
  "Nhớ em thì anh nhìn đồng hồ, tính xem em đã ăn cơm chưa.",
  "Xa một chút để lần gặp tới ôm lâu hơn một chút."]),
 ("Lời chúc Valentine bằng tiếng Anh ngắn gọn", "Mỗi câu có nghĩa tiếng Việt đi kèm.", [
  "Happy Valentine’s Day to my favorite person. (Valentine vui vẻ, người mình quý nhất.)",
  "You make ordinary days feel special. (Có bạn, ngày thường cũng thành đặc biệt.)",
  "I choose you, today and every day. (Mình chọn bạn, hôm nay và mọi ngày.)",
  "Miles apart, still close to my heart. (Xa về đường đi, gần trong lòng.)",
  "Will you be my Valentine? (Bạn làm người yêu của mình ngày Valentine nhé?)"]),
]
assert sum(len(x[2]) for x in LOI) == 40 and len({c for x in LOI for c in x[2]}) == 40
BAI_VALENTINE = [dict(slug="thiep-valentine-viet-gi", ngay="2026-12-26", img=TY, nut="Thiệp Valentine viết gì", nho="images/valentine/thiep-valentine-2027-nho.jpg",
  anh=("images/valentine/thiep-valentine-2027.jpg", "Hai mẫu thiệp Valentine hình hoạt hình: cô bé ôm mèo “Mãi bên nhau bạn nhớ” và chó mèo cầm hoa “Mai đẹt tini”", 1200, 630),
  tt="Thiệp Valentine viết gì? 40 lời chúc 14/2/2027",
  title="Thiệp Valentine viết gì? 40 lời chúc Valentine 2027 ngắn gọn cho người yêu, crush, vợ chồng",
  desc="40 lời chúc Valentine 2027 ngắn gọn để viết thiệp cho người yêu, crush, vợ chồng, người ở xa. Valentine 2027 là Chủ nhật 14/2, mùng 9 Tết. Kèm 12 mẫu thiệp.",
  lead="Thiệp Valentine nên viết ba câu: gọi tên người nhận bằng cách gọi riêng của hai người, nhắc một kỷ niệm hoặc một thói quen nhỏ, rồi nói thẳng điều bạn muốn nói. Dưới đây là 40 lời chúc Valentine ngắn gọn chia theo người nhận và 12 mẫu thiệp tình yêu, giá [[gia:40137522044]] mỗi thiệp. Valentine 2027 rơi vào Chủ nhật 14/2, nhằm mùng 9 tháng Giêng.",
  tk=["thiệp valentine", "thiệp valentine viết gì", "lời chúc valentine ngắn gọn", "lời chúc valentine cho người yêu", "lời chúc valentine cho crush", "lời chúc valentine hài hước", "lời chúc valentine tiếng anh", "cách viết thiệp valentine", "thiệp tỏ tình", "thiệp tặng người yêu", "valentine 2027 là ngày nào"],
  than=f"""<h2>Chọn nhanh: tặng ai, chọn thiệp nào, viết câu gì?</h2>
<table class="xuong"><thead><tr><th>Tặng ai</th><th>Mẫu thiệp</th><th>Câu ngắn để viết</th></tr></thead><tbody>
<tr><td>Crush, chưa chính thức</td><td>Mãi bên nhau bạn nhớ</td><td>Mình thích bạn, nên viết ra đây.</td></tr>
<tr><td>Người yêu thích đùa</td><td>Chúc mừng bạn đã có được tôi</td><td>Hàng hiếm, xin giữ gìn cẩn thận.</td></tr>
<tr><td>Yêu lâu, vợ chồng</td><td>Mai đẹt tini</td><td>Cảm ơn vì đã ở lại.</td></tr>
<tr><td>Bạn trai</td><td>Giấy chứng nhận tình yêu</td><td>Gia hạn mỗi năm vào 14/2.</td></tr></tbody></table>
<h2>Valentine 2027 là ngày nào, thứ mấy, mùng mấy Tết?</h2>
{HINH("lich-valentine-2027", "Lịch tháng 2 năm 2027: Valentine là Chủ nhật 14/2, nhằm mùng 9 tháng Giêng năm Đinh Mùi", 1200, 800)}
<p>Valentine 2027 là <b>Chủ nhật, ngày 14/2/2027</b>, nhằm <b>mùng 9 tháng Giêng</b> năm Đinh Mùi. Mùng Một Tết là thứ Bảy 6/2, nên 14/2 chỉ cách Tết 8 ngày.</p>
<table class="xuong"><thead><tr><th>Ngày</th><th>Năm 2027</th><th>Ý nghĩa thường gặp</th></tr></thead><tbody>
<tr><td>Valentine đỏ</td><td>Chủ nhật 14/2</td><td>Tặng quà, thiệp cho người thương</td></tr>
<tr><td>Valentine trắng</td><td>Chủ nhật 14/3</td><td>Người được tặng ngày 14/2 tặng lại</td></tr>
<tr><td>Valentine đen</td><td>Thứ Tư 14/4</td><td>Ngày vui của người độc thân</td></tr></tbody></table>
<p>Vì sát Tết, giao hàng những ngày này dễ chậm hơn thường lệ. Buổi Trưa Hè <b>phục vụ xuyên Tết</b> nên ngày Tết bạn vẫn đặt được, nhưng đặt càng sớm càng chắc kịp. Nhớ xem ngày giao dự kiến trên Shopee trước khi thanh toán.</p>
<h2>Bốn mẫu thiệp Valentine viết tay dễ thương</h2>
{HINH("bon-mau-thiep-tinh-yeu", "Bốn mẫu thiệp tình yêu viết tay: Mãi bên nhau bạn nhớ, Chúc mừng bạn đã có được tôi, Mai đẹt tini và Giấy chứng nhận tình yêu", 1000, 684)}
<p>Đây là postcard hình hoạt hình để viết tay, trên thiệp in tên Meow trenmay, giá <b>[[gia:{TY}]]</b> ghi nhận trên Shopee ngày [[ngay]].</p>
{"".join(f'<h3>{t}</h3><div class="the-bai"><img src="/images/valentine/{m}.jpg" alt="Thiệp Valentine {t.split(":")[0]}" width="600" height="{h}" loading="lazy"><div><p>{mo}</p><p><b>Viết kèm:</b> {v}</p></div></div>' for m, h, t, mo, v in MAU)}
<p><a class="btn" href="{MUA}" target="_blank" rel="noopener">Xem thiệp tình yêu trên Shopee</a></p>
<p>Xem thêm giá và cách chọn ở trang [[sp:{TY}|thiệp tình yêu tặng người yêu, tặng crush]].</p>
<h2>8 mẫu thiệp Valentine do Buổi Trưa Hè tự thiết kế</h2>
<p>Muốn một mẫu lạ hơn, bạn xem bộ thiệp shop tự vẽ từ chuyện yêu đương đời thường. Bộ này đặt trước qua tin nhắn fanpage, giá [[gia:{TY}]] mỗi thiệp.</p>
<div class="bo-bm ngang">{"".join(f'<a href="{BO_TY["u"]}#{m}"><img src="/{BO_TY["ab"]}{m}.jpg" alt="Thiệp Valentine {t}, thiết kế của Buổi Trưa Hè" width="1000" height="709" loading="lazy"><b>{t}</b></a>' for m, t, *_ in BO_TY["mau"])}</div>
<ul>{"".join(f"<li><b>{t}:</b> {hop[0].lower() + hop[1:]}</li>" for _, t, _, hop in BO_TY["mau"])}</ul>
<p><a class="btn" href="{BO_TY["u"]}">Chọn mẫu và đặt trước</a></p>
<h2>Tặng kèm: phiếu quà và đơn xin làm người yêu</h2>
<p>Ngại viết dài thì bạn tặng thứ có sẵn chữ, chỉ cần điền tên. <a href="/danh-muc/phieu-qua/">Phiếu quà</a> có 8 mẫu như “Miễn giận”, “Chở đi ăn”, “Ôm thật lâu”, giá 12.000₫ mỗi phiếu, bộ 8 phiếu 75.000₫. <a href="/danh-muc/thiep-giay-to-vui/#don-xin-lam-nguoi-yeu">Đơn xin làm người yêu</a> giá 22.000₫, hợp để tỏ tình với crush.</p>
<h2>Cách viết thiệp Valentine trong 4 bước</h2>
<ol><li><b>Gọi tên riêng:</b> dùng cách gọi chỉ hai người dùng với nhau.</li>
<li><b>Nhắc một chuyện nhỏ:</b> lần đầu đi ăn, một cơn mưa, một câu người ấy hay nói.</li>
<li><b>Nói thẳng một câu:</b> cảm ơn, xin lỗi, hoặc “mình thương bạn”. Một câu là đủ.</li>
<li><b>Hẹn một việc sắp tới:</b> đi ăn, đi xem phim, về thăm nhà. Rồi ký tên và ghi ngày.</li></ol>
<p>Ví dụ: “Gửi Bống, hôm mưa kẹt ở trạm xe buýt là hôm anh biết mình thích em. Cảm ơn em đã chờ cùng. Chủ nhật này mình quay lại đó ăn bánh tráng nhé. Tí, 14/2/2027.”</p>
{"".join(f"<h2>{t}</h2><p>{m}</p><ul>{''.join(f'<li>{c}</li>' for c in ds)}</ul>" for t, m, ds in LOI)}
<h2>Mua thiệp Valentine ở đâu, không kịp mua thì sao?</h2>
<p>Bạn đặt [[sp:{TY}|thiệp tình yêu viết tay]] trên gian hàng Shopee của Buổi Trưa Hè: chọn mẫu ở phần phân loại, chọn số lượng rồi thanh toán.</p>
<p>Nếu không kịp, hoặc người ấy ở xa, bạn <a href="/thiet-ke-thiep/valentine/">làm thiệp Valentine online miễn phí</a>: ghi tên người nhận, chép một lời chúc ở trên, thêm nhạc rồi gửi qua Zalo hoặc Messenger. Muốn tặng kèm món nhỏ, bạn xem <a href="/bai-viet/qua-tang-duoi-30k/">8 món quà dưới 30.000₫</a>.</p>""",
  faq=[("Valentine 2027 là ngày nào, thứ mấy?", "Valentine 2027 là Chủ nhật, ngày 14/2/2027, nhằm mùng 9 tháng Giêng năm Đinh Mùi, sau mùng Một Tết 8 ngày."),
   ("Thiệp Valentine viết gì cho ngắn gọn?", "Viết ba câu: gọi tên, nhắc một chuyện nhỏ của hai người và một lời nói thẳng. Ví dụ: “Cảm ơn vì đã chọn ở cạnh nhau, cả những ngày bình thường nhất.”"),
   ("Viết thiệp Valentine cho crush thế nào để không bị ngại?", "Viết nhẹ và không ép trả lời. Ví dụ: “Mình không giỏi nói, nên viết ra đây: mình thích bạn.” Bạn có thể kèm một lời mời đi cà phê."),
   ("“Mai đẹt tini” nghĩa là gì?", "Đây là cách đọc vui của cụm tiếng Anh “my destiny”, nghĩa là định mệnh của tôi. Câu này hợp với hai người đã yêu nhau."),
   ("Thiệp Valentine giá bao nhiêu, mua ở đâu?", f"Thiệp tình yêu viết tay của Buổi Trưa Hè giá [[gia:{TY}]], ghi nhận ngày [[ngay]], đặt trên Shopee. Xem mẫu tại trang [[sp:{TY}|thiệp tình yêu]]."),
   ("Có thiệp Valentine online miễn phí không?", 'Có. Bạn <a href="/thiet-ke-thiep/valentine/">làm thiệp Valentine online</a> trên trang, ghi tên người nhận rồi gửi bằng link hoặc ảnh, không cần đăng nhập.'),
  ])]
