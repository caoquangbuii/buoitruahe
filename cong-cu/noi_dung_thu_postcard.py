"""Ba bài nhóm từ khóa chủ shop gửi 28/12/2026: bookcard vui, postcard viết gì, thư tay gửi bạn thân.
Nối vào BAI_KHAC trong tao_trang.py. Hình: anh-bai-thu-postcard/ve.py."""
from bo_bookmark import BO_BM, BO_THE
THE, BMN, BT = "58023336755", "51173408055", "52423270379"
SN, DL, TY = "43437497763", "49973297873", "40137522044"
BM, TC = BO_BM["u"], BO_THE["u"]
TD = "images/thu-postcard/"
HINH = lambda t, alt, w, h: f'<img class="anh-rong" src="/{TD}{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
UL = lambda ds: "<ul>" + "".join(f"<li>{x}</li>" for x in ds) + "</ul>"
MUC = lambda ds: "".join(f"<h3>{t}</h3><p>{m}</p>{UL(c)}" for t, m, c in ds)
MAU = lambda t, m, dong: f"<h3>{t}</h3><p>{m}</p><blockquote>{'<br>'.join(dong)}</blockquote>"
CHUM = dict(chum="thu-postcard", ngay="2026-12-28")
def anh(slug, alt): return dict(nho=f"{TD}{slug}-nho.jpg", anh=(f"{TD}{slug}.jpg", alt, 1200, 630))

