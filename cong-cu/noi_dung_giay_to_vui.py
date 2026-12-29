"""Ba bài dẫn về nhóm đang lên hạng: đơn xin làm người yêu, phiếu quà tặng người yêu, giấy khen vui.
Được nối vào BAI_KHAC trong tao_trang.py. Hình: anh-bai-giay-to-vui/ve.py."""
from bo_bookmark import BO_GIAY, BO_PHIEU
GK = "51923217267"; TY = "40137522044"
MUA = f"https://shopee.vn/product/294236542/{GK}"
DON, PH = BO_GIAY["u"], BO_PHIEU["u"]
TD = "images/giay-to-vui/"
HINH = lambda t, alt, w, h: f'<img class="anh-rong" src="/{TD}{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
UL = lambda ds: "<ul>" + "".join(f"<li>{x}</li>" for x in ds) + "</ul>"
MUC = lambda ds: "".join(f"<h3>{t}</h3><p>{m}</p>{UL(c)}" for t, m, c in ds)
DON_MAU = lambda t, m, dong: f"<h3>{t}</h3><p>{m}</p><blockquote>{'<br>'.join(dong)}</blockquote>"
CHUM = dict(chum="giay-to-vui", ngay="2026-12-27")
def anh(slug, alt): return dict(nho=f"{TD}{slug}-nho.jpg", anh=(f"{TD}{slug}.jpg", alt, 1200, 630))

