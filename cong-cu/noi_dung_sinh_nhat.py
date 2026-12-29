"""Bài về thiệp sinh nhật (hai mẫu bán nhiều nhất, theo chủ shop 26/12/2026). Được nối vào BAI_KHAC trong tao_trang.py."""
SN = "43437497763"
HINH = lambda t, alt, w, h: f'<img class="anh-rong" src="/images/sinh-nhat/{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
LOI = [
 ("Lời chúc sinh nhật bạn thân", "Bạn thân thì cứ viết như đang nói chuyện. Một câu đùa hai người cùng hiểu quý hơn câu chúc dài. Cần cả tấm viết sẵn thì xem <a href=\"/bai-viet/thiep-sinh-nhat-viet-tay-cho-ban-than/\">16 mẫu thiệp sinh nhật viết tay cho bạn thân</a>.", [
  "Thêm một tuổi, thêm một năm mình được làm bạn với nhau. Sinh nhật vui nhé!",
  "Chúc bà tuổi mới có người thương, chưa có thì vẫn còn tui.",
  "Cảm ơn vì đã nghe tui than thở cả năm. Năm nay tới lượt bà kể, tui nghe.",
  "Tuổi mới đi đâu cũng vui, về nhà vẫn nhớ nhắn tui một tiếng.",
  "Mình già thêm một tuổi, nhưng già cùng nhau thì không sao."]),
 ("Lời chúc sinh nhật hài hước", "Hợp với mẫu “Háp bi new tuổi”. Chỉ nên đùa về chuyện người nhận cũng thấy vui, tránh cân nặng, tuổi tác, chuyện chồng con.", [
  "Háp bi new tuổi! Tuổi mới bớt lo, thêm vui, và nhớ chừa cho mình miếng bánh.",
  "Chúc bạn tuổi mới lương về nhanh hơn, deadline về chậm hơn.",
  "Quà là phụ, bánh kem là chính. Mấy giờ cắt bánh để mình qua?",
  "Tuổi chỉ là con số. Số bánh mình ăn hôm nay cũng vậy.",
  "Chúc bạn ngủ một giấc dậy thấy mình vẫn trẻ, vẫn xinh, và vẫn trễ giờ."]),
 ("Lời chúc sinh nhật người yêu", "Viết về một điều nhỏ người ấy hay làm cho bạn, rồi mới tới lời chúc.", [
  "Sinh nhật vui nhé, người mà em muốn kể mọi chuyện đầu tiên.",
  "Tuổi mới của anh có thêm bánh kem, thêm quà, và vẫn có em.",
  "Cảm ơn em đã luôn chờ anh tan làm. Năm nay để anh chờ em nhiều hơn.",
  "Điều ước hôm nay là của em, còn việc làm cho thành thật để anh lo.",
  "Mong sinh nhật nào mình cũng thổi chung một cây nến."]),
 ("Lời chúc sinh nhật bố mẹ", "Gọi đúng cách gọi trong nhà. Nhắc một việc bố mẹ đã làm cho bạn thì tấm thiệp ấm hơn nhiều.", [
  "Con chúc mẹ tuổi mới khoẻ mạnh, ngủ ngon, bớt lo cho tụi con một chút.",
  "Con chúc bố sinh nhật vui. Cảm ơn bố đã đưa đón con suốt những năm đi học.",
  "Mẹ ơi, năm nay mẹ ngồi chơi nhé, hôm nay con nấu cơm.",
  "Con mong năm nào cũng được ngồi ăn bánh sinh nhật cùng cả nhà.",
  "Con ít nói lời thương, nên con viết ra đây: con thương bố mẹ nhiều."]),
 ("Lời chúc sinh nhật thầy cô", "Giữ lời lễ phép và nhắc một điều bạn học được từ thầy cô.", [
  "Em chúc cô sinh nhật vui vẻ, luôn khoẻ và luôn yêu nghề.",
  "Em kính chúc thầy tuổi mới nhiều sức khoẻ. Em cảm ơn thầy đã kiên nhẫn với em.",
  "Nhờ cô mà em hết sợ môn Toán. Em chúc cô một ngày sinh nhật thật vui.",
  "Lớp mình chúc thầy tuổi mới bình an và có thật nhiều học trò ngoan.",
  "Em chúc cô luôn cười tươi như mỗi sáng cô vào lớp."]),
 ("Lời chúc sinh nhật đồng nghiệp, sếp", "Ngắn, lịch sự, tránh đùa quá đà. Mẫu “Happy Birthday” nền vàng hợp với nhóm này.", [
  "Chúc chị tuổi mới nhiều sức khoẻ, việc thuận, cuối tuần được nghỉ trọn.",
  "Chúc mừng sinh nhật anh. Cảm ơn anh đã luôn hỗ trợ tụi em lúc gấp.",
  "Chúc bạn tuổi mới ăn ngon, ngủ đủ, việc gì khó cũng có người làm cùng.",
  "Cả phòng chúc chị sinh nhật vui. Hôm nay chị được miễn trả lời mail sau 5 giờ.",
  "Chúc sếp tuổi mới dồi dào sức khoẻ và luôn vững tay lái."]),
 ("Lời chúc sinh nhật cho bé, em trai, em gái", "Dùng câu ngắn, chữ to để bé tự đọc được. Hình mèo, thỏ và bánh kem cũng dễ làm bé thích.", [
  "Chúc con tuổi mới cao thêm, khoẻ thêm và cười thật nhiều.",
  "Sinh nhật vui nhé bé ngoan! Hôm nay con được thổi nến đầu tiên.",
  "Chúc em gái tuổi mới học vui, chơi vui, bớt giành đồ của chị.",
  "Chúc em trai tuổi mới đá bóng hay hơn và dậy sớm hơn.",
  "Mỗi tuổi là một cây nến. Cả nhà mong được đếm nến cùng con thật lâu."]),
 ("Lời chúc sinh nhật ngắn gọn bằng tiếng Anh", "Mỗi câu có nghĩa tiếng Việt đi kèm để bạn chọn cho đúng ý.", [
  "Happy birthday! I’m so glad you were born. (Chúc mừng sinh nhật! Thật vui vì có bạn trên đời.)",
  "Another year older, still my favorite person. (Thêm một tuổi, vẫn là người mình quý nhất.)",
  "Wishing you good food, good sleep and good friends. (Chúc bạn ăn ngon, ngủ ngon, có bạn tốt.)",
  "Eat the cake first, worry later. (Ăn bánh trước đã, lo sau.)",
  "May this year be kind to you. (Mong năm nay dịu dàng với bạn.)"]),
]
assert sum(len(x[2]) for x in LOI) == 40 and len({c for x in LOI for c in x[2]}) == 40
BAI_SINH_NHAT = [dict(slug="thiep-sinh-nhat-de-thuong", chum="sinh-nhat", ngay="2026-12-26", img=SN, nut="Cách viết thiệp sinh nhật", nho="images/sinh-nhat/thiep-sinh-nhat-de-thuong-nho.jpg",
  anh=("images/sinh-nhat/thiep-sinh-nhat-de-thuong.jpg", "Hai mẫu thiệp sinh nhật dễ thương: “Háp bi new tuổi” hình mèo nâu, thỏ hồng ôm bánh kem và “Happy Birthday” nền vàng", 1200, 630),
  tt="Cách viết thiệp sinh nhật dễ thương, 40 lời chúc",
  title="Cách viết thiệp sinh nhật dễ thương: 40 lời chúc ngắn gọn, hài hước theo người nhận",
  desc="Cách viết thiệp sinh nhật theo 4 phần và 40 lời chúc ngắn gọn cho bạn thân, người yêu, bố mẹ, thầy cô, đồng nghiệp. Kèm 2 mẫu thiệp dễ thương và giá.",
  lead="Một tấm thiệp sinh nhật dễ thương chỉ cần bốn phần: gọi tên người nhận, nhắc một điều riêng, chúc một điều cụ thể, rồi ký tên và ghi ngày. Dưới đây là 40 lời chúc sinh nhật ngắn gọn để bạn chép vào thiệp, chia theo người nhận, cùng hai mẫu thiệp viết tay đang được đặt nhiều nhất ở Buổi Trưa Hè, giá [[gia:43437497763]].",
  tk=["thiệp sinh nhật dễ thương", "thiệp sinh nhật cute", "thiệp sinh nhật viết tay", "cách viết thiệp sinh nhật", "lời chúc sinh nhật ngắn gọn", "lời chúc sinh nhật bạn thân", "lời chúc sinh nhật hài hước", "mua thiệp sinh nhật ở đâu", "thiệp sinh nhật giá bao nhiêu", "háp bi new tuổi"],
  than=f"""<h2>Chọn nhanh: tặng ai, chọn thiệp nào, viết câu gì?</h2>
<table class="xuong"><thead><tr><th>Tặng ai</th><th>Mẫu thiệp</th><th>Câu ngắn để viết</th></tr></thead><tbody>
<tr><td>Bạn thân</td><td>Háp bi new tuổi</td><td>Thêm một tuổi, thêm một năm làm bạn.</td></tr>
<tr><td>Người yêu</td><td>Háp bi new tuổi</td><td>Tuổi mới vẫn có em bên cạnh.</td></tr>
<tr><td>Đồng nghiệp, sếp</td><td>Happy Birthday</td><td>Chúc chị tuổi mới khoẻ, việc thuận.</td></tr>
<tr><td>Bố mẹ, thầy cô</td><td>Happy Birthday</td><td>Con chúc mẹ khoẻ mạnh, ngủ ngon.</td></tr>
<tr><td>Bé, em út</td><td>Mẫu nào cũng hợp</td><td>Hôm nay con được thổi nến đầu tiên.</td></tr></tbody></table>
<h2>Hai mẫu thiệp sinh nhật cute, dễ thương được đặt nhiều nhất</h2>
<p>Đây là hai mẫu có nhiều đơn nhất của shop tính tới cuối tháng 12/2026. Cả hai là postcard để viết tay, trên thiệp in tên Meow trenmay.</p>
<h3>Thiệp “Háp bi new tuổi”: hợp với bạn thân thích đùa</h3>
{HINH("thiep-hap-bi-new-tuoi", "Thiệp sinh nhật Háp bi new tuổi: mèo nâu và thỏ hồng đội mũ tiệc ôm bánh kem dâu, nền tím nhạt có hoa giấy", 1000, 640)}
<p>Mèo nâu và thỏ hồng đội mũ tiệc, cùng ôm chiếc bánh kem có ba trái dâu biết cười. “Háp bi” là cách đọc vui của “happy”, ghép với “new tuổi” thành lời chúc tuổi mới vui vẻ. Câu này giọng đùa, nên hợp với người đã thân.</p>
<h3>Thiệp “Happy Birthday”: ai cũng tặng được</h3>
{HINH("thiep-happy-birthday", "Thiệp sinh nhật Happy Birthday nền vàng: bánh kem biết cười, chú chó thổi kèn và mèo nâu liếm mép", 1000, 668)}
<p>Chiếc bánh kem biết cười, bên trên có chú chó thổi kèn, bên dưới là mèo nâu đang liếm mép. Chữ Happy Birthday to, rõ, nền vàng tươi. Mẫu này không có câu đùa nên tặng đồng nghiệp hay người mới quen đều ổn.</p>
<p><a class="btn" href="https://shopee.vn/product/294236542/{SN}" target="_blank" rel="noopener">Xem hai mẫu trên Shopee</a></p>
<p>Xem thêm giá và cách chọn mẫu ở trang [[sp:{SN}|thiệp sinh nhật dễ thương để viết tay]].</p>
<h2>Cách viết thiệp sinh nhật theo 4 phần</h2>
{HINH("bo-cuc-viet-thiep", "Cách viết thiệp sinh nhật theo bốn phần: gọi tên, nhắc một điều riêng, chúc một điều cụ thể, ký tên và ghi ngày", 1200, 800)}
<ol><li><b>Gọi tên:</b> dùng cách gọi hằng ngày, như “Gửi Lan” hoặc “Mẹ yêu của con”.</li>
<li><b>Nhắc một điều riêng:</b> một chuyến đi, một lần được giúp, một câu đùa chỉ hai người biết.</li>
<li><b>Chúc một điều cụ thể:</b> “chúc bà đi Đà Lạt được một chuyến” dễ nhớ hơn “vạn sự như ý”.</li>
<li><b>Ký tên, ghi ngày:</b> vài năm sau đọc lại vẫn biết là của ai, năm nào.</li></ol>
<p>Ba đến năm câu là vừa cho một tấm postcard. Bạn nên viết nháp ra giấy trước, và thử bút ở một góc nhỏ để tránh lem mực.</p>
{"".join(f"<h2>{t}</h2><p>{m}</p><ul>{''.join(f'<li>{c}</li>' for c in ds)}</ul>" for t, m, ds in LOI)}
<h2>Mua thiệp sinh nhật ở đâu, giá bao nhiêu?</h2>
<p>Bạn mua thiệp sinh nhật giấy ở nhà sách, tiệm văn phòng phẩm hoặc đặt trên mạng. Ở Buổi Trưa Hè, [[sp:{SN}|thiệp sinh nhật viết tay]] giá <b>[[gia:{SN}]]</b>, ghi nhận trên Shopee ngày [[ngay]], chưa gồm phí giao hàng.</p>
<ol><li>Mở <a href="https://shopee.vn/product/294236542/{SN}" target="_blank" rel="noopener">trang thiệp sinh nhật trên Shopee</a>.</li><li>Chọn mẫu ở phần phân loại, chọn số lượng.</li><li>Xem ngày giao dự kiến trước khi thanh toán, để thiệp tới kịp sinh nhật.</li></ol>
<p>Muốn trao thiệp kín đáo hơn, bạn có thể mua thêm [[sp:52423270379|bao thư trắng A6]] giá [[gia:52423270379]]. Bao có kích thước 16x11cm, bạn hỏi shop cỡ thiệp trước khi đặt chung.</p>
<h2>Không kịp mua thiệp thì làm sao?</h2>
<p>Sinh nhật là hôm nay thì bạn <a href="/thiet-ke-thiep/sinh-nhat/">làm thiệp sinh nhật online miễn phí</a>: chọn mẫu, ghi tên người nhận, thêm lời chúc ở trên rồi gửi qua Zalo hoặc Messenger. Thiệp giấy có thể gửi sau, kèm món quà nhỏ. Xem thêm <a href="/bai-viet/qua-tang-duoi-30k/">8 món quà tặng dưới 30.000₫</a>.</p>""",
  faq=[("Viết gì trong thiệp sinh nhật cho ngắn gọn?", "Viết ba câu: gọi tên người nhận, nhắc một điều riêng giữa hai người và chúc một điều cụ thể. Ví dụ: “Gửi Lan, thêm một tuổi là thêm một năm mình được làm bạn. Chúc bà tuổi mới ngủ đủ và đi chơi nhiều hơn!”"),
   ("“Háp bi new tuổi” nghĩa là gì?", "Đây là cách nói vui, ghép “háp bi” (đọc theo chữ happy) với “new tuổi” (tuổi mới). Cả câu nghĩa là chúc bạn tuổi mới vui vẻ, thường dùng với bạn bè thân."),
   ("Thiệp sinh nhật dễ thương giá bao nhiêu?", f"Thiệp sinh nhật viết tay của Buổi Trưa Hè giá [[gia:{SN}]], ghi nhận trên Shopee ngày [[ngay]]. Giá và khuyến mại mới nhất xem trên Shopee."),
   ("Mua thiệp sinh nhật dễ thương ở đâu?", f"Bạn đặt tại gian hàng Buổi Trưa Hè trên Shopee. Hai mẫu được đặt nhiều là “Háp bi new tuổi” và “Happy Birthday”, xem tại trang [[sp:{SN}|thiệp sinh nhật]]."),
   ("Tặng thiệp sinh nhật cho sếp nên viết gì?", "Viết ngắn và lịch sự: chúc sức khoẻ, cảm ơn một việc sếp đã hỗ trợ, rồi ký tên. Tránh đùa về tuổi tác hoặc lương thưởng."),
   ("Nên viết thiệp sinh nhật bằng bút gì?", "Dùng bút mực mau khô và thử ở một góc nhỏ trước. Viết xong để khô hẳn rồi mới cho thiệp vào bao."),
  ])]
