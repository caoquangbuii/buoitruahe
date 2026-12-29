"""Bài "Đi cà phê một mình làm gì" (29/12/2026), đi cùng thẻ vẽ tay "Đi cà phê một mình". Hình: ../../thiet-ke-the-de-bong/hinh_bai_ca_phe.py."""
from noi_dung_hot import THE, BMN, HINH, UL, OL, MUC
UOC = "/danh-muc/the-chuc-may-man-ve-tay/"
CAP = [
 ("Caption tự khịa mình", "Đăng kèm ảnh ly nước và cái ghế trống đối diện.", ["Bàn cho một người, drama thì nhiều người.", "Không cô đơn, chỉ là cả nhóm bận hết.", "Nhân viên hỏi đi mấy người. Mình giơ một ngón, hơi quê.", "Ghế đối diện để cái balo ngồi.", "Hẹn hò với bản thân, bản thân tới trễ.", "Đi một mình mà vẫn gọi hai bánh.", "Ngồi góc cho sang, thật ra là gần ổ điện.", "Mình với ly nước, tụi mình đang tìm hiểu nhau."]),
 ("Caption hóng chuyện", "Đừng đăng mặt hay kể tên người bàn bên nha.", ["Laptop mở cho có, tai thì mở thật.", "Đeo tai nghe nhưng không bật nhạc.", "Bàn bên chia tay, mình gọi thêm ly nữa.", "Hết nước rồi mà chuyện bàn bên chưa hết.", "Định về rồi, tự nhiên bàn bên nói “thật ra…”.", "Phim ở rạp hết vé, ra đây coi bản trực tiếp.", "Cà phê ba mươi nghìn, chuyện hay miễn phí.", "Không quen ai trong quán mà biết hết chuyện."]),
 ("Caption khoe đi một mình", "Vui vẻ, có chút tự hào.", ["Đi một mình khỏi chờ đứa nói “sắp tới rồi”.", "Khỏi hỏi “ăn gì cũng được” rồi chê hết.", "Chia tiền dễ ghê: chia một.", "Một mình một bàn, không ai xin uống thử.", "Hôm nay lịch của mình là mình.", "Thích thì tới, chán thì về, khỏi biểu quyết.", "Ảnh hơi nghiêng vì không có ai chụp giùm.", "Ít người nên ít ý kiến."]),
 ("Caption cho dân chạy deadline", "Hợp với ảnh laptop, sổ, ly nước đã tan đá.", ["Ra quán làm việc. Việc đầu tiên: chụp ly nước.", "Đổi chỗ ngồi chứ không đổi deadline.", "Đá tan rồi, bài thì chưa.", "Mở mười tab, làm một tab, coi chín tab.", "Quán đẹp quá, làm không nổi.", "Pin máy còn hai mươi, pin người còn mười.", "Tới đây để tập trung vào thực đơn.", "Gửi bài xong mới thấy cà phê thơm."]),
 ("Caption chill, không sến", "Khi muốn nhẹ nhàng mà vẫn là mình.", ["Trốn nhà một ly.", "Điện thoại úp xuống, buổi chiều mở ra.", "Ngồi yên cũng là đi chơi.", "Hôm nay không ai réo tên, sướng.", "Trời mưa ngoài kia, mình ở trong này.", "Một mình thôi, mà đủ mâm.", "Đi trốn, có hoá đơn.", "Tổng cộng: một mình mà vui."]),
 ("Caption tiếng Anh ngắn", "Có nghĩa tiếng Việt để không đăng nhầm.", ["Table for one, please. (Cho mình bàn một người.)", "Just me and my latte. (Chỉ có mình và ly latte.)", "Solo, not lonely. (Một mình, không cô đơn.)", "Out of office, into coffee. (Rời bàn làm việc, tới bàn cà phê.)", "My plus one is iced coffee. (Người đi cùng mình là cà phê đá.)", "Doing nothing, beautifully. (Không làm gì, một cách rất đẹp.)", "Party of one, zero drama. (Tiệc một người, không drama.)", "Here for the wifi and the silence. (Tới vì wifi và sự yên tĩnh.)"]),
]
SO = sum(len(x[2]) for x in CAP); assert SO == 48 == len({c for x in CAP for c in x[2]})
VIEC = ["<b>Đọc một chương sách.</b> Chỉ một chương thôi, đọc hết thì tự thưởng thêm cái bánh.",
 "<b>Viết một tấm thiệp cho bạn cũ.</b> Ghi luôn “mình đang ngồi quán, tự nhiên nhớ bạn”.",
 "<b>Dọn hình trong điện thoại.</b> Bắt đầu từ mấy chục tấm chụp màn hình không nhớ để làm gì.",
 "<b>Vẽ ly nước trước mặt.</b> Vẽ xấu cũng được, ly nước không giận.",
 "<b>Ghi ba việc của tuần tới.</b> Ba thôi, đừng ghi mười.",
 "<b>Nghe trọn một album.</b> Không chuyển bài giữa chừng.",
 "<b>Đoán nghề người qua đường.</b> Đoán trong đầu, không cần kiểm chứng.",
 "<b>Học mười từ mới.</b> Món nào trong thực đơn có tiếng nước ngoài thì tính luôn.",
 "<b>Viết thư cho mình một năm sau.</b> Có <a href=\"/bai-viet/thu-gui-ban-than-1-nam-sau/\">20 câu hỏi gợi ý</a> nếu bí.",
 "<b>Không làm gì hết.</b> Úp điện thoại xuống mười phút, coi mây hoặc coi xe."]