# ---------- 1. Bookcard vui ----------
bai_bookcard = dict(slug="bookcard-vui", img=BMN, nut="Bookcard vui", **CHUM,
  **anh("bookcard-vui", "Bookcard vui và bookmark hình hoạt hình của Buổi Trưa Hè để kẹp vào sách"),
  tt="Bookcard vui: 45 câu ngắn ghi lên thẻ kẹp sách",
  title="Bookcard vui là gì? 45 câu hài hước để ghi lên thẻ kẹp sách, thiệp tặng sách",
  desc="Bookcard vui là gì, khác bookmark và postcard thế nào? 45 câu hài hước cho thẻ kẹp sách, 10 lời đề tặng sách ngắn và cách tự làm trong 5 bước.",
  lead="Bookcard vui là tấm thẻ hoặc thiệp nhỏ có câu chữ hài hước, dùng để kẹp vào sách hay tặng kèm một cuốn sách. Từ này chưa có định nghĩa cố định: có người gọi thẻ kẹp sách là bookcard, có người dùng cho thiệp gấp mở ra như cuốn sách. Dưới đây là cách phân biệt, 45 câu vui để chép và cách tự làm một tấm.",
  tk=["bookcard vui", "bookcard là gì", "thẻ kẹp sách", "mẫu thẻ kẹp sách", "làm thẻ kẹp sách", "bookmark câu nói vui", "lời đề tặng sách hay", "lời nhắn khi tặng sách"],
  than=f"""<h2>Bookcard, bookmark, postcard khác nhau thế nào?</h2>
<table class="xuong"><thead><tr><th>Tên gọi</th><th>Là gì</th><th>Dùng khi</th></tr></thead><tbody>
<tr><td><b>Bookcard</b></td><td>Thẻ hoặc thiệp nhỏ đi cùng sách, có lời nhắn</td><td>Tặng sách, kẹp sách, ghi lời đùa</td></tr>
<tr><td><b>Bookmark</b></td><td>Thanh dài, mỏng để đánh dấu trang</td><td>Đọc sách hằng ngày</td></tr>
<tr><td><b>Postcard</b></td><td>Tấm thiệp phẳng, một mặt hình, một mặt viết</td><td>Gửi bưu điện hoặc trao tay</td></tr>
<tr><td><b>Thiệp pop-up</b></td><td>Thiệp gấp, mở ra hình nổi lên</td><td>Sinh nhật, dịp lớn</td></tr></tbody></table>
<p>Nói gọn: <b>bookmark để đánh dấu, postcard để gửi, bookcard để kẹp vào sách kèm một câu nhắn</b>. Một chiếc bookmark có chữ vui cũng làm bookcard được.</p>
<p>Bạn cần viết thiệp gấp mở ra như cuốn sách? Xem <a href="/bai-viet/cach-viet-thiep-bookcard/">cách viết thiệp bookcard theo 4 mặt, có 12 mẫu</a>.</p>
<h2>45 câu vui để ghi lên bookcard</h2>
{HINH("bon-the-vui", "Bốn ví dụ bookcard vui: Đang đọc dở xin đừng kể trước, Ngủ quên ở trang này, Sách mượn nhớ trả, Đọc thêm một trang rồi ngủ", 1000, 640)}
<p>Hình trên là ví dụ. Các câu do Buổi Trưa Hè tự viết, bạn chép thoải mái. Thẻ nhỏ nên chọn câu dưới mười hai chữ cho dễ đọc.</p>
{MUC([
 ("Câu cho người hay ngủ quên", "Hợp để kẹp vào cuốn sách đầu giường.", ["Ngủ quên ở trang này.", "Đọc thêm một trang rồi ngủ. Nói vậy ba lần rồi.", "Sách không ru, tại mắt tự nhắm.", "Dừng ở đây vì cái gối gọi.", "Mai đọc tiếp, hôm nay hết pin.", "Trang này có vết nước miếng, xin thông cảm."]),
 ("Câu cho người mua sách rồi để đó", "Tặng bạn có kệ sách đẹp mà còn thơm mùi mới.", ["Mua thì nhanh, đọc thì từ từ.", "Sách này đang ủ cho ngấm.", "Đã đọc bìa. Hay lắm.", "Kệ đầy, đầu chưa đầy.", "Năm nay đọc hết cuốn này. Chắc vậy.", "Mở ra là đã giỏi hơn hôm qua."]),
 ("Câu cho học sinh, sinh viên", "Kẹp vào sách giáo khoa, đề cương, sổ ghi bài.", ["Chỗ này thi có ra không ta?", "Học tới đây được thưởng một ly trà sữa.", "Hiểu chết liền, nhưng vẫn đọc.", "Còn mấy trang nữa thôi, đừng đếm.", "Chữ vào đầu rồi thì đừng ra nha.", "Đọc chậm cũng tới trang cuối."]),
 ("Câu cho người mê truyện", "Dành cho người đọc tới hai giờ sáng.", ["Đang đọc dở, xin đừng kể trước.", "Nhân vật chính chưa sao, tôi thì mệt rồi.", "Khóc ở trang này, không hỏi vì sao.", "Tới khúc hay thì mẹ kêu ăn cơm.", "Đừng tin nhân vật ở trang sau.", "Còn một chương. Một chương thôi."]),
 ("Câu cho người cho mượn sách", "Nhắc khéo mà không mất lòng.", ["Sách mượn, nhớ trả. Người cho mượn vẫn nhớ.", "Cuốn này biết đường về nhà.", "Gấp góc trang là gấp lòng chủ sách.", "Đọc xong trả sách, giữ lại niềm vui.", "Có thể mượn sách. Không thể mượn luôn."]),
 ("Câu tặng bạn thân", "Dùng khi đã quen kiểu đùa của nhau.", ["Tặng bạn cuốn sách, bớt nhắn tin cho tui một chút.", "Đọc đi rồi kể lại cho tui nghe.", "Bạn là người duy nhất tui chịu cho mượn sách.", "Sách hay như bạn, chỉ là im lặng hơn.", "Hai đứa mình cũng dày chuyện như cuốn này."]),
 ("Câu tặng người yêu, tặng crush", "Dễ thương, không quá sến.", ["Lật tới đây thì nhớ tới mình nha.", "Trang nào cũng được, miễn đọc cùng nhau.", "Mình kẹp ở đây một chút thương.", "Chương sau có hai đứa mình.", "Đọc xong nhớ trả lời tin nhắn."]),
 ("Câu động viên nhẹ nhàng", "Tặng người đang mệt.", ["Dừng ở đây cũng được, mai mở lại.", "Trang khó rồi cũng qua.", "Từ từ, sách không chạy đâu.", "Một trang mỗi ngày vẫn là đi tới.", "Nghỉ mắt đi, hôm nay đủ rồi.", "Trang mới, không cần giống trang cũ."]),
])}
<h2>Thẻ kẹp sách vui: chọn dạng nào?</h2>
<p>Thẻ kẹp sách vui là thẻ đánh dấu trang có thêm một câu đùa. Có bốn dạng dễ làm:</p>
<table class="xuong"><thead><tr><th>Dạng thẻ</th><th>Hợp với</th><th>Câu gợi ý</th></tr></thead><tbody>
<tr><td><b>Thanh dài</b></td><td>Sách đọc hằng ngày</td><td>“Dừng ở đây vì cái gối gọi.”</td></tr>
<tr><td><b>Kẹp góc trang</b></td><td>Sách mỏng, truyện</td><td>“Còn một chương. Một chương thôi.”</td></tr>
<tr><td><b>Thẻ chữ nhật nhỏ</b></td><td>Tặng kèm sách</td><td>“Đọc đi rồi kể lại cho tui nghe.”</td></tr>
<tr><td><b>Thẻ hai mặt</b></td><td>Người thích đọc cả thẻ</td><td>Mặt trước một hình, mặt sau một chuyện ngắn</td></tr></tbody></table>
<p>Muốn xem một thẻ hai mặt có chuyện để đọc, bạn ghé <a href="/bai-viet/di-ca-phe-mot-minh/">chuyện chú capybara Tắc đi cà phê một mình</a>.</p>
<h2>Lời đề tặng sách viết sao cho hay?</h2>
<p>Viết ở trang trắng đầu sách, hoặc viết lên bookcard để người nhận giữ được cả hai. Một lời đề tặng đủ ý có bốn phần:</p>
<ol><li><b>Tên người nhận,</b> theo cách bạn vẫn gọi.</li><li><b>Vì sao chọn cuốn này,</b> một câu.</li><li><b>Một lời nhắn vui</b> hoặc một lời chúc.</li><li><b>Tên bạn và ngày tặng.</b></li></ol>
{MAU("Mẫu tặng bạn thân", "Ngắn, giọng đùa.", ["Gửi …,", "Thấy cuốn này là nhớ tới bạn, vì nhân vật chính cũng hay đi trễ.", "Đọc xong kể lại cho tui nghe nha, tui chưa đọc.", "…, ngày …"])}
{MAU("Mẫu tặng thầy cô, đồng nghiệp", "Lịch sự, vẫn gần gũi.", ["Kính tặng thầy/cô …,", "Em chọn cuốn này vì nhớ những buổi thầy/cô kể chuyện cuối giờ.", "Chúc thầy/cô có những buổi chiều thong thả để đọc.", "Học trò của thầy/cô, …"])}
{MAU("Mẫu tặng em nhỏ", "Câu ngắn để bé tự đọc được.", ["Tặng … cuốn sách này.", "Mỗi tối con đọc một trang, trang nào vui thì đọc hai lần.", "Thương con, …"])}
{MAU("Mẫu tặng người yêu", "Nói vì sao cuốn này làm bạn nhớ tới họ.", ["Tặng …,", "Anh/em chưa đọc cuốn này. Mình đọc chung nha, mỗi tối một chương.", "Ai ngủ quên trước thì mai pha cà phê.", "Thương, …"])}
<h3>10 lời đề tặng sách ngắn, chỉ một câu</h3>
<p>Dùng khi trang đầu ít chỗ, hoặc khi bạn không biết viết dài.</p>
{UL(["Tặng bạn, người nói thích đọc sách từ năm ngoái.", "Cuốn này hợp với bạn hơn với kệ sách của tui.", "Đọc chậm thôi, tui không đòi lại.", "Gửi bạn vài trăm trang bình yên.", "Tặng em cuốn sách, tặng kèm người kể chuyện.", "Để dành cho một chiều mưa không ai rủ đi đâu.", "Mong bạn gặp được một trang viết đúng cho mình.", "Sách này không có câu trả lời, nhưng có bạn đồng hành.", "Con đọc xong thì kể lại cho ba mẹ nghe nha.", "Tặng bạn. Lần sau tới lượt bạn tặng tui."])}
<h2>Cách tự làm bookcard vui trong 5 bước</h2>
<p>Không muốn tự vẽ, bạn tải <a href="/bai-viet/thiep-bookmark-vui/">6 mẫu thiệp bookmark vui in miễn phí</a>, mặt sau có sẵn dòng để viết.</p>
<ol><li><b>Cắt giấy:</b> giấy bìa dày, khoảng 5 x 15 cm cho dạng thanh, hoặc 7 x 10 cm cho dạng thẻ. Đây là cỡ gợi ý, bạn chỉnh theo cuốn sách.</li>
<li><b>Bo bốn góc</b> để thẻ không quăn và không cấn trang.</li>
<li><b>Vẽ một hình nhỏ</b> ở trên: con mèo, ly trà, cái gối.</li>
<li><b>Viết một câu vui</b> ở giữa, chừa lề hai bên.</li>
<li><b>Để mực khô hẳn</b> rồi mới kẹp vào sách, tránh lem sang trang.</li></ol>
<p>Cần thêm ý tưởng cắt dán, bạn xem <a href="/bai-viet/do-handmade-de-lam/">các món handmade dễ làm</a>.</p>
<h2>Mẫu có sẵn chữ vui để kẹp sách</h2>
<p>Buổi Trưa Hè chưa bán sản phẩm nào tên là “bookcard”. Những món dưới đây dùng được như bookcard:</p>
{UL([f"<b>[[sp:{BMN}|Bookmark nhựa cứng]]:</b> “Học đi đôi với hành”, “Bạn ơi cố lên”, “Keep going”, cỡ 5 x 14 cm, giá <b>[[gia:{BMN}]]</b> trên Shopee.", f'<b><a href="{BM}">Bookmark Trưa Hè</a>:</b> “Đọc tới đây thì ngủ trưa”, “Từ từ rồi cũng tới trang cuối”, “Đọc lẹ kẻo tan”. Mẫu shop tự vẽ, đặt qua fanpage.', '<b><a href="/bai-viet/di-ca-phe-mot-minh/">Bookcard “Đi cà phê một mình”</a>:</b> thẻ vẽ tay hai mặt kể chuyện chú capybara Tắc, mặt sau là tờ hoá đơn hài.', f'<b><a href="{TC}">Thẻ lời chúc Trưa Hè</a>:</b> sáu thẻ nhỏ có câu chúc vui, kẹp vào sách khi tặng.', f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]:</b> có câu “Học đâu nhớ đó, thi tới đâu đậu tới đó”, giá <b>[[gia:{THE}]]</b>."])}
<p>Giá trên Shopee ghi nhận ngày [[ngay]].</p>
<p>Muốn tặng kèm một món gây cười khác, bạn xem <a href="/bai-viet/giay-khen-vui/">30 danh hiệu giấy khen vui</a>.</p>
<p><a class="btn" href="{BM}">Xem bookmark câu chữ vui</a></p>""",
  faq=[("Bookcard là gì?", "Bookcard là thẻ hoặc thiệp nhỏ đi cùng sách, thường có một câu nhắn. Từ này chưa có định nghĩa cố định, có nơi dùng để gọi thiệp gấp mở ra như cuốn sách."),
   ("Bookcard khác bookmark ở chỗ nào?", "Bookmark dùng để đánh dấu trang đang đọc. Bookcard thiên về lời nhắn khi tặng sách. Một chiếc bookmark có chữ vui dùng được cho cả hai việc."),
   ("Nên ghi câu gì lên bookcard cho vui?", "Chọn câu dưới mười hai chữ và đúng thói quen người nhận. Ví dụ: “Ngủ quên ở trang này”, “Đã đọc bìa. Hay lắm”, “Đọc chậm cũng tới trang cuối”."),
   ("Thẻ kẹp sách kích thước bao nhiêu?", "Không có một cỡ bắt buộc. Tự làm tại nhà, bạn cắt khoảng 5 x 15 cm là vừa với đa số sách khổ thường."),
   ("Tặng sách nên viết vào sách hay viết ra thẻ?", "Viết vào trang đầu nếu chắc người nhận sẽ giữ sách. Chưa chắc thì viết lên thẻ rồi kẹp vào, người nhận vẫn giữ được lời nhắn mà sách còn nguyên.")])