# ---------- 1. Đơn xin làm người yêu ----------
bai_don = dict(slug="don-xin-lam-nguoi-yeu", img=GK, nut="Đơn xin làm người yêu", **CHUM,
  **anh("don-xin-lam-nguoi-yeu", "Thiệp đơn xin làm người yêu của Buổi Trưa Hè, có chỗ điền tên và con dấu Xin duyệt hình trái tim"),
  tt="Đơn xin làm người yêu: 6 mẫu dễ thương để chép",
  title="Đơn xin làm người yêu: 6 mẫu dễ thương, hài hước để chép và cách viết",
  desc="6 mẫu đơn xin làm người yêu dễ thương, hài hước để chép tay hoặc gửi tin nhắn cho crush, cách viết trong 5 phần, câu trả lời duyệt đơn và thiệp in sẵn.",
  lead="Đơn xin làm người yêu là lời tỏ tình viết theo kiểu một lá đơn: có kính gửi, tên người làm đơn, lý do, lời hứa và chỗ ký. Bạn chép một trong 6 mẫu dưới đây, đổi tên và thêm một lý do thật của riêng mình là gửi được. Muốn có bản in sẵn chỉ việc điền, shop có thiệp đơn xin làm người yêu giá 22.000₫.",
  tk=["đơn xin làm người yêu", "mẫu đơn xin làm người yêu", "đơn xin làm người yêu hài hước", "đơn xin làm người yêu dễ thương", "đơn xin làm bạn gái", "đơn xin làm bạn trai", "tỏ tình bằng đơn", "thiệp tỏ tình crush"],
  than=f"""<h2>Chọn nhanh: tặng ai thì dùng mẫu nào?</h2>
<table class="xuong"><thead><tr><th>Bạn muốn gửi</th><th>Mẫu hợp</th><th>Cách gửi</th></tr></thead><tbody>
<tr><td>Crush, chưa thân lắm</td><td>Mẫu 1, ngắn và nhẹ</td><td>Tin nhắn hoặc thiệp</td></tr>
<tr><td>Bạn thân đang thích thầm</td><td>Mẫu 2, hài hước</td><td>Thiệp, đưa tận tay</td></tr>
<tr><td>Người đang tìm hiểu</td><td>Mẫu 3 hoặc mẫu 4</td><td>Viết tay</td></tr>
<tr><td>Người yêu cũ, muốn quay lại</td><td>Mẫu 5</td><td>Viết tay, không gửi dồn dập</td></tr>
<tr><td>Người yêu, vợ, chồng</td><td>Mẫu 6, xin gia hạn</td><td>Thiệp kẹp quà</td></tr></tbody></table>
<h2>Đơn xin làm người yêu gồm những phần nào?</h2>
{HINH("don-da-dien", "Ví dụ đơn xin làm người yêu đã điền: kính gửi bạn Linh lớp bên, người làm đơn là Minh, lý do khác là bạn cười đẹp", 1000, 709)}
<p>Hình trên là ví dụ đã điền, tên trong đơn là tên đặt cho vui. Một lá đơn đủ ý có năm phần:</p>
<ol><li><b>Kính gửi:</b> tên người nhận, kèm một chi tiết chỉ hai người hiểu.</li>
<li><b>Người làm đơn:</b> tên bạn. Có thể thêm “nghề nghiệp: người hay nhìn bạn”.</li>
<li><b>Lý do:</b> một đến ba lý do, trong đó phải có một lý do thật.</li>
<li><b>Lời hứa:</b> chỉ hứa điều làm được, ví dụ trả lời tin nhắn trong ngày.</li>
<li><b>Ký tên và chỗ để duyệt:</b> chừa ô “Đồng ý” và “Cho suy nghĩ thêm”.</li></ol>
<h2>6 mẫu đơn xin làm người yêu để chép</h2>
<p>Chỗ có dấu ba chấm là chỗ bạn điền. Các mẫu do Buổi Trưa Hè tự viết, bạn cứ sửa cho giống cách mình nói chuyện.</p>
{DON_MAU("Mẫu 1: ngắn gọn, gửi crush qua tin nhắn", "Đọc xong trong mười giây, người nhận không bị áp lực.", ["<b>ĐƠN XIN LÀM NGƯỜI YÊU</b>", "Kính gửi: …", "Mình tên là …, làm đơn này xin được đi cạnh bạn lâu hơn một chút.", "Lý do: hôm nào gặp bạn, hôm đó tự nhiên vui.", "Bạn chưa cần trả lời liền. Đơn này không có hạn chót.", "Người làm đơn: …"])}
{DON_MAU("Mẫu 2: hài hước, gửi người hay đùa với mình", "Càng nghiêm trang ở đầu thì đoạn sau càng buồn cười.", ["<b>ĐƠN ỨNG TUYỂN VỊ TRÍ NGƯỜI YÊU</b>", "Kính gửi: Ban tuyển chọn, tức là bạn …", "Tôi tên là …, hiện đang độc thân toàn thời gian.", "Kinh nghiệm: nghe kể chuyện dài, chờ thay đồ lâu, nhường miếng cuối cùng.", "Mức lương mong muốn: một cái nắm tay mỗi tuần.", "Tôi có thể bắt đầu công việc ngay hôm nay.", "Ứng viên ký tên: …"])}
{DON_MAU("Mẫu 3: đơn xin làm bạn trai", "Viết cho bạn nữ. Lời hứa cụ thể đáng tin hơn lời hứa lớn.", ["<b>ĐƠN XIN LÀM BẠN TRAI</b>", "Kính gửi em …", "Anh tên là …, đã để ý em từ hôm …", "Anh xin nhận các việc sau: chở em đi, đưa em về, nhớ em không ăn được món gì.", "Anh không hứa điều to tát. Anh hứa hôm nào em buồn thì anh có mặt.", "Mong em xem xét.", "Người làm đơn: …"])}
{DON_MAU("Mẫu 4: đơn xin làm bạn gái", "Viết cho bạn nam. Con gái ngỏ lời trước cũng dễ thương.", ["<b>ĐƠN XIN LÀM BẠN GÁI</b>", "Kính gửi anh …", "Em tên là …. Chờ anh ngỏ lời lâu quá nên em làm đơn trước.", "Lý do: anh hiền, anh nghe em nói hết câu, và anh nhớ em thích uống gì.", "Em cam kết giận không quá một ngày.", "Anh đồng ý thì tối nay chở em đi ăn nha.", "Người làm đơn: …"])}
{DON_MAU("Mẫu 5: đơn xin quay lại với người yêu cũ", "Nói rõ mình đã sai chỗ nào. Người ấy không trả lời thì dừng, đừng gửi thêm.", ["<b>ĐƠN XIN BẮT ĐẦU LẠI</b>", "Kính gửi: …", "Tôi tên là …, từng làm bạn buồn vì …", "Tôi đã nghĩ kỹ và thấy mình sai ở chỗ …", "Nếu bạn còn muốn nói chuyện, tôi xin một buổi cà phê, không hơn.", "Nếu không, tôi vẫn cảm ơn quãng thời gian đã có.", "Người làm đơn: …"])}
{DON_MAU("Mẫu 6: đơn xin gia hạn hợp đồng yêu", "Dành cho người đang yêu hoặc vợ chồng, hợp ngày kỷ niệm và Valentine.", ["<b>ĐƠN XIN GIA HẠN HỢP ĐỒNG YÊU</b>", "Kính gửi: …", "Hợp đồng yêu của chúng ta bắt đầu từ ngày …, nay tôi xin gia hạn thêm một năm.", "Trong năm qua tôi đã: đi ăn trễ … lần, xin lỗi … lần, thương bạn mỗi ngày.", "Điều khoản bổ sung: mỗi tháng có một buổi chỉ hai đứa, không cầm điện thoại.", "Bên xin gia hạn: …"])}
<h2>20 lý do để điền vào đơn</h2>
<p>Lý do càng riêng càng hay. Nếu chưa nghĩ ra, bạn mượn một câu rồi sửa lại cho đúng người ấy.</p>
{MUC([
 ("Lý do dễ thương", "Hợp với crush và người đang tìm hiểu.", ["Thấy bạn là vui.", "Ăn gì cũng muốn chừa bạn một nửa.", "Bạn cười là mình quên đang nói gì.", "Trời mưa, mình lo bạn có mang áo mưa không.", "Mình lưu hết bài hát bạn từng khen hay.", "Bạn nhớ tên con mèo nhà mình.", "Đi với bạn, đường nào cũng gần."]),
 ("Lý do hài hước", "Hợp với người đã quen kiểu đùa của bạn.", ["Xe mình đang dư một chỗ ngồi sau.", "Mẹ hỏi hoài, mình hết câu trả lời rồi.", "Mua trà sữa hai ly được giảm giá.", "Mình cần người giữ giúp nửa phần bánh tráng trộn.", "Mình ngủ ngáy nhỏ, đã hỏi con mèo.", "Tài khoản xem phim đang trống một hồ sơ.", "Bạn nợ mình một nụ cười từ hôm trước."]),
 ("Lý do nghiêm túc", "Dùng khi bạn muốn người ấy biết mình không đùa.", ["Mình thấy yên tâm khi nói chuyện với bạn.", "Bạn tốt với cả những người không quen.", "Mình muốn cố gắng hơn từ khi biết bạn.", "Mình thích cách bạn lo cho gia đình.", "Bạn là người mình muốn kể đầu tiên khi có chuyện vui.", "Mình đã nghĩ kỹ, không phải nói vu vơ."]),
])}
<h2>Được gửi đơn thì trả lời, duyệt đơn thế nào?</h2>
<p>Bạn viết thẳng vào cuối đơn rồi đưa lại. Câu trả lời lịch sự quan trọng hơn câu trả lời hay.</p>
{UL(["<b>Đồng ý:</b> “Đã duyệt. Có hiệu lực từ tối nay, ứng viên có mặt lúc 7 giờ.”", "<b>Đồng ý, có đùa:</b> “Duyệt thử việc hai tháng, làm tốt thì ký dài hạn.”", "<b>Cần thời gian:</b> “Đơn đã nhận. Cho mình suy nghĩ thêm vài hôm nha.”", "<b>Từ chối nhẹ:</b> “Cảm ơn bạn đã nói thật. Mình quý bạn như một người bạn, mong mình vẫn chào nhau.”"])}
<h2>Khi nào nên đưa đơn, đưa thế nào?</h2>
<ul><li><b>Chọn lúc chỉ có hai người.</b> Đừng đưa trước đám đông, người nhận sẽ khó nói thật.</li>
<li><b>Đưa kèm một món nhỏ</b> như ly nước, viên kẹo hoặc <a href="{PH}">phiếu quà “Chở đi ăn”</a>.</li>
<li><b>Dịp gần:</b> Valentine là Chủ nhật 14/2/2027, nhằm mùng 9 Tết. Chưa biết viết gì thêm, bạn xem <a href="/bai-viet/thiep-valentine-viet-gi/">40 lời chúc Valentine</a>.</li>
<li><b>Nếu bị từ chối,</b> cảm ơn một câu rồi thôi. Đơn vui thì kết thúc cũng nên nhẹ nhàng.</li></ul>
<h2>Thiệp đơn xin làm người yêu in sẵn</h2>
<img class="anh-rong" src="/images/thiep-giay-to-vui/don-xin-lam-nguoi-yeu.jpg" alt="Thiệp đơn xin làm người yêu in sẵn, có ba ô lý do để đánh dấu và hạt đậu đội nón lá cầm trái tim" width="1000" height="709" loading="lazy">
<p>Ngại chữ xấu hoặc muốn người ấy giữ lại lâu, bạn chọn <a href="{DON}#don-xin-lam-nguoi-yeu">thiệp đơn xin làm người yêu</a> do Buổi Trưa Hè tự vẽ, giá <b>22.000₫</b>. Thiệp có sẵn dòng “Kính gửi”, ba ô lý do và con dấu “Xin duyệt”, bạn chỉ điền tên và ký. Hình là bản thiết kế, màu in thật có thể hơi khác.</p>
<p>Cùng bộ còn có <a href="{DON}#bien-ban-lam-hoa">biên bản làm hoà</a>, <a href="{DON}#hop-dong-ban-than">hợp đồng bạn thân</a> và <a href="{DON}#phieu-be-ngoan">phiếu bé ngoan cho người lớn</a>. Bạn nhắn fanpage để đặt, shop in trong vòng 12 giờ sau khi bạn chốt đơn và thanh toán.</p>
<p><a class="btn" href="{DON}">Chọn thiệp và đặt trước</a></p>""",
  faq=[("Đơn xin làm người yêu viết như thế nào?", "Viết theo năm phần: kính gửi, tên người làm đơn, lý do, lời hứa và ký tên. Nên có ít nhất một lý do thật, chỉ riêng người ấy mới có."),
   ("Đơn xin làm người yêu ngắn gọn nhất là gì?", "Ví dụ: “Kính gửi …, mình tên là …, làm đơn này xin được đi cạnh bạn lâu hơn một chút. Lý do: hôm nào gặp bạn, hôm đó tự nhiên vui.”"),
   ("Nên gửi đơn qua tin nhắn hay đưa giấy?", "Mới quen thì gửi tin nhắn cho nhẹ. Đã thân thì đưa tờ giấy hoặc tấm thiệp viết tay, người nhận giữ lại được."),
   ("Đơn này có hiệu lực gì không?", "Không. Đây là lời tỏ tình viết cho vui, không phải giấy tờ hành chính. Người nhận luôn có quyền từ chối."),
   ("Mua đơn xin làm người yêu in sẵn ở đâu?", f'Buổi Trưa Hè có <a href="{DON}#don-xin-lam-nguoi-yeu">thiệp đơn xin làm người yêu</a> giá 22.000₫, đặt qua tin nhắn fanpage.'),
  ])

