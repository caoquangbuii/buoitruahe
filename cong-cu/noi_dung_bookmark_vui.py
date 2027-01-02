"""Bài "Thiệp bookmark vui". Chủ shop gửi ảnh Bing 2/1/2027, muốn trang lên đầu cụm này. Bài bookcard-vui lo "câu ghi lên thẻ kẹp sách";
bài này lo "mẫu thiệp bookmark để in, tặng". Hình và file in: ../../anh-bai-bookmark-vui/ve.py."""
from noi_dung_thang_1 import muc, bang, nhan, UL, OL, GIA
BMN, THE, BAO = "51173408055", "58023336755", "52423270379"
A = "images/bookmark-vui/"; PDF = f"/{A}6-thiep-bookmark-vui.pdf"
HINH = lambda t, alt, w, h: f'<img class="anh-rong" src="/{A}{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
S, M = muc([
 ("Câu vui tặng bạn thân", "Viết mặt sau, giọng như đang nhắn tin.", ["Tặng bạn cái này để bớt lấy vé giữ xe kẹp sách.", "Mỗi lần thấy tấm này là phải đọc thêm hai trang, tui dặn rồi.", "Bạn đọc tới đâu thì kể tới đó, tui lười đọc.", "Tấm này không có pin, khỏi kiếm cớ hết pin.", "Kẹp đâu cũng được, đừng kẹp mì gói."]),
 ("Câu vui cho bạn sắp thi", "Vui mà vẫn là lời chúc.", ["Chúc trang bạn kẹp trúng ngay câu đề ra.", "Học tới đây rồi, ngủ một giấc rồi thi.", "Tấm này đã được xoa đầu lấy hên.", "Thi xong trả lại tấm này, kèm một ly trà sữa.", "Bình tĩnh, chữ đã nằm trong đầu, chỉ cần gọi ra."]),
 ("Câu vui tặng người yêu, crush", "Nhẹ thôi, chừa chỗ cho người ta cười.", ["Sách đánh dấu bằng tấm này, còn bạn thì mình đánh dấu lâu rồi.", "Đọc mỏi mắt thì ngó qua mình.", "Trang này của tác giả, mặt sau này của mình.", "Hết sách thì nhắn, mình có cớ đi nhà sách chung.", "Mình không hay đọc sách, mình hay đọc tin nhắn của bạn."]),
 ("Câu vui tặng thầy cô, đồng nghiệp", "Lịch sự, chỉ đùa chuyện đọc sách.", ["Chúc cô có một buổi tối không phải chấm bài, chỉ đọc truyện.", "Tặng anh chị một chỗ dừng giữa ngày nhiều việc.", "Họp xong còn trang này chờ.", "Chúc thầy gặp một cuốn sách hay như tiết dạy của thầy."]),
 ("Câu vui cho em nhỏ", "Ngắn, dễ đánh vần.", ["Bạn Mèo ngồi đây giữ trang cho con.", "Hôm nay con đọc được mấy trang? Giỏi quá!", "Đọc xong trang này thì đánh răng nha.", "Con đọc cho mẹ nghe với."]),
])
SAU = [("Đọc tới đây là xỉu", "Đậu Xanh nằm bẹp trên chồng sách", "Người đọc hai trang là ngủ"), ("Kẹp ở đây, cấm cãi", "Đậu Đỏ khoanh tay", "Bạn thân hay quên mình đọc tới đâu"), ("Mèo giữ trang, khỏi gấp góc", "Mèo Cam che miệng cười", "Người hay gấp góc trang sách"), ("Đọc be be cũng hết cuốn sách", "Con dê giơ hai tay", "Quà nhỏ năm con dê 2027"), ("Đọc chưa mà bấm điện thoại?", "Mẹ Đậu mang tạp dề", "Người vừa mở sách đã cầm điện thoại"), ("Ủa, mai thi hả?", "Đậu Xanh bay cả nón", "Bạn cùng lớp mùa thi")]
bai = dict(slug="thiep-bookmark-vui", chum="thu-postcard", ngay="2027-01-02", img=BMN, nut="Thiệp bookmark vui", nho=f"{A}thiep-bookmark-vui-nho.jpg",
  anh=(f"{A}thiep-bookmark-vui.jpg", "Thiệp bookmark vui của Buổi Trưa Hè: bốn mẫu Đậu Xanh, Đậu Đỏ, Mẹ Đậu và con dê, in miễn phí", 1200, 630),
  tt="Thiệp bookmark vui: 6 mẫu in miễn phí, mặt sau viết được", title=f"Thiệp bookmark vui: 6 mẫu in miễn phí và {S} câu viết mặt sau",
  desc=f"Thiệp bookmark vui vừa là thiệp vừa đánh dấu trang: 6 mẫu PDF in miễn phí khổ A4, {S} câu hài hước viết mặt sau, kích thước và cách làm bằng giấy.",
  lead="Thiệp bookmark vui là tấm thiệp dáng dài, mặt trước có hình và câu đùa, mặt sau chừa chỗ viết lời nhắn. Người nhận đọc xong thì kẹp vào sách làm đánh dấu trang, nên không bị cất vào ngăn kéo. Buổi Trưa Hè vẽ sẵn 6 mẫu, bạn tải về in miễn phí, không cần đăng ký.",
  tk=["thiệp bookmark vui", "thiệp bookmark", "mẫu bookmark vui", "bookmark vui nhộn", "mẫu bookmark in miễn phí", "bookmark bằng giấy", "kẹp sách bằng giấy", "kích thước bookmark", "bookmark dễ thương", "câu nói vui trên bookmark"],
  than=f"""<h2>6 mẫu thiệp bookmark vui, tải về in miễn phí</h2>
{HINH("sau-mau", "Sáu mẫu thiệp bookmark vui in miễn phí: Đọc tới đây là xỉu, Kẹp ở đây cấm cãi, Mèo giữ trang, Đọc be be, Đọc chưa mà bấm điện thoại, Ủa mai thi hả", 1240, 660)}
<p><a class="btn" href="{PDF}" download>Tải 6 mẫu PDF khổ A4</a></p>
<p>Hình và chữ do Buổi Trưa Hè tự vẽ. Bạn in để dùng, để tặng, để phát trong lớp đều được, chỉ đừng in ra bán lại.</p>
{bang(["Câu trên thiệp", "Hình", "Hợp tặng ai"], SAU)}
<h2>In và cắt thế nào cho đẹp?</h2>
{OL(["<b>Chọn giấy:</b> giấy bìa A4 dày, khoảng 200 đến 300 gsm. Giấy thường cũng in được, nhưng mềm và mau quăn.", "<b>Chọn tỉ lệ 100%</b> khi in, đừng chọn “vừa trang”, để mỗi tấm đúng 4,5 x 15 cm.", "<b>In hai mặt:</b> trang 1 là mặt trước, trang 2 là mặt sau. Chọn lật theo cạnh ngắn và in thử bằng giấy thường trước.", "<b>Cắt theo dấu</b> ở hai đầu mỗi tấm, rồi bo bốn góc.", "<b>Viết lời nhắn,</b> chờ mực khô hẳn mới kẹp vào sách."])}
<p>Nhà không có máy in? Bạn lưu file PDF vào điện thoại rồi gửi cho tiệm photo gần nhà, dặn in màu, giấy bìa, hai mặt.</p>
<h2>{S} câu vui để viết mặt sau thiệp bookmark</h2>
{HINH("mat-sau", "Mặt trước và mặt sau thiệp bookmark vui, mặt sau có dòng Gửi, Nhắn nè, Từ và Ngày để viết", 1000, 660)}
<p>Mặt sau mỗi mẫu có dòng “Gửi”, “Nhắn nè”, “Từ” và “Ngày”. Một câu là đủ:</p>
{M}
<p>Cần câu ngắn để ghi mặt trước? Bạn xem <a href="/bai-viet/bookcard-vui/">45 câu hài hước cho thẻ kẹp sách</a>.</p>
<h2>Kích thước bookmark bao nhiêu là vừa?</h2>
{bang(["Cỡ", "Hợp với", "Ghi chú"], [("4,5 x 15 cm", "Đa số sách truyện", "Cỡ của 6 mẫu in ở trên"), ("5 x 14 cm", "Sách truyện, sổ tay", "Cỡ bookmark nhựa cứng của shop"), ("5 x 18 cm", "Sách khổ lớn, giáo trình", "Ló đầu ra, dễ tìm trang")])}
<p>Không có cỡ bắt buộc. Bạn đo chiều cao cuốn sách rồi chọn tấm ngắn hơn vài xăng ti mét là được.</p>
<h2>Tự làm thiệp bookmark vui bằng giấy</h2>
{OL(["Cắt giấy bìa thành thanh 4,5 x 15 cm.", "Vẽ một nhân vật ở nửa dưới: con mèo, hạt đậu, cái gối.", "Viết câu vui ở nửa trên, chữ to, tối đa ba dòng.", "Lật mặt sau, kẻ vài dòng để viết.", "Muốn điệu hơn thì bấm một lỗ ở đầu, xỏ sợi ruy băng."])}
<h2>Muốn có sẵn để tặng liền?</h2>
<p>Không tiện in thì shop có món làm sẵn:</p>
{UL([f"<b>[[sp:{BMN}|Bookmark nhựa cứng]]:</b> “Học đi đôi với hành”, “Bạn ơi cố lên”, “Keep going”, giá <b>[[gia:{BMN}]]</b>, mua trên Shopee.", '<b><a href="/danh-muc/bookmark-trua-he/">Bookmark Trưa Hè</a>:</b> trâu ngủ trưa, ốc sên leo sách, que kem đọc sách, đặt trước qua fanpage.', '<b><a href="/danh-muc/bookmark-tet/">Bookmark Tết 2027</a>:</b> bốn mẫu nét vẽ tay, hợp kẹp vào sách tặng đầu năm.', f"<b>[[sp:{BAO}|Bao thư A6]]:</b> dài 16 cm, bỏ vừa tấm thiệp bookmark 15 cm, giá <b>[[gia:{BAO}]]</b>."])}{GIA}
{nhan("Thích mẫu nào trong 6 mẫu này?", "Sáu mẫu này hiện chỉ có file để bạn tự in. Nếu bạn muốn shop in sẵn, nhắn cho shop biết mẫu bạn thích.", ["“Shop ơi, mình thích mẫu Mèo giữ trang, shop có in sẵn không?”", "“Shop ơi, mình cần bookmark vui tặng cả lớp, khoảng … tấm.”"], "Nhắn shop mẫu bạn thích")}""",
  faq=[("Thiệp bookmark là gì?", "Là tấm thiệp dáng dài dùng được làm đánh dấu trang sách. Mặt trước có hình hoặc câu chữ, mặt sau viết lời nhắn. Tặng xong người nhận vẫn dùng mỗi ngày."),
   ("Tải mẫu bookmark vui miễn phí ở đâu?", f'Ở ngay bài này: <a href="{PDF}" download>file PDF 6 mẫu khổ A4</a>, không cần đăng ký. Bạn in để dùng hoặc tặng, không in bán lại.'),
   ("Bookmark tiếng Việt là gì?", "Là thẻ đánh dấu trang, nhiều người còn gọi là thẻ kẹp sách."),
   ("In bookmark bằng giấy gì?", "Giấy bìa khoảng 200 đến 300 gsm cho tấm cứng, khó quăn. Muốn bền hơn thì ép plastic sau khi viết lời nhắn."),
   ("Viết gì lên thiệp bookmark cho vui?", "Chọn một câu dính tới chuyện đọc sách của người nhận, ví dụ “Tấm này không có pin, khỏi kiếm cớ hết pin.” Một câu là đủ, rồi ký tên và ghi ngày.")])
BAI_BOOKMARK_VUI = [bai]