# ---------- 2. Postcard ----------
bai_postcard = dict(slug="postcard-viet-gi", img=DL, nut="Postcard viết gì", **CHUM,
  **anh("postcard-viet-gi", "Postcard hình hoạt hình đang bán tại Buổi Trưa Hè, dùng để viết tay"),
  tt="Postcard là gì, viết gì? 28 mẫu, có tiếng Anh",
  title="Postcard là gì? Kích thước, cách viết và 28 mẫu ngắn, có mẫu tiếng Anh kèm dịch",
  desc="Postcard là gì, kích thước bao nhiêu, viết vào đâu, dán tem chỗ nào? Kèm 20 mẫu postcard ngắn và 8 mẫu tiếng Anh có dịch.",
  lead="Postcard, tiếng Việt gọi là bưu thiếp, là tấm thiệp phẳng không gấp: một mặt in hình, một mặt để viết. Cỡ hay gặp là A6, tức 10,5 x 14,8 cm. Vì chỗ viết nhỏ, một tấm postcard chỉ cần ba đến năm câu: gọi tên, kể một chuyện, chúc một điều và ký tên.",
  tk=["postcard là gì", "postcard viết gì", "viết postcard", "kích thước postcard", "postcard a6", "postcard viết tay", "viết postcard bằng tiếng anh", "mẫu postcard tiếng anh", "bưu thiếp"],
  than=f"""<h2>Kích thước postcard bao nhiêu?</h2>
<table class="xuong"><thead><tr><th>Cỡ</th><th>Kích thước</th><th>Hợp với</th></tr></thead><tbody>
<tr><td><b>A6</b></td><td>10,5 x 14,8 cm</td><td>Phổ biến nhất, viết 3 đến 5 câu</td></tr>
<tr><td><b>10 x 15</b></td><td>10 x 15 cm</td><td>Bằng ảnh rửa 10 x 15, dễ tự in</td></tr>
<tr><td><b>A5</b></td><td>14,8 x 21 cm</td><td>Viết dài hoặc treo trang trí</td></tr>
<tr><td><b>Vuông</b></td><td>Tùy nơi in, hay gặp 14 x 14 cm</td><td>Trao tay, bày bàn</td></tr></tbody></table>
<p>Postcard A6 và 10 x 15 cm bỏ vừa <a href="/bai-viet/bao-thu-a6-dung-giay-gi/">bao thư A6 cỡ 16 x 11 cm</a>. Trước khi mua bao, bạn nên đo lại tấm thiệp của mình.</p>
<h2>Mặt sau postcard viết vào đâu?</h2>
{HINH("mat-sau-postcard", "Sơ đồ mặt sau postcard: nửa trái viết lời nhắn, góc trên bên phải dán tem, nửa phải ghi tên và địa chỉ người nhận", 1000, 700)}
<ol><li><b>Nửa trái:</b> lời nhắn, tên bạn và ngày viết.</li>
<li><b>Góc trên bên phải:</b> chỗ dán tem.</li>
<li><b>Nửa phải:</b> tên, số nhà, đường, phường xã, tỉnh thành của người nhận.</li>
<li><b>Gửi ra nước ngoài:</b> ghi thêm tên nước bằng tiếng Anh ở dòng cuối.</li></ol>
<p>Postcard gửi trần thì ai cầm cũng đọc được. Chuyện riêng thì bạn cho vào bao thư. Giá tem đổi theo thời điểm và nơi nhận, bạn hỏi tại bưu cục khi gửi.</p>
<h2>Công thức viết postcard bốn dòng</h2>
{UL(["<b>Dòng 1:</b> gọi tên người nhận.", "<b>Dòng 2:</b> một điều đang thấy hoặc đang nhớ. Có mùi, có màu, có món ăn thì càng dễ hình dung.", "<b>Dòng 3:</b> một lời chúc hoặc một lời hẹn.", "<b>Dòng 4:</b> tên bạn, nơi viết, ngày viết."])}
<h2>20 mẫu viết postcard ngắn gọn</h2>
<p>Chỗ có dấu ba chấm là chỗ bạn điền.</p>
{MUC([
 ("Gửi bạn bè khi đi chơi", "Kể một thứ duy nhất, đừng kể cả chuyến.", ["Gửi …, ở đây gió nhiều tới mức tóc tui có kiểu mới. Ước gì bạn ở đây để cười.", "… ơi, tui vừa ăn một tô bún ngon mà không có ai để khoe, nên khoe bạn.", "Đi lạc hai lần, gặp ba con mèo. Chuyến này đáng lắm. Lần sau đi chung nha.", "Tấm này tới tay bạn chắc tui đã về rồi. Hẹn cà phê để kể tiếp."]),
 ("Gửi ba mẹ, gia đình", "Điều ba mẹ muốn biết nhất là con ăn ngủ ra sao.", ["Ba mẹ ơi, con ăn đủ, ngủ đủ, chỉ thiếu cơm nhà.", "Con thấy cảnh này là nghĩ sẽ dẫn mẹ tới. Mẹ để dành sức nha.", "Ở đây lạnh, con có mặc áo ấm mẹ xếp. Con thương cả nhà."]),
 ("Gửi người yêu", "Một chi tiết thật hơn mười câu ngọt.", ["Chỗ này có hai cái ghế, anh ngồi một cái, còn một cái chừa em.", "Em mua tấm này vì màu trời giống hôm mình gặp nhau.", "Còn … ngày nữa là về. Em đếm rồi."]),
 ("Gửi bạn đang buồn, đang ôn thi", "Đừng khuyên nhiều. Cho họ biết có người nhớ.", ["Không cần trả lời đâu. Tui chỉ muốn bạn biết có người đang nghĩ tới bạn.", "Dán tấm này lên bàn học nha. Mệt thì nhìn, nhìn xong thì nghỉ.", "Thi xong mình đi ăn. Đậu hay không cũng đi."]),
 ("Gửi thầy cô, đồng nghiệp", "Cảm ơn một việc cụ thể.", ["Em cảm ơn cô vì đã đọc kỹ bài của em và ghi lại từng chỗ sai.", "Cảm ơn anh chị đã chỉ việc cho em những ngày đầu. Em nhớ hết.", "Chúc thầy một năm mới khoẻ, học trò bớt nói chuyện."]),
 ("Câu tiếng Anh ngắn cho postcard", "Mỗi câu một dòng, dễ viết, gửi bạn nước ngoài được.", ["Hello from Vietnam! The coffee is strong and the people are kind. (Chào từ Việt Nam! Cà phê đậm và người ở đây tử tế.)", "I saw this card and thought of you. (Thấy tấm thiệp này là mình nhớ tới bạn.)", "Greetings from Ho Chi Minh City. It is hot, noisy and wonderful. (Gửi lời chào từ TP. Hồ Chí Minh. Nóng, ồn và tuyệt vời.)", "Wish you were here. See you soon! (Ước gì bạn ở đây. Hẹn sớm gặp!)"]),
])}
<h2>8 mẫu viết postcard bằng tiếng Anh, có dịch</h2>
<p>Postcard tiếng Anh cũng có bốn phần: lời chào, một điều đang thấy, một lời chúc, tên bạn. Mỗi mẫu dưới đây vừa một tấm A6. Chỗ có dấu ba chấm là chỗ bạn điền.</p>
{MAU("Mẫu 1: gửi bạn khi đi chơi", "Kể một thứ đang thấy là đủ.", ["Hi …,", "Greetings from Da Lat! It is cold, foggy and full of flowers.", "I ate too much and walked too little. You would love it here.", "See you soon, …", "<i>Chào …, gửi lời chào từ Đà Lạt! Ở đây lạnh, nhiều sương và đầy hoa. Mình ăn thì nhiều mà đi bộ thì ít. Bạn sẽ thích chỗ này. Hẹn sớm gặp, …</i>"])}
{MAU("Mẫu 2: giới thiệu Việt Nam với bạn nước ngoài", "Hợp để gửi bạn qua thư, bạn trao đổi postcard.", ["Hello …,", "My name is … and I live in Vietnam.", "In my city, people drink iced coffee on tiny plastic chairs.", "What do people drink in your city?", "Best wishes, …", "<i>Chào …, mình tên là … và mình sống ở Việt Nam. Ở thành phố mình, mọi người uống cà phê đá trên những chiếc ghế nhựa bé xíu. Ở chỗ bạn, mọi người uống gì? Thân mến, …</i>"])}
{MAU("Mẫu 3: gửi bạn thân ở xa", "Ngắn, thật, hơi lầy.", ["Dear …,", "I miss you more than I miss sleep, and you know how much I love sleep.", "Come home soon. Your chair is still empty.", "Love, …", "<i>… thân, mình nhớ bạn hơn cả nhớ giấc ngủ, mà bạn biết mình mê ngủ cỡ nào rồi. Về sớm nha. Ghế của bạn vẫn để trống. Thương, …</i>"])}
{MAU("Mẫu 4: chúc mừng sinh nhật", "Gửi trước vài ngày để kịp tới nơi.", ["Happy birthday, …!", "May your cake be big and your worries be small.", "Save me a slice.", "Your friend, …", "<i>Chúc mừng sinh nhật …! Chúc bạn bánh thì to, lo thì nhỏ. Để dành mình một miếng nha. Bạn của bạn, …</i>"])}
{MAU("Mẫu 5: cảm ơn thầy cô", "Lịch sự, nhắc một việc cụ thể.", ["Dear Ms. … / Mr. …,", "Thank you for your patience and your kind words.", "I still remember your lesson about …", "Sincerely, …", "<i>Kính gửi cô …/thầy …, em cảm ơn vì sự kiên nhẫn và những lời tử tế của cô/thầy. Em vẫn nhớ bài học về … Trân trọng, …</i>"])}
{MAU("Mẫu 6: gửi người yêu", "Một câu nói thật là đủ.", ["My dear …,", "This place is beautiful, but the seat next to me is empty.", "Next time, we go together.", "Yours, …", "<i>… thương, chỗ này đẹp lắm, mà ghế bên cạnh lại trống. Lần sau mình đi chung nha. Của em/anh, …</i>"])}
{MAU("Mẫu 7: động viên bạn đang mệt", "Không cần khuyên gì nhiều.", ["Hey …,", "You do not have to reply. I just want you to know that I am thinking of you.", "Take your time. I am here.", "…", "<i>… ơi, bạn không cần trả lời đâu. Mình chỉ muốn bạn biết là mình đang nghĩ tới bạn. Cứ từ từ. Có mình ở đây.</i>"])}
{MAU("Mẫu 8: chúc Tết Nguyên đán", "Gửi bạn nước ngoài chưa biết Tết là gì.", ["Dear …,", "Happy Lunar New Year! In Vietnam we call it Tet.", "It means family, sticky rice cakes and lucky money.", "Wishing you health and happiness, …", "<i>… thân, chúc mừng năm mới âm lịch! Ở Việt Nam tụi mình gọi là Tết. Tết là gia đình, bánh chưng và tiền lì xì. Chúc bạn sức khỏe và niềm vui, …</i>"])}
<h3>Câu mở đầu và câu kết tiếng Anh hay dùng</h3>
<table class="xuong"><thead><tr><th>Dùng khi</th><th>Mở đầu</th><th>Kết</th></tr></thead><tbody>
<tr><td><b>Bạn bè</b></td><td>Hi …, / Hey …,</td><td>See you soon, / Your friend,</td></tr>
<tr><td><b>Gia đình, người yêu</b></td><td>Dear …, / My dear …,</td><td>Love, / Yours,</td></tr>
<tr><td><b>Thầy cô, người mới quen</b></td><td>Dear Ms. …, / Dear Mr. …,</td><td>Best wishes, / Sincerely,</td></tr></tbody></table>
<h2>Mẹo để postcard viết tay đẹp hơn</h2>
{UL(["Viết nháp ra giấy khác, đếm dòng rồi mới chép vào.", "Thử bút lên góc nhỏ. Mặt giấy bóng dễ lem mực nước.", "Kẻ dòng mờ bằng bút chì, viết xong thì tẩy.", "Lỡ viết sai, vẽ một bông hoa đè lên. Người nhận sẽ thấy dễ thương.", "Chờ mực khô ít nhất vài phút rồi hãy cho vào bao."])}
<h2>Postcard hình hoạt hình để viết tay</h2>
<p>Buổi Trưa Hè có các mẫu postcard sau, cỡ 10 x 15 cm, đều đặt trên Shopee:</p>
{UL([f"[[sp:{DL}|Thiệp động lực]]: tranh rừng cây, chuyến xe, vườn hoa, giá <b>[[gia:{DL}]]</b>.", f"[[sp:{SN}|Thiệp sinh nhật]]: mẫu “Háp bi new tuổi” và “Happy Birthday”, giá <b>[[gia:{SN}]]</b>.", f"[[sp:{TY}|Thiệp tình yêu]]: bốn mẫu nửa thật nửa đùa, giá <b>[[gia:{TY}]]</b>.", f"[[sp:{BT}|Bao thư trắng A6]]: cỡ 16 x 11 cm, giá <b>[[gia:{BT}]]</b>."])}
<p>Giá ghi nhận ngày [[ngay]]. Chưa biết chúc gì, bạn xem <a href="/bai-viet/viet-gi-trong-thiep/">lời chúc theo từng dịp</a>. Muốn viết câu đùa để kẹp vào sách, bạn xem <a href="/bai-viet/bookcard-vui/">câu ghi lên bookcard vui</a>. Muốn gửi qua điện thoại, bạn <a href="/thiet-ke-thiep/">tự làm thiệp online</a> miễn phí.</p>""",
  faq=[("Postcard là gì?", "Postcard là bưu thiếp: tấm thiệp phẳng, một mặt in hình, một mặt để viết lời nhắn và địa chỉ, gửi qua bưu điện hoặc trao tay."),
   ("Postcard trong album Kpop là gì?", "Là tấm hình khổ lớn hơn photocard, in ảnh nhóm hoặc thành viên và tặng kèm album. Nó thường được giữ làm kỷ niệm hơn là gửi đi."),
   ("Kích thước postcard tiêu chuẩn là bao nhiêu?", "Hay gặp nhất là A6, 10,5 x 14,8 cm, và cỡ gần bằng là 10 x 15 cm."),
   ("Postcard viết mấy câu là vừa?", "Ba đến năm câu ngắn với cỡ A6. Muốn viết dài hơn thì viết thư tay rồi kẹp postcard vào cùng bao."),
   ("Viết postcard bằng tiếng Anh bắt đầu thế nào?", "Với bạn bè, mở đầu bằng “Hi” hoặc “Hey” và tên. Với thầy cô, dùng “Dear Ms.” hoặc “Dear Mr.” và họ. Sau đó kể một điều đang thấy, chúc một câu rồi ký tên."),
   ("Gửi postcard có cần bao thư không?", "Không bắt buộc. Bỏ vào bao thì lời nhắn kín đáo hơn và tấm thiệp ít trầy.")])