# ---------- 2. Phiếu quà tặng người yêu ----------
PHIEU = [
 ("Phiếu cho người yêu", "Chọn việc người ấy thật sự muốn, đừng chọn việc bạn thích.", ["Miễn giận một lần", "Ôm thật lâu, không hỏi lý do", "Chở đi ăn, người chở tự nghĩ quán", "Một buổi tối không ai cầm điện thoại", "Nắm tay suốt đoạn đường về", "Chọn phim, người kia không được chê", "Một tin nhắn dài bằng tay, không sao chép", "Đón tan làm vào ngày mưa", "Chụp ảnh cho tới khi ưng", "Được khóc mà không phải giải thích"]),
 ("Phiếu cho vợ, cho chồng", "Việc nhà là món quà được dùng nhiều nhất.", ["Rửa chén thay một bữa", "Ngủ nướng tới trưa Chủ nhật", "Trông con trọn một buổi chiều", "Một bữa sáng mang tới giường", "Đấm lưng mười lăm phút", "Đi chợ thay, mua đúng danh sách", "Một buổi cà phê với bạn, không ai gọi hỏi", "Lau nhà cả tuần", "Được cằn nhằn năm phút, người kia chỉ gật", "Về ngoại hoặc về nội, người kia lái xe"]),
 ("Phiếu cho bạn thân", "Phiếu vui, dễ đòi, dễ trả.", ["Khao trà sữa, ngồi tới khuya", "Nghe kể lể, không khuyên", "Đi mua đồ cùng, không than mỏi chân", "Giữ kín một bí mật", "Chở ra bến xe lúc sáng sớm", "Cho mượn áo mặc một lần", "Đi ăn cưới cùng cho đỡ lẻ", "Một lần được trả lời “ừ” thay lời xin lỗi", "Đọc giúp tin nhắn trước khi gửi crush", "Dọn phòng cùng một buổi"]),
 ("Phiếu cho ba mẹ, anh chị em", "Trẻ nhỏ tự vẽ phiếu tặng ba mẹ cũng rất hợp.", ["Rửa chén ba ngày liền", "Dạy lại cách dùng điện thoại, không gắt", "Chở đi khám, đi chùa, đi thăm bà con", "Nấu một bữa cơm trọn vẹn", "Gọi điện về mỗi tối trong một tuần", "Tưới cây thay cả tuần", "Nhường em chọn kênh", "Làm bài tập trước khi được nhắc", "Một buổi xem lại ảnh cũ cùng nhau", "Bóp vai trong lúc xem thời sự"]),
]
assert sum(len(x[2]) for x in PHIEU) == 40 and len({c for x in PHIEU for c in x[2]}) == 40
bai_phieu = dict(slug="phieu-qua-tang-nguoi-yeu", img="58023336755", nut="Phiếu quà tặng người yêu", **CHUM,
  **anh("phieu-qua-tang-nguoi-yeu", "Ba phiếu quà tặng người yêu của Buổi Trưa Hè: miễn giận một lần, ôm thật lâu và chở đi ăn"),
  tt="Phiếu quà tặng người yêu: 40 ý tưởng dễ thương",
  title="Phiếu quà tặng người yêu: 40 ý tưởng coupon tình yêu dễ thương và cách tự làm",
  desc="40 ý tưởng phiếu quà tặng người yêu, vợ chồng, bạn thân, ba mẹ: miễn giận, chở đi ăn, rửa chén. Cách tự làm coupon tình yêu và luật chơi để phiếu được dùng.",
  lead="Phiếu quà tặng người yêu, còn gọi là coupon tình yêu, là tấm thẻ nhỏ ghi một điều bạn hứa làm cho người ấy, như “Miễn giận một lần” hay “Chở đi ăn”. Người nhận giữ phiếu, khi cần thì đưa ra để đòi. Dưới đây là 40 ý tưởng chia theo người nhận, cách tự làm và 8 mẫu in sẵn giá 12.000₫ mỗi phiếu.",
  tk=["phiếu quà tặng người yêu", "coupon tình yêu", "love coupon tiếng việt", "phiếu yêu thương", "phiếu miễn giận", "phiếu quà tặng tự làm", "quà tự làm tặng người yêu", "quà valentine ý nghĩa rẻ"],
  than=f"""<h2>Chọn nhanh: tặng ai, bao nhiêu phiếu?</h2>
<table class="xuong"><thead><tr><th>Tặng ai</th><th>Nên có</th><th>Phiếu nên chọn trước</th></tr></thead><tbody>
<tr><td>Người yêu mới quen</td><td>1 đến 2 phiếu</td><td>Chở đi ăn</td></tr>
<tr><td>Yêu lâu, hay giận</td><td>4 phiếu</td><td>Miễn giận, Ôm thật lâu</td></tr>
<tr><td>Vợ, chồng</td><td>4 đến 8 phiếu</td><td>Rửa chén, Ngủ nướng</td></tr>
<tr><td>Bạn thân</td><td>1 đến 2 phiếu</td><td>Khao trà sữa, Nghe kể lể</td></tr></tbody></table>
<h2>40 ý tưởng phiếu quà để ghi</h2>
{MUC(PHIEU)}
<h2>Luật chơi để phiếu được dùng thật</h2>
<p>Phiếu quà hay bị bỏ quên trong ngăn kéo. Ghi rõ vài luật nhỏ vào một mẩu giấy kẹp kèm là người nhận sẽ dám đòi.</p>
<ol><li><b>Mỗi phiếu dùng một lần.</b> Dùng xong thì gạch chéo hoặc bấm một lỗ.</li>
<li><b>Có hạn vừa phải.</b> Ghi “dùng trước ngày …”, khoảng ba đến sáu tháng là hợp.</li>
<li><b>Báo trước một chút.</b> Việc nặng như trông con hay lái xe thì báo trước một ngày.</li>
<li><b>Được đổi phiếu.</b> Hôm đó không làm được thì hẹn lại, không được lờ đi.</li>
<li><b>Chỉ ghi điều làm được.</b> Một phiếu rửa chén làm thật vui hơn một lời hứa đi du lịch.</li></ol>
<h2>Cách tự làm phiếu quà tặng người yêu tại nhà</h2>
<ol><li>Cắt giấy bìa thành các tấm bằng nhau, cỡ vừa lòng bàn tay.</li>
<li>Viết chữ “PHIẾU” ở trên cùng, dưới là tên điều bạn hứa, viết to.</li>
<li>Vẽ một hình đơn giản: trái tim, cái chén, tô phở. Không vẽ được thì dán hình.</li>
<li>Chừa hai dòng “Tặng” và “Ký tên” ở dưới.</li>
<li>Bấm lỗ ở góc, xỏ dây thành một xấp, hoặc bỏ vào <a href="/san-pham/bao-thu-trang-a6/">bao thư A6</a> rồi viết tên người nhận bên ngoài.</li></ol>
<p>Thích làm đồ giấy, bạn xem thêm <a href="/bai-viet/do-handmade-de-lam/">các món handmade dễ làm</a>.</p>
<h2>8 mẫu phiếu quà in sẵn của Buổi Trưa Hè</h2>
<div class="bo-bm">{"".join(f'<a href="{PH}#{m}"><img src="/{BO_PHIEU["ab"]}{m}.jpg" alt="Phiếu quà {t}, thiết kế của Buổi Trưa Hè" width="540" height="860" loading="lazy"><b>{t}</b></a>' for m, t, *_ in BO_PHIEU["mau"])}</div>
<p>Shop tự vẽ tám mẫu, có sẵn chỗ ghi tên và ký. Giá <b>12.000₫ mỗi phiếu</b>, <b>bộ 4 phiếu 40.000₫</b>, <b>bộ 8 phiếu 75.000₫</b>, chọn mẫu tuỳ ý. Hình là bản thiết kế, màu in thật có thể hơi khác. Bạn nhắn fanpage để đặt, shop in trong vòng 12 giờ sau khi bạn chốt đơn và thanh toán.</p>
<p><a class="btn" href="{PH}">Chọn phiếu và đặt trước</a></p>
<h2>Tặng phiếu quà vào dịp nào, tặng kèm gì?</h2>
{UL(['<b>Valentine, Chủ nhật 14/2/2027:</b> kẹp phiếu trong <a href="/bai-viet/thiep-valentine-viet-gi/">thiệp Valentine</a>.', '<b>Sinh nhật:</b> tặng số phiếu tuỳ ý, kèm <a href="/bai-viet/thiep-sinh-nhat-de-thuong/">thiệp sinh nhật viết tay</a>.', f'<b>Tỏ tình:</b> đưa phiếu “Chở đi ăn” cùng <a href="/bai-viet/don-xin-lam-nguoi-yeu/">đơn xin làm người yêu</a>.', f'<b>Sau một trận giận:</b> phiếu “Miễn giận” đi với <a href="{DON}#bien-ban-lam-hoa">biên bản làm hoà</a>.'])}""",
  faq=[("Phiếu quà tặng người yêu là gì?", "Là tấm thẻ nhỏ ghi một điều bạn hứa làm cho người ấy, ví dụ miễn giận, chở đi ăn, rửa chén. Người nhận đưa phiếu ra thì bạn làm đúng điều đó."),
   ("Coupon tình yêu nên ghi gì?", "Ghi tên điều hứa, tên người nhận, chữ ký của bạn và hạn dùng. Ví dụ: “Miễn giận một lần. Tặng: Bống. Ký tên: Tí.”"),
   ("Nên tặng bao nhiêu phiếu?", "Mới quen thì một đến hai phiếu. Yêu lâu hoặc vợ chồng thì bốn đến tám phiếu, đủ dùng rải rác vài tháng."),
   ("Phiếu quà có đổi ra tiền được không?", "Không. Đây là lời hứa vui giữa hai người, không phải phiếu mua hàng và không đổi được tiền hay hàng ở shop."),
   ("Mua phiếu quà tặng người yêu in sẵn ở đâu?", f'Buổi Trưa Hè có <a href="{PH}">8 mẫu phiếu quà</a>, giá 12.000₫ mỗi phiếu, bộ 8 phiếu 75.000₫, đặt qua tin nhắn fanpage.'),
  ])

