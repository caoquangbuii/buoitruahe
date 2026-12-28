"""Bài lời động viên, dùng ảnh chụp thật chủ shop gửi trong Drive "Thiệp các loại" (28/12/2026). Nối vào BAI_KHAC trong tao_trang.py.
Ảnh gốc và cách cắt: ../anh-drive-thiep (goc, jpg, cat.ps1)."""
DL, THE, KH = "49973297873", "58023336755", "51923217267"
A = "images/dong-vien/"
HINH = lambda t, alt: f'<img class="anh-rong" src="/{A}{t}.jpg" alt="{alt}" width="1000" height="667" loading="lazy">'
UL = lambda ds: "<ul>" + "".join(f"<li>{x}</li>" for x in ds) + "</ul>"
LOI = [
 ("Khi bạn đang mệt mỏi", "Đừng bắt người mệt phải mạnh mẽ. Cho họ được nghỉ trước đã.", [
  "Hôm nay bạn làm vậy là đủ rồi. Nghỉ đi.",
  "Không cần ổn liền đâu, từ từ cũng được.",
  "Mệt thì dựa vô tui một chút, tui ngồi đây.",
  "Ăn gì chưa? Ăn trước, buồn tính sau.",
  "Việc còn lại để mai, mai có bạn của ngày mai lo.",
  "Bạn không lười, bạn đang hết pin thôi.",
  "Tắt điện thoại, ngủ một giấc, tui canh thế giới giùm cho.",
  "Bạn không cần trả lời tin này. Biết có người thương là được."]),
 ("Khi bạn thi trượt, điểm thấp", "Đừng nói “có gì đâu mà buồn”. Với bạn ấy, chuyện này lớn.", [
  "Một bài thi đo được một buổi sáng, không đo được cả con người bạn.",
  "Tui thấy bạn học tới khuya. Cái đó không ai trừ điểm được.",
  "Buồn hết hôm nay đi, mai mình coi lại chỗ sai.",
  "Đường này kẹt thì mình đi vòng, có xa hơn chút thôi.",
  "Lần sau tui ngồi học chung với bạn.",
  "Điểm thấp chứ bạn đâu có thấp.",
  "Bạn đã dám thi, vậy là hơn cái hôm bạn định bỏ rồi."]),
 ("Khi bạn áp lực công việc, muốn nghỉ việc", "Nghe hết chuyện rồi hãy khuyên. Nhiều khi họ chỉ cần có người nghe.", [
  "Sếp giao việc, chứ sếp đâu có giao luôn sức khỏe của bạn.",
  "Bạn làm tốt hơn bạn nghĩ. Tui thấy mà.",
  "Hôm nay về sớm một bữa, công ty vẫn còn đó.",
  "Nghỉ việc không phải thua, chỉ là đổi đường.",
  "Kể tui nghe đi, tui hứa không khuyên câu nào.",
  "Việc khó rồi cũng xong, bạn đừng xong trước nó.",
  "Cuối tuần này mình đi đâu đó không có wifi nha."]),
 ("Khi bạn chia tay, thất tình", "Tránh nói xấu người cũ. Lỡ họ quay lại thì bạn khó xử.", [
  "Khóc đi, tui đem khăn giấy tới.",
  "Bạn thương thật lòng, chỗ đó không có gì sai.",
  "Hôm nay chưa quên được thì mai quên tiếp.",
  "Chỗ trống bên cạnh, tui ngồi tạm cho đỡ lạnh.",
  "Bạn vẫn dễ thương y như hồi chưa quen người ta.",
  "Đừng nhắn cho người ta nữa, nhắn cho tui nè."]),
 ("Khi bạn bắt đầu lại, vào chỗ mới", "Hợp để viết thiệp tặng người đổi trường, đổi việc, dọn đi nơi khác.", [
  "Chỗ mới lạ vài hôm thôi, rồi họ cũng mê bạn.",
  "Đi chậm cũng tới, miễn đừng quay đầu.",
  "Bạn mang theo hết những điều hay ho của chỗ cũ rồi.",
  "Ngày đầu run là bình thường, ai cũng run mà giấu.",
  "Có gì vui nhớ kể, có gì buồn kể trước.",
  "Tui không đi cùng được, nên gửi tấm thiệp đi thay.",
  "Bắt đầu lại không phải về số không, bạn có cả một ba lô kinh nghiệm."]),
 ("Khi bạn ốm, nhà bạn có chuyện buồn", "Viết ngắn. Nói việc cụ thể bạn sẽ làm giúp, tốt hơn câu “cần gì cứ gọi”.", [
  "Tối nay tui đem cháo qua, bạn chỉ cần mở cửa.",
  "Tui không biết nói gì cho đúng, nhưng tui ở đây.",
  "Bài vở mấy hôm nay tui chép giùm rồi.",
  "Cứ lo cho nhà trước, chuyện ở lớp để tui.",
  "Uống thuốc, ngủ, uống thuốc. Thời khóa biểu đẹp vậy đó.",
  "Khi nào muốn kể thì kể, không kể cũng không sao."]),
 ("Lời động viên chính mình", "Viết ra giấy, dán ở nơi sáng nào bạn cũng thấy.", [
  "Mình đang cố, và mình thấy điều đó.",
  "Hôm nay chỉ cần hơn không làm gì một chút.",
  "Mình được phép nghỉ mà không cần xin lỗi ai.",
  "Người ta nhanh kệ người ta, mình có đường của mình.",
  "Ngày dở cũng chỉ có hai mươi bốn tiếng.",
  "Mai dậy, rửa mặt, làm một việc nhỏ. Vậy là bắt đầu.",
  "Cảm ơn mình vì chưa bỏ cuộc.",
  "Mình từng qua những ngày khó hơn hôm nay.",
  "Đủ rồi thì dừng, dừng rồi thì đi tiếp."]),
]
assert sum(len(x[2]) for x in LOI) == 50 and len({c for x in LOI for c in x[2]}) == 50
MUC = "".join(f"<h3>{t}</h3><p>{m}</p>{UL(c)}" for t, m, c in LOI)
BAI_DONG_VIEN = [dict(slug="loi-dong-vien-ban-be", img=DL, nut="Lời động viên bạn bè", chum="thu-postcard", ngay="2026-12-28", nho=f"{A}loi-dong-vien-ban-be-nho.jpg",
  anh=(f"{A}loi-dong-vien-ban-be.jpg", "Hai tấm thiệp động lực của Buổi Trưa Hè: rừng cây và vườn hoa đêm, kèm chữ Lời động viên bạn bè", 1200, 630),
  tt="50 lời động viên bạn bè ngắn gọn, chân thành",
  title="50 lời động viên bạn bè ngắn gọn khi mệt mỏi, thi trượt, áp lực, chia tay",
  desc="50 lời động viên bạn bè ngắn gọn, chân thành khi bạn mệt mỏi, thi trượt, áp lực công việc, chia tay. Kèm cách viết thiệp động viên và câu nên tránh.",
  lead="Một lời động viên bạn bè hay thường có ba phần: gọi đúng cảm xúc của bạn, nhìn nhận điều bạn đã cố gắng, rồi nói một việc cụ thể bạn sẽ làm cùng. Ví dụ: “Tui biết bạn mệt. Bạn đã cố nhiều rồi. Tối nay tui đem đồ ăn qua nha.” Dưới đây là 50 câu ngắn để bạn chép vào tin nhắn hoặc viết lên thiệp.",
  tk=["lời động viên bạn bè", "lời động viên bạn thân", "câu nói động viên bạn bè", "lời động viên khi mệt mỏi", "lời an ủi bạn thi trượt", "lời động viên trong công việc", "lời động viên bản thân", "thiệp động viên", "thiệp động lực"],
  than=f"""<h2>Chọn nhanh: bạn đang gặp chuyện gì, nói câu nào?</h2>
<table class="xuong"><thead><tr><th>Bạn đang</th><th>Câu nên nói</th><th>Câu nên tránh</th></tr></thead><tbody>
<tr><td><b>Mệt mỏi</b></td><td>Hôm nay bạn làm vậy là đủ rồi.</td><td>Ai mà chẳng mệt.</td></tr>
<tr><td><b>Thi trượt</b></td><td>Tui thấy bạn đã học tới khuya.</td><td>Có gì đâu mà buồn.</td></tr>
<tr><td><b>Áp lực công việc</b></td><td>Kể tui nghe đi, tui không khuyên đâu.</td><td>Chỗ khác còn khổ hơn.</td></tr>
<tr><td><b>Chia tay</b></td><td>Khóc đi, tui ngồi đây.</td><td>Tui nói rồi mà không nghe.</td></tr>
<tr><td><b>Tới chỗ mới</b></td><td>Lạ vài hôm thôi, rồi quen.</td><td>Coi chừng không hợp đâu.</td></tr></tbody></table>
<h2>50 lời động viên bạn bè theo từng lúc</h2>
<p>Các câu do Buổi Trưa Hè tự viết. Bạn đổi “tui, bạn” thành cách hai đứa vẫn gọi nhau cho tự nhiên.</p>
{MUC}
<h2>Bốn tấm thiệp động viên có sẵn câu chữ</h2>
<p>Ảnh dưới đây là ảnh chụp thật bốn mẫu [[sp:{DL}|thiệp động lực]] của shop. Mỗi tấm in sẵn một câu, bạn chỉ cần viết thêm vài dòng.</p>
<h3>Rừng cây: cho bạn đang mất niềm tin</h3>
{HINH("rung-cay", "Thiệp động viên hình chó và mèo nằm giữa rừng cây, có câu Nếu niềm tin là một chiếc lá thì tui chúc bạn có cả một rừng cây")}
<p>Câu in sẵn: “Nếu niềm tin là một chiếc lá thì tui chúc bạn có cả một rừng cây.” Viết thêm: “Hôm nào hết lá thì qua tui lấy.”</p>
<h3>Bước chân: cho bạn thấy mình chậm hơn người khác</h3>
{HINH("buoc-chan", "Thiệp động viên hình đôi tất trắng bước trên cỏ hoa, có câu Chậm một chút cũng không sao miễn là không dừng lại")}
<p>Câu in sẵn: “Chậm một chút cũng không sao miễn là không dừng lại.” Viết thêm: “Đi mỏi thì ngồi nghỉ, tui đợi.”</p>
<h3>Chuyến xe: cho bạn vừa qua một ngày dài</h3>
{HINH("chuyen-xe", "Thiệp động viên hình chó và mèo ngồi xe hồng, có câu Dù hôm nay có mệt đến đâu, mặt trời vẫn sẽ mọc vào ngày mai")}
<p>Câu in sẵn: “Dù hôm nay có mệt đến đâu, mặt trời vẫn sẽ mọc vào ngày mai.” Viết thêm: “Mai tui chở đi ăn sáng.”</p>
<h3>Vườn hoa đêm: cho bạn đang theo đuổi ước mơ</h3>
{HINH("vuon-hoa-dem", "Thiệp động viên hình cô bé và chó vàng dưới bông hoa tím, có câu Dáng vẻ nỗ lực vì ước mơ chính là dáng vẻ rực rỡ nhất")}
<p>Câu in sẵn: “Dáng vẻ nỗ lực vì ước mơ chính là dáng vẻ rực rỡ nhất.” Viết thêm: “Tui là người hâm mộ đầu tiên của bạn.”</p>
<p>Giá [[gia:{DL}]] trên Shopee, ghi nhận ngày [[ngay]]. Mẫu còn hàng xem ở phần phân loại.</p>
<h2>Cách viết một tấm thiệp động viên trong 4 dòng</h2>
<ol><li><b>Gọi tên bạn</b> theo cách hai đứa hay gọi.</li>
<li><b>Nói bạn thấy gì:</b> “Tui biết tuần này bạn mệt.”</li>
<li><b>Nhắc một điều bạn ấy đã làm được,</b> càng cụ thể càng tốt.</li>
<li><b>Hẹn một việc nhỏ:</b> ly nước, bữa ăn, buổi đi bộ.</li></ol>
<blockquote>Bé Na ơi,<br>Tui biết tuần này bạn mệt.<br>Vậy mà bạn vẫn làm xong bài thuyết trình, còn chỉ bài cho tui nữa.<br>Thứ Bảy này nghỉ học nhóm, đi ăn kem nha.<br>Thương, Mít</blockquote>
<h2>Năm điều nên tránh khi động viên</h2>
{UL(["<b>So sánh:</b> “người khác còn khổ hơn” làm bạn thấy mình không được phép buồn.", "<b>Khuyên quá sớm:</b> hãy hỏi “bạn muốn tui nghe hay muốn tui góp ý?”", "<b>Hối thúc:</b> “vui lên đi” không làm ai vui hơn.", "<b>Kể chuyện của mình:</b> một câu thì được, cả buổi thì thôi.", "<b>Hứa rồi quên:</b> hẹn việc nhỏ mà bạn chắc chắn làm được."])}
<p>Lời động viên không thay được sự giúp đỡ chuyên môn. Nếu bạn của mình buồn kéo dài, bỏ ăn mất ngủ hoặc nói tới chuyện làm đau bản thân, đừng để bạn một mình. Hãy báo người thân của bạn và đưa bạn đi khám. Khi khẩn cấp gọi 115, bạn dưới 18 tuổi có thể gọi tổng đài trẻ em 111.</p>
<h2>Tặng kèm gì cùng lời động viên?</h2>
{UL([f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]:</b> nhỏ, để vừa trong ví, giá <b>[[gia:{THE}]]</b>.", f"<b>[[sp:{KH}|Thiệp giấy khen]]:</b> mẫu “Bạn giỏi” để khen người đang quên mình giỏi, giá <b>[[gia:{KH}]]</b>.", '<b>Một lá thư dài hơn:</b> xem <a href="/bai-viet/viet-thu-tay-cho-ban-than/">7 mẫu thư tay cho bạn thân</a>.', '<b>Một phiếu vui:</b> xem <a href="/bai-viet/phieu-qua-tang-nguoi-yeu/">ý tưởng phiếu quà tặng</a> như “nghe kể lể, không khuyên”.'])}
<p><a class="btn" href="/san-pham/thiep-dong-luc/">Xem thiệp động lực</a></p>""",
  faq=[("Lời động viên bạn bè ngắn gọn nhất là gì?", "“Hôm nay bạn làm vậy là đủ rồi.” Câu này ghi nhận cố gắng của bạn mà không bắt bạn phải vui lên ngay."),
   ("Nên nhắn gì khi bạn thi trượt?", "Ghi nhận công sức trước, ví dụ: “Tui thấy bạn học tới khuya, cái đó không ai trừ điểm được.” Đợi bạn bớt buồn rồi mới bàn chuyện thi lại."),
   ("Không biết nói gì thì làm sao?", "Nói thật là được: “Tui không biết nói gì cho đúng, nhưng tui ở đây.” Sau đó làm một việc nhỏ như đem đồ ăn qua hoặc ngồi cùng bạn."),
   ("Thiệp động viên khác thiệp chúc mừng thế nào?", "Thiệp chúc mừng viết cho một tin vui. Thiệp động viên viết cho lúc khó, nên câu chữ nhẹ hơn, ngắn hơn và không cần đợi dịp nào."),
   ("Mua thiệp động viên ở đâu?", f"Buổi Trưa Hè bán [[sp:{DL}|thiệp động lực]] có bốn mẫu in sẵn câu tiếng Việt, giá [[gia:{DL}]] trên Shopee.")])]