# ---------- 3. Thư tay ----------
bai_thu = dict(slug="viet-thu-tay-cho-ban-than", img=BT, nut="Viết thư tay cho bạn thân", **CHUM,
  **anh("viet-thu-tay-cho-ban-than", "Bao thư trắng A6 của Buổi Trưa Hè để đựng thư tay"),
  tt="Viết thư tay cho bạn thân: 7 mẫu và cách viết",
  title="Viết thư tay cho bạn thân: 7 mẫu thư tay ngắn, ý tưởng mở đầu và kết thư",
  desc="Cách viết thư tay cho bạn thân trong 6 phần, 7 mẫu thư tay ngắn: sinh nhật, cảm ơn, xin lỗi, bạn ở xa, gửi người yêu. Có câu mở đầu, câu kết và cách gấp thư.",
  lead="Một lá thư tay cho bạn thân chỉ cần sáu phần: ngày viết, lời chào, lý do viết, một kỷ niệm, một điều muốn nói và lời kết. Dài nửa trang là đủ. Bạn chọn một trong bảy mẫu dưới đây, thay kỷ niệm của hai đứa vào là thành thư của riêng mình.",
  tk=["viết thư tay cho bạn thân", "cách viết thư tay cho bạn thân", "mẫu thư tay", "thư tay gửi bạn", "mẫu thư tay chúc mừng sinh nhật", "mẫu thư tay cảm ơn", "mẫu thư tay gửi người yêu", "thư viết tay"],
  than=f"""<h2>Thư tay gồm những phần nào?</h2>
{HINH("bo-cuc-thu-tay", "Bố cục lá thư tay: ngày viết ở góc phải, lời chào, lý do viết, một kỷ niệm, điều muốn nói, lời kết và ký tên", 1000, 820)}
<ol><li><b>Ngày viết:</b> góc trên bên phải. Vài năm sau đọc lại sẽ thấy quý.</li>
<li><b>Lời chào:</b> gọi đúng biệt danh hai đứa hay dùng.</li>
<li><b>Lý do viết:</b> một câu, nói thẳng vì sao hôm nay bạn cầm bút.</li>
<li><b>Một kỷ niệm:</b> chỉ một chuyện, kể có chi tiết.</li>
<li><b>Điều muốn nói:</b> cảm ơn, xin lỗi, chúc hoặc hẹn.</li>
<li><b>Lời kết và ký tên:</b> thêm một dòng tái bút cho vui.</li></ol>
<h2>12 câu mở đầu thư, khỏi ngồi cắn bút</h2>
{UL(["Đừng hoảng, tui không mượn tiền đâu.", "Thư này viết tay thật, nên chữ xấu là thật.", "Tui viết bốn lần rồi, đây là tờ ít gạch nhất.", "Hôm nay dọn bàn thấy tấm hình cũ, thế là ngồi viết cho bạn.", "Có chuyện nói miệng thì ngại, nên tui viết.", "Lâu rồi mình không nói chuyện dài hơn ba tin nhắn.", "Trời đang mưa, tui đang nhớ bữa hai đứa ướt nhẹp.", "Bạn đọc tới đây là tui vui rồi.", "Tui không giỏi nói lời hay, nhưng tui giỏi nhớ chuyện cũ.", "Nếu thư này tới trễ thì do bưu điện, không phải do tui.", "Mở đầu khó quá nên tui vào thẳng luôn.", "Gửi người biết nhiều bí mật của tui nhất."])}
<h2>7 mẫu thư tay ngắn để chép</h2>
<p>Các mẫu do Buổi Trưa Hè tự viết. Hãy thay ít nhất một kỷ niệm thật, thư sẽ khác hẳn.</p>
{MAU("Mẫu 1: thư gửi bạn thân, không cần dịp gì", "Người nhận bất ngờ nhất là vào một ngày bình thường.", ["… ơi,", "Hôm nay không phải ngày gì hết, tui viết vì tự nhiên nhớ.", "Tui nhớ bữa hai đứa ngồi vỉa hè tới lúc người ta dọn ghế. Không nói gì quan trọng, mà tới giờ tui vẫn nhớ.", "Cảm ơn bạn vì những buổi không quan trọng như vậy.", "Khi nào rảnh, mình ngồi lại chỗ cũ nha.", "Ký tên: …", "Tái bút: lần này bạn trả tiền."])}
{MAU("Mẫu 2: thư tay chúc mừng sinh nhật", "Chúc điều cụ thể, đừng chúc chung chung.", ["Gửi …, người vừa thêm một tuổi,", "Năm vừa rồi tui thấy bạn … (một việc bạn ấy đã cố gắng). Tui không nói ra, nhưng tui thấy hết.", "Tuổi mới, chúc bạn ngủ đủ, ăn ngon, và … (điều bạn ấy đang mong).", "Bánh thì chia tui miếng có nhiều kem.", "Thương, …"])}
{MAU("Mẫu 3: thư tay cảm ơn", "Nói rõ cảm ơn vì việc gì.", ["Gửi …,", "Bữa … tui rối quá, chưa kịp cảm ơn cho đàng hoàng.", "Bạn không hỏi nhiều, chỉ ngồi đó với tui. Lúc đó tui cần đúng như vậy.", "Tui nhớ chuyện này lâu lắm. Cảm ơn bạn.", "…"])}
{MAU("Mẫu 4: thư xin lỗi bạn thân", "Nhận phần sai của mình trước, đừng kể phần sai của bạn.", ["…,", "Hôm đó tui đã nói nặng lời. Tui sai ở chỗ …", "Tui không viết để bạn phải hết giận liền. Tui chỉ muốn bạn biết là tui hiểu mình làm bạn buồn.", "Khi nào bạn muốn nói chuyện, tui nghe.", "…"])}
{MAU("Mẫu 5: thư gửi bạn ở xa", "Kể chuyện nhỏ hằng ngày để bạn thấy như đang ở gần.", ["Gửi … bên đó,", "Ở nhà vẫn vậy. Quán nước đầu hẻm đổi ghế mới, cô chủ vẫn hỏi thăm bạn.", "Bạn ăn uống sao rồi, có nấu được món nào chưa?", "Tui gửi kèm một tấm thẻ nhỏ, dán lên bàn cho đỡ nhớ nhà.", "Về thì nhắn trước, tui ra đón.", "…"])}
{MAU("Mẫu 6: thư chia tay lớp, chuyển trường, nghỉ việc", "Vui nhiều hơn buồn.", ["Gửi …,", "Mai mốt không còn ngồi cạnh nhau nữa, ai nhắc tui đem bút đây.", "Tui sẽ nhớ mấy lần hai đứa nhịn cười trong giờ nghiêm túc.", "Chúc bạn chỗ mới gặp người dễ thương, nhưng đừng thân hơn tui.", "Giữ liên lạc nha. …"])}
{MAU("Mẫu 7: thư tay gửi người yêu", "Viết như đang nói, bỏ bớt lời hoa mỹ.", ["Gửi …,", "Ở cạnh em/anh, những ngày bình thường cũng thành ngày để nhớ.", "Hôm … em/anh chừa cho mình miếng cuối cùng, mình biết là mình chọn đúng người.", "Mình không hứa lớn. Mình hứa mai vẫn ở đây.", "Thương, …"])}
<h2>10 câu kết thư dễ thương</h2>
{UL(["Bạn của bạn, kể cả khi bạn khó ở.", "Hết giấy chứ chưa hết chuyện.", "Đọc xong nhớ trả lời, viết tay luôn nha.", "Thương nhiều, chữ xấu.", "Hẹn gặp, sớm hơn lần trước.", "Giữ lá thư này, sau này tui nổi tiếng thì bán.", "Ăn đi, đừng nhịn.", "Người vẫn nhớ sinh nhật bạn mà không cần điện thoại nhắc.", "Mai mốt già, mình đọc lại chung.", "Viết tới đây thôi, tay mỏi rồi."])}
<h2>Giấy, bút và cách gấp thư</h2>
{UL(["<b>Giấy:</b> tờ A5 vừa đẹp cho nửa trang đến một trang chữ.", "<b>Gấp:</b> A5 gấp đôi, A4 gấp tư, cả hai đều ra cỡ A6.", f"<b>Bao thư:</b> [[sp:{BT}|bao thư trắng A6]] cỡ 16 x 11 cm đựng vừa thư đã gấp, giá <b>[[gia:{BT}]]</b>.", "<b>Bút:</b> thử lên góc giấy trước, chờ khô rồi mới gấp.", f'<b>Kẹp thêm:</b> một [[sp:{THE}|thẻ lời chúc]], một chiếc <a href="{BM}">bookmark</a> hoặc tấm hình chụp chung.'])}
<p>Giá ghi nhận trên Shopee ngày [[ngay]]. Còn phân vân cỡ bao, bạn xem <a href="/bai-viet/bao-thu-a6-dung-giay-gi/">bao thư A6 đựng vừa giấy gì</a>. Muốn viết ngắn hơn, bạn chọn <a href="/bai-viet/postcard-viet-gi/">postcard ba đến năm câu</a>.</p>""",
  faq=[("Viết thư tay cho bạn thân nên viết gì?", "Viết lý do bạn cầm bút, kể một kỷ niệm có chi tiết, rồi nói một điều muốn nói: cảm ơn, xin lỗi, chúc hoặc hẹn gặp."),
   ("Thư tay nên dài bao nhiêu?", "Nửa trang A5 đến một trang là đủ. Thư ngắn mà có chuyện riêng vẫn hay hơn thư dài toàn lời chúc chung."),
   ("Chữ xấu có nên viết thư tay không?", "Nên. Người nhận quý nét chữ của bạn. Viết chậm, chừa khoảng cách giữa các dòng là dễ đọc."),
   ("Thư tay bỏ vào bao thư cỡ nào?", "Giấy A5 gấp đôi hoặc A4 gấp tư bỏ vừa bao thư A6 cỡ 16 x 11 cm, miễn là giấy không quá dày."),
   ("Mua đồ viết thư tay ở đâu?", f"Buổi Trưa Hè bán [[sp:{BT}|bao thư trắng A6]] giá [[gia:{BT}]] trên Shopee, kèm thẻ lời chúc và bookmark để kẹp vào thư. Shop chưa bán giấy viết thư.")])
BAI_THU = [bai_bookcard, bai_postcard, bai_thu]