bai = dict(slug="di-ca-phe-mot-minh", chum="thu-postcard", ngay="2026-12-29", img=THE, nut="Đi cà phê một mình",
  nho="images/hot/di-ca-phe-mot-minh-nho.jpg", anh=("images/hot/di-ca-phe-mot-minh.jpg", "Bookcard Đi cà phê một mình: capybara Tắc ngồi trong quán đêm mưa, mặt sau là hoá đơn bàn 1", 1200, 630),
  tt="Đi cà phê một mình làm gì? 48 caption hài",
  title="Đi cà phê một mình làm gì cho đỡ quê? 10 việc và 48 caption hài",
  desc="Đi cà phê một mình làm gì? 10 việc nhỏ để không thấy quê, cách chọn bàn, gọi món và 48 caption đi cà phê một mình hài hước, có cả tiếng Anh kèm nghĩa.",
  lead="Đi cà phê một mình, bạn có thể đọc một chương sách, viết một tấm thiệp, dọn hình trong điện thoại, hoặc ngồi không làm gì. Muốn đỡ thấy quê thì chọn bàn nhỏ sát tường hay cửa sổ, gọi món trước rồi hãy ngồi, và mang theo một việc nhỏ để tay có cái làm. Dưới đây là 10 việc gợi ý và 48 caption hài để đăng kèm ảnh ly nước.",
  tk=["đi cà phê một mình", "đi cà phê một mình làm gì", "caption đi cà phê một mình", "caption cà phê một mình hài hước", "stt cafe một mình", "caption cà phê tiếng Anh ngắn", "cap đi cafe một mình", "bookcard cà phê"],
  than=f"""<h2>Đi cà phê một mình có kỳ không?</h2>
<p>Không. Khoảnh khắc ngại nhất thường chỉ dài vài giây: lúc nhân viên hỏi “bạn đi mấy người?”. Trả lời “dạ một” là xong. Sau đó ai cũng bận với ly nước và câu chuyện của họ, ít ai để ý bạn ngồi mấy mình.</p>
<p>Mấy lý do nhiều người thích đi một mình: khỏi chờ ai, khỏi thống nhất quán, ngồi bao lâu tuỳ mình, và có một khoảng yên giữa ngày.</p>
<h2>10 việc để làm khi đi cà phê một mình</h2>
{OL(VIEC)}
<h2>Chọn bàn, gọi món sao cho thoải mái?</h2>
<table class="xuong"><thead><tr><th>Bạn muốn</th><th>Nên ngồi</th><th>Nên mang theo</th></tr></thead><tbody>
<tr><td><b>Đọc sách</b></td><td>Bàn nhỏ sát cửa sổ, có đèn</td><td>Sách, thẻ kẹp sách</td></tr>
<tr><td><b>Làm bài, làm việc</b></td><td>Bàn gần ổ điện, xa lối đi</td><td>Dây sạc, tai nghe</td></tr>
<tr><td><b>Ngồi ngắm</b></td><td>Ghế quay ra đường</td><td>Không cần gì</td></tr>
<tr><td><b>Đỡ ngại</b></td><td>Góc tường, lưng dựa tường</td><td>Một cuốn sổ</td></tr></tbody></table>
<p>Vài phép lịch sự nhỏ: quán đông thì chừa bàn bốn cho nhóm, ngồi lâu thì gọi thêm một món, nghe nhạc bằng tai nghe. Cần rời bàn thì mang theo điện thoại và ví. Bạn nào còn đi học nhớ nhắn người nhà mình đang ngồi ở đâu.</p>
<h2>48 caption đi cà phê một mình, hài hước</h2>
{HINH("caption-ca-phe-vui", "Bốn caption cà phê một mình hài hước viết trên ly: Bàn cho một người drama thì nhiều người; Không cô đơn chỉ là cả nhóm bận hết; Đi một mình khỏi chờ; Laptop mở cho có", 1000, 640)}
<p>Các câu do Buổi Trưa Hè tự viết, bạn chép về đăng thoải mái.</p>
{MUC(CAP)}
<h2>Chuyện của Tắc: hoá đơn bàn 1</h2>
<p>Tắc là chú capybara đội trái quýt của Buổi Trưa Hè. Một tối mưa, Tắc đi cà phê một mình. Nhân viên hỏi đi mấy người, Tắc giơ một ngón, hơi quê. Tắc gọi cà phê sữa, mở laptop cho có, rồi lỡ nghe bàn bên chia tay nên gọi thêm một ly ngồi nghe tiếp. Lúc tính tiền, tờ hoá đơn ghi thế này:</p>
<blockquote>Đi mấy người? 1, hơi quê<br>Cà phê sữa: 1 ly<br>Mở laptop cho có: 2 tiếng<br>Hóng bàn bên: miễn phí<br>Bàn bên chia tay: +1 ly<br>Không ai réo tên: vô giá<br><b>Tổng: 1 mình mà vui!</b></blockquote>
{HINH("di-ca-phe-mot-minh-the", "Bookcard Đi cà phê một mình hai mặt: mặt trước Tắc ôm ly cà phê trong quán, mặt sau là Hoá đơn bàn 1", 1050, 824)}
<p>Câu chuyện này nằm trọn trên một tấm thẻ hai mặt do shop vẽ tay. Bạn kẹp vào sách mang ra quán, hoặc tặng người bạn hay đi một mình.</p>
{UL([f'<b><a href="{UOC}">Bookcard “Đi cà phê một mình”</a>:</b> đặt trước qua fanpage, giá <b>[[gia:{THE}]]</b> mỗi thẻ, bằng giá thẻ lời chúc của shop.', f"<b>[[sp:{BMN}|Bookmark nhựa cứng]]:</b> kẹp sách khi đọc ở quán, giá <b>[[gia:{BMN}]]</b> trên Shopee.", '<b><a href="/bai-viet/bookcard-vui/">45 câu ghi lên bookcard</a>:</b> nếu bạn muốn tự làm một tấm.'])}
<p>Giá ghi nhận ngày [[ngay]].</p>
<p><a class="btn" href="{UOC}">Xem thẻ Đi cà phê một mình</a></p>""",
  faq=[("Đi cà phê một mình nên làm gì?", "Chọn một việc nhỏ: đọc một chương sách, viết một tấm thiệp, dọn hình trong điện thoại, ghi ba việc của tuần tới, hoặc chỉ ngồi nhìn ra đường. Không làm gì cũng là một cách đi cà phê."),
   ("Đi cà phê một mình có bị coi là cô đơn không?", "Không. Ở một mình là đang không đi cùng ai, còn cô đơn là một cảm giác. Nhiều người đi một mình vì muốn yên, tiện giờ hoặc cần tập trung."),
   ("Caption đi cà phê một mình nào hài hước?", "Vài câu ngắn: “Bàn cho một người, drama thì nhiều người”, “Đi một mình khỏi chờ đứa nói sắp tới rồi”, “Laptop mở cho có, tai thì mở thật”, “Chia tiền dễ ghê: chia một”."),
   ("Caption cà phê một mình tiếng Anh viết gì?", "Bạn có thể dùng “Table for one, please” (cho mình bàn một người), “Solo, not lonely” (một mình, không cô đơn) hoặc “My plus one is iced coffee” (người đi cùng mình là cà phê đá)."),
   ("Ngồi quán một mình bao lâu thì được?", "Tuỳ quán, không có mức chung. Nếu ngồi lâu, bạn gọi thêm một món và nhường bàn lớn khi quán đông. Quán có ghi quy định thì theo quy định đó."),
   ("Mua thẻ Đi cà phê một mình ở đâu?", "Thẻ do Buổi Trưa Hè tự vẽ, bán theo hình thức đặt trước. Bạn chọn mẫu ở trang Thẻ chúc may mắn vẽ tay trên buoitruahe.shop rồi nhắn fanpage để đặt.")])
BAI_CA_PHE = [bai]
