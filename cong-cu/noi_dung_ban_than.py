"""Nhóm bài sinh nhật (../../KE-HOACH-LOI-CHUC-SINH-NHAT.md). Bài 1: thiệp sinh nhật viết tay cho bạn thân. Hình: ../../thiet-ke-the-de-bong/hinh_bai_ban_than.py."""
from noi_dung_hot import UL, OL, BT
SN = "43437497763"; A = "images/sinh-nhat/"
H = lambda t, alt, w, h: f'<img class="anh-rong" src="/{A}{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
MAU = lambda ds: "".join(f"<h3>{t}</h3><p>{m}</p><blockquote>{'<br>'.join(d)}</blockquote>" for t, m, d in ds)
NGAN = [
 ("Mẫu 1: nhắc chuyện cũ", "Hợp với bạn học chung lâu năm.", ["Gửi Bi,", "Nhớ hồi lớp mười mượn tui cục gôm, giờ chưa trả.", "Tuổi mới chúc bà ngủ đủ, đi biển được một lần, và trả tui cục gôm.", "Thương, dù bà hay trễ. Na"]),
 ("Mẫu 2: cảm ơn", "Khi năm qua bạn ấy đỡ mình nhiều.", ["Gửi Vy,", "Năm nay tao gọi mày lúc mười một giờ đêm chắc cũng chục lần, lần nào mày cũng bắt máy.", "Chúc mày tuổi mới có người bắt máy cho mày y như vậy.", "Người đó là tao nha. Linh"]),
 ("Mẫu 3: ba dòng là đủ", "Dành cho người ít nói.", ["Khánh,", "Thêm một tuổi, thêm một năm làm bạn. Vậy là lời rồi.", "Sinh nhật vui. Tú"]),
 ("Mẫu 4: bạn thân khác giới", "Thân mà không gây hiểu lầm.", ["Gửi thằng bạn tốt nhất của tui,", "Cảm ơn ông vì đã nghe tui than mà không khuyên câu nào.", "Chúc ông tuổi mới công việc suôn, đá banh không trật chân.", "Bạn của ông, My"]),
 ("Mẫu 5: bạn ở xa", "Gửi bưu điện hoặc chụp hình gửi trước.", ["Hà ơi,", "Năm nay không ngồi ăn bánh với bà được, nên tui viết thiệp cho bà đọc lúc ăn một mình.", "Chúc bà bên đó có người nhắc mặc áo ấm.", "Về là tui bù một cái bánh. Trang"]),
 ("Mẫu 6: tặng kèm món quà nhỏ", "Kẹp vào sách, ly, móc khoá.", ["Gửi Ngân,", "Quà nhỏ thôi, vì tiền tui để dành đi ăn với bà.", "Chúc bà tuổi mới cái gì cũng vừa: vừa đủ tiền, vừa đủ vui, vừa đủ lười.", "Phương"]),
]
BUA = [
 ("Mẫu 7: giấy báo tăng tuổi", "Viết kiểu thông báo nghiêm túc.", ["THÔNG BÁO", "Kính gửi: đương sự Bảo", "Hệ thống ghi nhận bạn vừa cộng thêm 1 tuổi. Giao dịch không hoàn lại.", "Mọi thắc mắc xin liên hệ cái gương."]),
 ("Mẫu 8: bảng tổng kết năm", "Thay bằng chuyện thật của hai đứa.", ["Tổng kết năm qua của Thảo:", "Đi trễ: 48 lần. Nói “sắp tới rồi” khi còn ở nhà: 48 lần.", "Bỏ bạn: 0 lần.", "Kết luận: gia hạn tình bạn thêm một năm."]),
 ("Mẫu 9: hợp đồng", "Chừa chỗ cho bạn ấy ký.", ["Điều 1: Người có sinh nhật bao trà sữa.", "Điều 2: Người viết thiệp được chọn món.", "Điều 3: Không đọc kỹ điều 1 thì coi như đã đồng ý.", "Ký tên: ……"]),
 ("Mẫu 10: lời chúc có điều kiện", "Ngắn, đọc xong là cười.", ["Chúc mày giàu.", "Giàu rồi nhớ tao.", "Quên tao thì xem lại câu đầu."]),
 ("Mẫu 11: khen mà như không", "Chỉ dùng khi chắc bạn ấy hợp kiểu đùa này.", ["Gửi đứa bạn tui không chọn được, vì hồi đó cô xếp chỗ.", "Cảm ơn cô.", "Sinh nhật vui nha, đồ được xếp cạnh tui."]),
 ("Mẫu 12: đánh giá sản phẩm", "Viết như đánh giá hàng trên mạng.", ["Bạn thân, đã dùng 7 năm.", "Ưu điểm: bền, biết giữ bí mật, ăn gì cũng được.", "Nhược điểm: nói “ăn gì cũng được” rồi chê.", "Sẽ tiếp tục dùng. Năm sao."]),
]
DAI = [
 ("Mẫu 13: thư dài cho bạn thân nhiều năm", "Khoảng một trang giấy. Thay các chỗ … bằng chuyện của bạn.", ["Gửi …,", "Tui định viết ngắn thôi, mà ngồi nhớ lại thấy chuyện tụi mình dài quá.", "Hồi mới quen, tui tưởng bà khó tính. Tới hôm … tui mới biết bà chỉ ngại người lạ. Từ bữa đó tới giờ, chuyện vui tui kể bà trước, chuyện buồn cũng vậy.", "Năm qua có lúc bà mệt mà không nói. Tui biết, vì bà trả lời tin nhắn bằng đúng một chữ “ừ”. Lần sau cứ nói thẳng là mệt, tui qua ngồi chung, khỏi cần kể gì hết.", "Tuổi mới tui chúc bà ba chuyện: ngủ đủ, có một việc bà thích làm mỗi ngày, và … Còn lại từ từ tính.", "Cảm ơn bà đã ở lại tới bây giờ.", "…, ngày …"]),
 ("Mẫu 14: thư cho bạn lâu rồi không gặp", "Khi hai đứa ít nói chuyện mà vẫn quý nhau.", ["Chào …,", "Lâu rồi tụi mình không nói chuyện đàng hoàng. Không có gì giận nhau hết, chỉ là đứa nào cũng bận.", "Hôm nay sinh nhật bạn, mình tự nhiên nhớ cái lần … rồi ngồi cười một mình.", "Mình không biết dạo này bạn sao, nên chỉ chúc bạn bình yên và có người ngồi ăn cơm cùng.", "Bữa nào rảnh, nhắn mình một chữ “cà phê” là mình ra.", "…, ngày …"]),
 ("Mẫu 15: thư làm hoà nhân sinh nhật", "Nói lỗi của mình trước, đừng kể lỗi của bạn.", ["Gửi …,", "Mình nghĩ hoài không biết có nên viết không, rồi thấy không viết thì tiếc hơn.", "Bữa đó mình nói hơi quá. Mình xin lỗi.", "Sinh nhật bạn mình không muốn thiếu lời chúc này: chúc bạn tuổi mới vui, dù tụi mình đã làm hoà hay chưa.", "Bánh kem bạn cứ ăn trước. Chừa mình một miếng nếu bạn hết giận.", "…, ngày …"]),
 ("Mẫu 16: thư cho học sinh tiểu học", "Câu ngắn, dễ chép. Em đổi tên và chuyện cho đúng bạn mình.", ["…, ngày … tháng … năm …", "Bạn … thân mến,", "Hôm nay là sinh nhật bạn. Mình chúc bạn tuổi mới vui vẻ, khoẻ mạnh và học giỏi.", "Mình nhớ nhất hôm bạn cho mình mượn áo mưa. Nhờ bạn mà mình không bị ướt. Cảm ơn bạn nhiều lắm!", "Mình vẽ tặng bạn một chiếc bánh kem ở góc thiệp. Mong chúng mình chơi với nhau thật lâu.", "Bạn của bạn,", "…"]),
]
assert len(NGAN+BUA+DAI) == 16
bai = dict(slug="thiep-sinh-nhat-viet-tay-cho-ban-than", chum="sinh-nhat", ngay="2026-12-29", img=SN, nut="Thiệp viết tay cho bạn thân",
  nho=A+"thiep-viet-tay-ban-than-nho.jpg", anh=(A+"thiep-viet-tay-ban-than.jpg", "Thiệp sinh nhật viết tay cho bạn thân: mặt trước Tắc và dê Bông đội mũ tiệc bên bánh kem, mặt sau là lời chúc viết tay", 1200, 630),
  tt="Thiệp sinh nhật viết tay cho bạn thân: 16 mẫu",
  title="Thiệp sinh nhật viết tay cho bạn thân: 16 mẫu ngắn, dài, bựa để chép",
  desc="16 mẫu thiệp sinh nhật viết tay cho bạn thân: mẫu ngắn, mẫu bựa, thư dài, thư làm hoà. Kèm cách viết trong 10 phút và 4 kiểu trang trí thiệp dễ vẽ.",
  lead="Thiệp sinh nhật viết tay cho bạn thân nên có ba thứ: một chuyện chỉ hai đứa biết, một lời chúc cụ thể và cách xưng hô y như ngày thường. Viết ba đến năm câu là vừa một tấm thiệp. Dưới đây là 16 mẫu viết sẵn trọn vẹn để bạn đổi tên rồi chép: 6 mẫu ngắn, 6 mẫu bựa và 4 lá thư dài.",
  tk=["thiệp sinh nhật viết tay", "thiệp sinh nhật cho bạn thân", "mẫu thiệp sinh nhật viết tay", "cách viết thiệp sinh nhật cho bạn thân", "thư chúc mừng sinh nhật bạn thân", "lời chúc sinh nhật bạn thân bựa", "trang trí thiệp sinh nhật viết tay", "thư tay chúc mừng sinh nhật bạn thân"],
  than=f"""<h2>Chọn nhanh: bạn thân kiểu nào thì chép mẫu nào?</h2>
<table class="xuong"><thead><tr><th>Bạn của bạn</th><th>Chép mẫu</th><th>Nên tránh</th></tr></thead><tbody>
<tr><td><b>Thích đùa</b></td><td>Mẫu 7 đến 12</td><td>Đùa về cân nặng, ngoại hình</td></tr>
<tr><td><b>Dễ xúc động</b></td><td>Mẫu 2, mẫu 13</td><td>Viết quá trang trọng</td></tr>
<tr><td><b>Khác giới</b></td><td>Mẫu 4</td><td>Câu dễ hiểu lầm là tỏ tình</td></tr>
<tr><td><b>Ở xa</b></td><td>Mẫu 5, mẫu 14</td><td>Trách bạn ít liên lạc</td></tr>
<tr><td><b>Đang giận nhau</b></td><td>Mẫu 15</td><td>Kể lại ai đúng ai sai</td></tr></tbody></table>
{H("thiep-viet-tay-ban-than-mau", "Mẫu thiệp sinh nhật viết tay cho bạn thân: mặt trước ghi Già rồi mà vui, mặt sau viết Gửi Bi, nhớ hồi lớp mười mượn tui cục gôm giờ chưa trả", 1050, 824)}
<p>Hình trên là ví dụ do Buổi Trưa Hè vẽ để bạn hình dung mặt trước và mặt viết, có thể vẽ theo.</p>
<h2>Mẫu thiệp sinh nhật viết tay ngắn cho bạn thân</h2>
<p>Các mẫu trong bài do shop tự viết, tên người là tên ví dụ. Bạn đổi tên và chuyện cho đúng là dùng được.</p>
{MAU(NGAN)}
<h2>Lời chúc sinh nhật bạn thân bựa, viết thành cả tấm thiệp</h2>
<p>Đùa về chuyện bạn ấy cũng hay tự đùa. Con số trong mẫu là nói vui, bạn thay bằng chuyện thật của hai đứa.</p>
{MAU(BUA)}
<h2>Thư chúc mừng sinh nhật bạn thân dài</h2>
<p>Thư dài thì viết ra giấy riêng rồi gấp bỏ vào bao, để tấm thiệp chỉ ghi một câu.</p>
{MAU(DAI)}
<p>Muốn viết thư không vì dịp nào, xem <a href="/bai-viet/viet-thu-tay-cho-ban-than/">cách viết thư tay cho bạn thân</a>.</p>
<h2>Cách viết thiệp sinh nhật cho bạn thân trong 10 phút</h2>
{OL(["<b>Nhớ một chuyện (3 phút).</b> Mở hình cũ hoặc tin nhắn cũ, chọn một chuyện làm bạn cười.", "<b>Viết nháp (3 phút).</b> Một câu nhắc chuyện, một câu chúc, một câu đùa.", "<b>Đọc thành tiếng (1 phút).</b> Câu nào không giống giọng bạn thì bỏ.", "<b>Chép vào thiệp (3 phút).</b> Viết chậm, chừa lề, ký tên và ghi ngày."])}
<p>Bí ý thì trả lời một trong ba câu: lần gần nhất hai đứa cười đau bụng là khi nào? Bạn ấy hay nói câu gì? Năm qua bạn ấy giúp mình việc gì?</p>
<h2>Trang trí thiệp sinh nhật viết tay: 4 kiểu dễ vẽ</h2>
{H("trang-tri-thiep-sinh-nhat", "Bốn kiểu trang trí thiệp sinh nhật viết tay dễ vẽ: dây cờ, bánh kem hai tầng, chùm bong bóng, hoa ở góc thiệp", 1000, 640)}
{UL(["<b>Dây cờ:</b> vẽ một đường cong, treo các tam giác nhỏ, mỗi lá một màu.", "<b>Bánh kem:</b> hai hình chữ nhật chồng lên nhau, ba cây nến ở trên.", "<b>Bong bóng:</b> ba hình bầu dục, dây chụm về một điểm.", "<b>Hoa ở góc:</b> năm chấm tròn quanh một chấm vàng, vẽ ở hai góc đối nhau để chừa chỗ viết."])}
<p>Viết chữ trước, vẽ sau. Để mực khô hẳn rồi mới tô màu cho khỏi lem.</p>
<h2>Thiệp in sẵn để viết tay</h2>
<p>Không muốn vẽ thì mua tấm có hình sẵn, bạn chỉ lo phần viết:</p>
{UL([f"<b>[[sp:{SN}|Thiệp sinh nhật dễ thương]]:</b> mẫu “Háp bi new tuổi” hợp bạn thân thích đùa, giá <b>[[gia:{SN}]]</b> trên Shopee.", f"<b>[[sp:{BT}|Bao thư trắng A6]]:</b> để đựng thư dài, giá <b>[[gia:{BT}]]</b>.", '<b><a href="/thiet-ke-thiep/sinh-nhat/">Thiệp sinh nhật online miễn phí</a>:</b> khi hôm nay đã là sinh nhật, làm rồi gửi qua Zalo.'])}
<p>Giá ghi nhận ngày [[ngay]]. Cần lời chúc cho người yêu, bố mẹ, thầy cô, xem <a href="/bai-viet/thiep-sinh-nhat-de-thuong/">40 lời chúc sinh nhật theo người nhận</a>.</p>
<p><a class="btn" href="/san-pham/thiep-sinh-nhat/">Xem thiệp sinh nhật viết tay</a></p>""",
  faq=[("Viết gì trong thiệp sinh nhật cho bạn thân?", "Viết ba ý: nhắc một chuyện chỉ hai đứa biết, chúc một điều cụ thể, rồi thêm một câu đùa quen thuộc. Ví dụ: “Nhớ hồi lớp mười mượn tui cục gôm, giờ chưa trả. Tuổi mới chúc bà ngủ đủ, đi biển được một lần, và trả tui cục gôm.”"),
   ("Lời chúc sinh nhật bạn thân bựa mà không mất lòng?", "Đùa về thói quen bạn ấy cũng tự nhận, như đi trễ hay nói “ăn gì cũng được”. Tránh ngoại hình, cân nặng, tiền bạc và chuyện tình cảm đang buồn."),
   ("Thiệp sinh nhật viết tay nên dài bao nhiêu?", "Ba đến năm câu là vừa một tấm thiệp nhỏ. Muốn viết dài hơn thì viết ra giấy riêng, gấp lại và bỏ chung bao thư."),
   ("Chữ xấu có nên viết tay không?", "Nên. Bạn thân nhận ra nét chữ của bạn, và đó là phần riêng của tấm thiệp. Viết chậm, chữ to hơn thường ngày một chút là dễ đọc."),
   ("Viết thiệp cho bạn thân khác giới thế nào để không hiểu lầm?", "Gọi rõ là bạn, cảm ơn một việc cụ thể, chúc công việc hoặc sở thích. Tránh các câu như “mãi bên nhau” hay vẽ quá nhiều trái tim."),
   ("Không kịp mua thiệp thì làm sao?", "Gấp đôi một tờ giấy dày, vẽ bánh kem ở mặt trước rồi viết bên trong. Hoặc làm thiệp online miễn phí trên buoitruahe.shop và gửi qua Zalo.")])
BAI_BAN_THAN = [bai]