# ---------- 3. Giấy khen vui ----------
KHEN = [
 ("Giấy khen vui cho người yêu, vợ, chồng", "Khen đúng thói quen của người ấy thì buồn cười hơn.", ["Người yêu số 1, chưa có đối thủ", "Chiến sĩ thi đua nhường nhịn", "Vua lì xì trà sữa", "Bậc thầy xin lỗi trước", "Tay lái chở vợ an toàn", "Người nhớ đủ mọi ngày kỷ niệm", "Người rửa chén bền bỉ nhất nhà"]),
 ("Giấy khen vui cho bạn bè", "Hợp sinh nhật, chia tay lớp, họp nhóm.", ["Người đến trễ đúng giờ nhất", "Chuyên gia nói “sắp tới rồi” khi còn ở nhà", "Người giữ bí mật giỏi nhì nhóm", "Giải ăn hết phần của người khác", "Bạn thân bền hơn pin điện thoại", "Người trả lời tin nhắn sau ba ngày", "Giải cười to nhất rạp"]),
 ("Giấy khen vui cho đồng nghiệp", "Tránh đùa về lương, ngoại hình, tuổi tác.", ["Người cứu máy in nhiều lần nhất", "Chuyên gia rủ đi ăn trưa", "Người gửi tệp đúng bản cuối cùng", "Nụ cười đẹp nhất sáng thứ Hai", "Người tắt đèn về sau cùng", "Vua pha cà phê văn phòng", "Người họp ngắn gọn nhất"]),
 ("Giấy khen vui cho ba mẹ, con, học trò", "Khen sự cố gắng, đừng so với người khác.", ["Mẹ của năm, và mọi năm", "Ba sửa được mọi thứ trong nhà", "Bé tự mang giày giỏi", "Bé ăn hết rau trong chén", "Bạn nhỏ biết chia đồ chơi", "Học trò dám giơ tay phát biểu", "Người viết chữ nắn nót hơn tuần trước"]),
 ("Giấy khen tự tặng mình", "Tự khen mình một câu cũng được chứ.", ["Đã qua một năm không hề dễ", "Đã uống đủ nước hôm nay"]),
]
assert sum(len(x[2]) for x in KHEN) == 30 and len({c for x in KHEN for c in x[2]}) == 30
bai_khen = dict(slug="giay-khen-vui", img=GK, nut="Giấy khen vui", **CHUM,
  **anh("giay-khen-vui", "Bốn thiệp giấy khen vui: Thêm tuổi mới, Tốt nghiệp, Bạn giỏi và Tình yêu"),
  tt="Giấy khen vui: 30 danh hiệu hài hước, 5 mẫu lời",
  title="Giấy khen vui: 30 danh hiệu hài hước và 5 mẫu lời khen cho người yêu, bạn bè, đồng nghiệp",
  desc="30 danh hiệu giấy khen vui cho người yêu, bạn thân, đồng nghiệp, con và học trò, kèm 5 mẫu nội dung để chép, cách tự làm và thiệp giấy khen in sẵn.",
  lead="Giấy khen vui là tấm thiệp trình bày như giấy chứng nhận, trao cho người nhận một danh hiệu hài hước, ví dụ “Người yêu số 1” hay “Người đến trễ đúng giờ nhất”. Một tấm giấy khen vui cần bốn phần: tên danh hiệu, tên người nhận, lý do khen và người ký. Dưới đây là 30 danh hiệu, 5 mẫu lời để chép và thiệp in sẵn giá [[gia:51923217267]].",
  tk=["giấy khen vui", "giấy khen hài hước", "giấy khen người yêu", "mẫu giấy khen vui", "giấy chứng nhận vui", "giấy chứng nhận tình yêu", "giấy khen bạn thân", "giấy khen đồng nghiệp", "thiệp giấy khen"],
  than=f"""<h2>Chọn nhanh: tặng ai, danh hiệu nào?</h2>
<table class="xuong"><thead><tr><th>Tặng ai</th><th>Danh hiệu gợi ý</th><th>Thiệp in sẵn hợp</th></tr></thead><tbody>
<tr><td>Người yêu</td><td>Người yêu số 1, chưa có đối thủ</td><td>Giấy chứng nhận Tình yêu</td></tr>
<tr><td>Bạn có sinh nhật</td><td>Bạn thân bền hơn pin điện thoại</td><td>Giấy chứng nhận Thêm tuổi mới</td></tr>
<tr><td>Bạn vừa ra trường</td><td>Đã qua một năm không hề dễ</td><td>Giấy chứng nhận Tốt nghiệp</td></tr>
<tr><td>Đồng nghiệp, học trò</td><td>Người gửi tệp đúng bản cuối cùng</td><td>Giấy chứng nhận Bạn giỏi</td></tr></tbody></table>
<h2>30 danh hiệu giấy khen hài hước</h2>
{MUC(KHEN)}
<h2>5 mẫu lời giấy khen vui để chép</h2>
<p>Chỗ có dấu ba chấm là chỗ bạn điền.</p>
{DON_MAU("Mẫu giấy khen người yêu", "Dùng cho ngày kỷ niệm hoặc Valentine.", ["<b>GIẤY KHEN</b>", "Tặng: …", "Danh hiệu: Người yêu số 1, chưa có đối thủ.", "Đã có thành tích: nghe kể chuyện công ty mỗi tối mà chưa ngủ gật lần nào.", "Phần thưởng: một bữa tối tự chọn quán.", "Người khen ký tên: …"])}
{DON_MAU("Mẫu giấy khen bạn thân", "Đọc to trước nhóm bạn sẽ vui hơn.", ["<b>GIẤY KHEN</b>", "Hội đồng những người hay bị bắt chờ trao tặng: …", "Danh hiệu: Người đến trễ đúng giờ nhất.", "Thành tích: trễ mười lăm phút, đều đặn, chưa sai lần nào.", "Mong bạn đừng phát huy.", "Thay mặt nhóm: …"])}
{DON_MAU("Mẫu giấy khen đồng nghiệp", "Khen việc có thật, cả phòng cùng ký tên.", ["<b>GIẤY CHỨNG NHẬN</b>", "Trao cho: …", "Danh hiệu: Người cứu máy in nhiều lần nhất.", "Cảm ơn vì đã không bỏ mặc chúng tôi vào giờ in báo cáo.", "Phòng … đồng ký tên."])}
{DON_MAU("Mẫu giấy khen cho mẹ, cho ba", "Con nhỏ tự viết thì càng quý.", ["<b>GIẤY KHEN</b>", "Tặng mẹ …", "Danh hiệu: Mẹ của năm, và mọi năm.", "Thành tích: nhớ chỗ để đồ của cả nhà.", "Phần thưởng: con rửa chén ba ngày.", "Con ký tên: …"])}
{DON_MAU("Mẫu giấy khen cho bé, cho học trò", "Ghi rõ việc bé làm được, bé sẽ muốn làm tiếp.", ["<b>GIẤY KHEN</b>", "Khen bạn nhỏ …", "Đã tự mang giày, tự cất dép đúng chỗ suốt một tuần.", "Cô, ba mẹ rất vui vì con đã cố gắng.", "Ngày …, ký tên: …"])}
<h2>Cách tự làm giấy khen vui</h2>
<ol><li>Lấy một tờ giấy dày, kẻ khung hai đường, đường ngoài đậm hơn.</li>
<li>Viết “GIẤY KHEN” ở giữa, chữ to nhất trang.</li>
<li>Viết danh hiệu bằng màu khác để người nhận thấy ngay.</li>
<li>Ghi một thành tích cụ thể, có số càng vui: “trễ 15 phút”, “rửa chén 3 ngày”.</li>
<li>Vẽ một huy hiệu nhỏ ở góc, ký tên và ghi ngày.</li></ol>
<p><b>Lưu ý:</b> làm cho vui thì đừng dùng quốc huy, con dấu thật hay tên trường, tên cơ quan, để không ai nhầm với giấy khen chính thức.</p>
<h2>Thiệp giấy khen in sẵn, chỉ cần điền tên</h2>
<img class="anh-rong" src="/{TD}bon-giay-chung-nhan.jpg" alt="Bốn thiệp giấy khen vui đang bán: giấy chứng nhận Thêm tuổi mới viền vàng, Tốt nghiệp viền xanh dương, Bạn giỏi viền xanh lá và Tình yêu viền hồng" width="1000" height="980" loading="lazy">
<p>[[sp:{GK}|Thiệp giấy khen, giấy chứng nhận vui]] của shop có bốn mẫu như trong ảnh, trên thiệp in tên Meow trenmay, giá <b>[[gia:{GK}]]</b> ghi nhận trên Shopee ngày [[ngay]]:</p>
{UL(["<b>Tình yêu,</b> viền hồng: phong “Người yêu số 1 thế giới”. Lời in sẵn xưng “anh”, nên hợp khi bạn trai tặng bạn gái.", "<b>Thêm tuổi mới,</b> viền vàng: tặng sinh nhật.", "<b>Tốt nghiệp,</b> viền xanh dương: tặng tân cử nhân.", "<b>Bạn giỏi,</b> viền xanh lá: tặng người đã luôn nỗ lực."])}
<p><a class="btn" href="{MUA}" target="_blank" rel="noopener">Xem thiệp giấy khen trên Shopee</a></p>
<p>Bạn gái muốn tặng bạn trai thì xem mẫu “Giấy chứng nhận tình yêu” xưng “em” trong nhóm [[sp:{TY}|thiệp tình yêu]]. Muốn khen người lớn kiểu mẫu giáo, shop có <a href="{DON}#phieu-be-ngoan">phiếu bé ngoan cho người lớn</a> giá 22.000₫, đặt qua fanpage.</p>
<p>Người nhận mê sách thì kẹp thêm một <a href="/bai-viet/bookcard-vui/">bookcard có câu vui</a>, hoặc thẻ kể chuyện <a href="/bai-viet/di-ca-phe-mot-minh/">đi cà phê một mình</a>.</p>""",
  faq=[("Giấy khen vui ghi những gì?", "Ghi bốn phần: tên danh hiệu, tên người nhận, một thành tích cụ thể và người ký. Có thể thêm dòng phần thưởng cho vui."),
   ("Giấy khen người yêu viết gì cho hài hước?", "Khen một thói quen có thật. Ví dụ: “Danh hiệu: Người yêu số 1, chưa có đối thủ. Thành tích: nghe kể chuyện công ty mỗi tối mà chưa ngủ gật lần nào.”"),
   ("Giấy khen vui có giá trị như giấy khen thật không?", "Không. Đây là thiệp để tặng cho vui. Khi tự làm, bạn đừng dùng quốc huy, con dấu hay tên cơ quan thật."),
   ("Tặng giấy khen cho đồng nghiệp cần tránh gì?", "Tránh đùa về lương, ngoại hình, tuổi tác hay chuyện riêng. Hãy khen một việc người ấy đã giúp cả phòng."),
   ("Mua thiệp giấy khen vui ở đâu, giá bao nhiêu?", f"Buổi Trưa Hè bán [[sp:{GK}|thiệp giấy khen]] trên Shopee, giá [[gia:{GK}]], ghi nhận ngày [[ngay]]."),
  ])
BAI_GIAY_TO = [bai_don, bai_phieu, bai_khen]
