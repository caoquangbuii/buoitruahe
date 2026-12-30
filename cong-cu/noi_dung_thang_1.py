"""Năm bài 2/1 đến 6/1/2027, mỗi bài chỉ lên web từ ngày `ngay` (xem RA trong noi_dung_hot.py). Xem thử trước: đặt XEM_HET=1.
Hình: ../images/thang-1/ (vẽ từ ../../anh-bai-thang-1/ve.py)."""
from noi_dung_hot import UL, OL, RA
from khung import NHAN_TIN
BAO, THE, DL, SN, TY, KH, BMN = "52423270379", "58023336755", "49973297873", "43437497763", "40137522044", "51923217267", "51173408055"
A = "images/thang-1/"
def anh(slug, alt): return dict(nho=f"{A}{slug}-nho.jpg", anh=(f"{A}{slug}.jpg", alt, 1200, 630))
HINH = lambda t, alt, w, h: f'<img class="anh-rong" src="/{A}{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
def muc(ds):
    c = [x for d in ds for x in d[2]]; assert len(c) == len(set(c)); return len(c), "".join(f"<h3>{t}</h3><p>{m}</p>{UL(x)}" for t, m, x in ds)
def bang(dau, ds): return '<table class="xuong"><thead><tr>' + "".join(f"<th>{x}</th>" for x in dau) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{'<b>'+x+'</b>' if i == 0 else x}</td>" for i, x in enumerate(d)) + "</tr>" for d in ds) + "</tbody></table>"
def nhan(tua, mo, cau, nut="Nhắn shop gợi ý giúp mình"): return f'<h2>{tua}</h2><p>{mo}</p><p>Chép một câu gửi shop là được:</p>{UL(cau)}<p><a class="btn" href="{NHAN_TIN}" target="_blank" rel="noopener">{nut}</a></p>'
GIA = "<p>Giá trên Shopee ghi nhận ngày [[ngay]].</p>"

# ---------- 2/1: khai trương ----------
S1, M1 = muc([
 ("Lời chúc khai trương ngắn gọn", "Dễ ghi lên thiệp nhỏ, bao lì xì hoặc tin nhắn.", ["Khai trương hồng phát, khách ghé đông vui!", "Chúc quán mở cửa là có khách.", "Mở hàng may mắn, buôn bán thuận tay.", "Chúc tiệm mới đông khách quen, thêm khách lạ.", "Ngày đầu suôn sẻ, ngày sau đông hơn.", "Chúc bạn bán từ sáng tới hết hàng.", "Tiệm mới, lộc mới, khách mới.", "Chúc bạn làm ăn phát đạt, nhà cửa an vui."]),
 ("Lời chúc khai trương ghi trên hoa", "Dải ruy băng thường chỉ vừa một dòng. Chọn câu ngắn, ghi thêm tên người tặng ở dưới.", ["Chúc mừng khai trương", "Khai trương hồng phát", "Mừng khai trương, buôn may bán đắt", "Mở cửa đón lộc, đón khách", "Chúc quán đông khách, đủ đầy", "Mừng ngày mở cửa, thuận lợi dài lâu"]),
 ("Lời chúc khai trương cho bạn thân", "Nhắc chuyện bạn đã thấy tận mắt, câu chúc sẽ khác mọi lẵng hoa.", ["Từ hồi bạn vẽ cái tiệm này lên giấy ăn, tui đã muốn làm khách đầu tiên rồi.", "Nhớ lúc bạn sơn tường tới nửa đêm. Giờ mở cửa rồi, chúc bạn ngày nào cũng đáng công.", "Chúc bạn bán đắt, và vẫn còn giờ ăn cơm với tui.", "Bữa nào ế thì gọi, tui tới ngồi cho đông.", "Bạn dám làm là tui phục rồi. Chúc bạn làm được lâu.", "Tui mua ủng hộ hôm nay, còn bữa sau là do tui thích thiệt."]),
 ("Lời chúc khai trương hài hước", "Hợp với chủ tiệm hay đùa. Tránh đùa chuyện ế, chuyện nợ nếu chưa thân.", ["Chúc máy tính tiền kêu nhiều hơn chuông báo thức.", "Chúc bạn đếm tiền mỏi tay, nhớ thuê tui đếm phụ.", "Chúc quán đông tới mức tui phải đặt bàn trước.", "Chúc khách hỏi giá xong là mua, mua xong là khen.", "Chúc tài khoản ting ting suốt ngày, điện thoại khỏi cần nhạc chuông.", "Tới chúc mừng là chính, tới ăn ké là phụ."]),
 ("Lời chúc khai trương quán ăn, quán cà phê", "Nói về món ăn, chỗ ngồi, khách quen.", ["Chúc bếp luôn đỏ lửa, bàn nào cũng có người ngồi.", "Chúc quán nấu vừa hết là đẹp, khách ăn xong hẹn quay lại.", "Chúc mỗi ly cà phê ở đây có một người khách quen.", "Chúc quán có góc quen cho khách, có niềm vui cho chủ.", "Mong món ngon của bạn được nhiều người biết tới.", "Chúc khách tới vì đói, trở lại vì nhớ."]),
 ("Lời chúc khai trương cửa hàng quần áo, tiệm tóc, tiệm nail", "Nhắc cái đẹp mà tiệm mang lại.", ["Chúc khách bước vô thì ngắm, bước ra thì xách túi.", "Chúc tiệm có đồ đẹp, khách vui, hàng về là hết.", "Chúc ai ra khỏi tiệm cũng thấy mình đẹp hơn lúc vô.", "Chúc đôi tay khéo của bạn có thật nhiều khách hẹn.", "Mong shop nhỏ này sớm có thêm chi nhánh."]),
 ("Lời chúc khai trương công ty, nhà máy, đối tác", "Giữ giọng trang trọng, xưng tên đơn vị rõ ràng.", ["Kính chúc quý công ty khai trương thuận lợi, phát triển bền vững.", "Chúc mừng quý đơn vị nhân ngày khai trương. Mong hai bên hợp tác lâu dài.", "Kính chúc nhà máy vận hành an toàn, đơn hàng đều đặn.", "Chúc anh chị cùng tập thể một khởi đầu vững vàng.", "Kính chúc quý công ty mở rộng thành công, giữ trọn uy tín."]),
 ("Lời chúc khai trương trường mầm non, lớp học", "Nói về trẻ và cô giáo thay vì tiền tài.", ["Chúc trường mới luôn rộn tiếng cười của các bé.", "Mong mỗi sáng các con đều muốn tới lớp.", "Chúc các cô nhiều sức khỏe để thương các con thật lâu.", "Chúc lớp học nhỏ này nuôi lớn thật nhiều ước mơ."]),
 ("Lời chúc khai trương bằng tiếng Anh", "Dùng được cho cả cửa hàng và văn phòng.", ["Congratulations on your grand opening! (Chúc mừng khai trương!)", "Wishing you success in your new business. (Chúc bạn thành công với việc kinh doanh mới.)", "Best of luck with your new shop! (Chúc tiệm mới thật may mắn!)", "Here’s to a great start! (Chúc một khởi đầu thật đẹp!)"]),
 ("Lời chúc khai trương bằng tiếng Trung", "Bốn chữ quen thuộc, hay in trên lẵng hoa và liễn.", ["开业大吉 (Khai nghiệp đại cát): khai trương may mắn.", "生意兴隆 (Sinh ý hưng long): làm ăn phát đạt.", "财源广进 (Tài nguyên quảng tiến): tiền của vào nhiều."]),
])
b1 = dict(slug="loi-chuc-khai-truong", chum="thu-postcard", ngay="2027-01-02", img=THE, nut="Lời chúc khai trương", **anh("loi-chuc-khai-truong", "Lời chúc khai trương ghi trên thẻ: thẻ Tiền tài rủng rỉnh màu đỏ có câu tiền tài gõ cửa, vận may bất ngờ"),
  tt=f"{S1} lời chúc khai trương ngắn gọn, ghi hoa, ghi thiệp", title=f"{S1} lời chúc khai trương ngắn gọn, hay, hài hước để ghi hoa, ghi thiệp",
  desc=f"{S1} lời chúc khai trương ngắn gọn, ý nghĩa, hài hước cho bạn thân, quán ăn, cửa hàng, công ty, trường mầm non. Có câu ghi trên hoa, tiếng Anh, tiếng Trung.",
  lead="Lời chúc khai trương hay chỉ cần hai ý: mừng ngày mở cửa và chúc một điều đúng nghề của tiệm. Câu ngắn dễ dùng nhất là “Khai trương hồng phát, khách ghé đông vui!”. Dưới đây là câu viết sẵn theo từng kiểu tiệm, câu ghi trên hoa, và cách viết sao cho chủ tiệm muốn giữ lại.",
  tk=["lời chúc khai trương", "lời chúc khai trương ngắn gọn", "lời chúc khai trương hay và ý nghĩa", "lời chúc khai trương hài hước", "lời chúc khai trương ghi trên hoa", "lời chúc khai trương bạn thân", "lời chúc khai trương quán ăn", "lời chúc khai trương cửa hàng quần áo", "lời chúc khai trương 8386", "lời chúc khai trương tiếng Anh"],
  than=f"""<h2>Chọn nhanh: tặng ai thì ghi câu nào?</h2>
{bang(["Người nhận", "Câu gợi ý", "Ghi ở đâu"], [("Bạn thân", "“Bạn dám làm là tui phục rồi. Chúc bạn làm được lâu.”", "Thiệp, thẻ nhỏ"), ("Quán ăn, cà phê", "“Chúc bếp luôn đỏ lửa, bàn nào cũng có người ngồi.”", "Thiệp kẹp giỏ quà"), ("Cửa hàng quần áo", "“Chúc khách bước vô thì ngắm, bước ra thì xách túi.”", "Thẻ nhỏ, tin nhắn"), ("Công ty, đối tác", "“Kính chúc quý công ty khai trương thuận lợi, phát triển bền vững.”", "Lẵng hoa, thiệp")])}
<h2>{S1} lời chúc khai trương theo người nhận</h2>
{M1}
<h2>Lời chúc khai trương 8386 nghĩa là gì?</h2>
<p>Dân buôn bán hay đọc <b>8 là “phát”, 3 là “tài”, 6 là “lộc”</b>, nên 8386 được hiểu vui là “phát tài phát lộc”. Bạn có thể ghi: “Chúc tiệm 8386 quanh năm” hoặc bỏ bao lì xì có số tiền chứa các số này. Đây là cách đọc vui theo âm, không phải quy định.</p>
<h2>Cách viết thiệp khai trương trong 4 dòng</h2>
{OL(["<b>Gọi tên</b> chủ tiệm hoặc tên tiệm.", "<b>Mừng ngày mở cửa</b> bằng một câu ngắn.", "<b>Chúc một điều đúng nghề:</b> quán ăn thì đỏ lửa, tiệm tóc thì đông khách hẹn.", "<b>Ký tên, ghi ngày</b> để chủ tiệm biết ai gửi giữa nhiều lẵng hoa."])}
<blockquote>Gửi Trang và tiệm Mây,<br>Chúc mừng ngày mở cửa! Nhớ bữa hai đứa đi lựa từng cái bóng đèn.<br>Chúc tiệm có thật nhiều khách quen, ai ra về cũng xách theo một túi.<br>Bạn của Trang, Ngân</blockquote>
<h2>Tặng gì kèm lời chúc khai trương?</h2>
{HINH("the-khai-truong", "Ba thẻ lời chúc hợp tặng khai trương: Tiền tài rủng rỉnh, May mắn gõ cửa, Bình an vô sự, ảnh chụp thật", 1200, 500)}
<p>Tặng hoa thì hoa sẽ tàn, còn tấm thẻ nhỏ chủ tiệm có thể để cạnh quầy. Trong [[sp:{THE}|bộ thẻ lời chúc may mắn]] có ba mẫu hợp dịp này:</p>
{UL(["<b>Tiền tài rủng rỉnh:</b> “Tiền tài gõ cửa, vận may bất ngờ, tài khoản ting ting.”", "<b>May mắn gõ cửa:</b> “Bạn sẽ may mắn đến hết đời.”", "<b>Bình an vô sự:</b> “Chúc bạn thuận buồm xuôi gió, may mắn ngập tràn, vạn sự hanh thông.”"])}
<p>Mỗi thẻ giá <b>[[gia:{THE}]]</b>. Muốn viết dài hơn thì dùng [[sp:{DL}|thiệp động lực]] giá <b>[[gia:{DL}]]</b>, bỏ vào [[sp:{BAO}|bao thư A6]] giá <b>[[gia:{BAO}]]</b>.</p>{GIA}
<p>Xem thêm: <a href="/bai-viet/qua-tang-duoi-30k/">quà nhỏ dưới 30.000₫</a>, <a href="/bai-viet/cach-viet-thiep-bookcard/">cách viết thiệp gấp 4 mặt</a>, <a href="/bai-viet/loi-dong-vien-ban-be/">lời động viên bạn bè</a>.</p>
{nhan("Bạn mình mở tiệm, mình nên ghi gì?", "Bạn nói tiệm bán gì, hai người thân cỡ nào. Shop gợi ý mẫu thẻ và một câu viết cho đúng.", ["“Shop ơi, bạn mình mở quán cà phê, gợi ý giúp mình một thẻ và một câu nha.”", "“Shop ơi, mình cần thẻ tặng khai trương, ngày … tặng thì kịp không ạ?”"])}""",
  faq=[("Lời chúc khai trương ngắn gọn nhất là gì?", "“Khai trương hồng phát!” là câu ngắn và quen nhất. Muốn thân hơn, bạn ghi “Chúc quán mở cửa là có khách”."),
   ("Lời chúc khai trương ghi trên hoa nên viết mấy chữ?", "Nên dưới 8 chữ để dải ruy băng dễ đọc, ví dụ “Mừng khai trương, buôn may bán đắt”. Dòng dưới ghi tên người tặng."),
   ("8386 nghĩa là gì trong lời chúc khai trương?", "Đọc vui theo âm: 8 là phát, 3 là tài, 6 là lộc, nên 8386 được hiểu là phát tài phát lộc."),
   ("Khai trương nên tránh chúc gì?", "Tránh đùa chuyện ế khách, nợ nần, đóng cửa nếu bạn không thân. Với công ty, đối tác thì bỏ câu đùa, dùng câu trang trọng."),
   ("Tặng gì khi bạn khai trương mà ít tiền?", "Một tấm thẻ hoặc thiệp viết tay kèm việc mua mở hàng là đủ. Bạn cũng có thể giúp chụp hình, chia sẻ trang của tiệm.")])

# ---------- 3/1: sinh nhật 18 ----------
S2, M2 = muc([
 ("Lời chúc sinh nhật tuổi 18 ngắn gọn", "Một câu là đủ ghi thiệp, ghi story.", ["Chào tuổi 18, đi chậm thôi, còn dài lắm.", "Mười tám rồi, chúc bạn tự do và tử tế.", "Tuổi 18 vui vẻ, đừng vội làm người lớn.", "Chúc bạn 18 tuổi dám thử, dám sai, dám cười.", "Mười tám năm đáng yêu, chúc thêm nhiều năm rực rỡ.", "Từ hôm nay, chuyện của bạn do bạn viết."]),
 ("Lời chúc sinh nhật 18 tuổi cho con gái", "Nói điều ba mẹ nhớ, rồi trao cho con sự tin tưởng.", ["Con gái 18 rồi. Mẹ vẫn nhớ bàn tay con nắm ngón tay mẹ ngày đầu tiên.", "Ba mẹ không mong con giỏi hơn ai, chỉ mong con biết thương mình.", "Con cứ đi xa, nhà vẫn để đèn.", "Mười tám tuổi, con được chọn đường của con. Ba mẹ đứng phía sau.", "Chúc con gái mạnh mẽ mà vẫn dịu dàng với chính mình.", "Con lớn thật rồi, nhưng mẹ xin được lo thêm chút nữa."]),
 ("Lời chúc sinh nhật 18 tuổi cho con trai", "Ngắn, thẳng, ấm. Con trai tuổi này hay ngại câu dài.", ["Con trai 18 rồi. Ba tin con, nói một lần thôi mà thật.", "Làm người đàng hoàng trước, thành công tính sau, nghe con.", "Con cao hơn mẹ rồi, nhưng đói thì vẫn về mẹ nấu.", "Sai thì sửa, mệt thì về, khó thì gọi ba.", "Chúc con có sức khỏe, có bạn tốt, có việc mình thích.", "Hồi con tập xe, ba buông tay lúc nào con không biết. Lần này cũng vậy."]),
 ("Lời chúc sinh nhật tuổi 18 cho em gái, em trai", "Giọng anh chị, vừa chọc vừa thương.", ["Em 18 rồi, từ nay làm sai không đổ thừa còn nhỏ được nữa nha.", "Chúc em lớn mà vẫn dám khóc, dám hỏi, dám xin tiền chị.", "Anh giữ hết hình xấu của em, nên ráng sống tốt với anh.", "Ngày em mới sinh, chị tưởng là búp bê. Giờ búp bê biết cãi rồi.", "Có chuyện gì khó nói với ba mẹ thì nói với anh trước."]),
 ("Lời chúc sinh nhật 18 tuổi cho bạn thân", "Cho đứa cùng lớp, cùng bàn, cùng bị phạt.", ["Chúc mừng, từ nay hai đứa mình đi trễ là người lớn đi trễ.", "Mười tám rồi mà vẫn chưa trả tui hai chục nghìn hồi lớp Mười.", "Chúc bạn đậu trường mình thích, và trường đó gần trường tui.", "Sau này mỗi đứa một nơi, sinh nhật vẫn phải gọi cho tui đầu tiên.", "Tuổi 18 của tui vui vì có bạn trong đó.", "Lớn thì lớn, đừng có nghiêm túc quá."]),
 ("Lời chúc sinh nhật tuổi 18 cho người yêu", "Nhẹ nhàng, chân thành, không cần hứa chuyện quá xa.", ["Chúc người mình thương tuổi 18 thật nhiều ngày vui.", "Cảm ơn vì năm nay có bạn ngồi cạnh trong giờ ra chơi.", "Mình mong được thấy bạn làm những điều bạn hay kể.", "Tuổi 18 của bạn, cho mình xin một góc nhỏ thôi.", "Chúc bạn bình an, thi tốt, và cười nhiều như hôm nay."]),
 ("Caption sinh nhật 18 tuổi cho bản thân", "Đăng kèm hình hồi nhỏ là hợp nhất.", ["18. Bản cập nhật mới, vẫn còn vài lỗi cũ.", "Cảm ơn 17, chào 18, nhẹ tay với mình nha.", "Đủ tuổi tự quyết, chưa đủ tuổi tự nấu cơm.", "Mười tám năm được thương, giờ tới lượt mình thương lại.", "Hôm nay mình là người lớn, tập sự.", "Chưa biết sẽ là ai, nhưng thích mình của hôm nay."]),
 ("Caption sinh nhật tuổi 18 tiếng Anh ngắn", "Ngắn, đúng ngữ pháp, dễ đăng.", ["Hello, eighteen. (Chào tuổi mười tám.)", "Eighteen looks good on me. (Tuổi 18 hợp với mình ghê.)", "Officially an adult. Kind of. (Chính thức là người lớn. Đại khái vậy.)", "Happy 18th birthday! Dream big. (Mừng sinh nhật 18! Cứ mơ lớn nhé.)"]),
])
b2 = dict(slug="loi-chuc-sinh-nhat-18-tuoi", chum="sinh-nhat", ngay="2027-01-03", img=SN, nut="Lời chúc sinh nhật 18 tuổi", **anh("loi-chuc-sinh-nhat-18-tuoi", "Lời chúc sinh nhật 18 tuổi cho con, em, bạn thân và bản thân, có thiệp Happy Birthday nền vàng"),
  tt=f"{S2} lời chúc sinh nhật 18 tuổi, caption ngắn", title=f"{S2} lời chúc sinh nhật 18 tuổi ý nghĩa cho con gái, con trai, bạn thân, bản thân",
  desc=f"{S2} lời chúc sinh nhật 18 tuổi ngắn gọn, ý nghĩa cho con gái, con trai, em, bạn thân, người yêu và bản thân. Có caption tiếng Anh, mẫu thiệp viết sẵn.",
  lead="Lời chúc sinh nhật 18 tuổi hay nhất là câu nhắc một kỷ niệm khi còn nhỏ, rồi nói rằng bạn tin người ấy đủ lớn để tự chọn. Ví dụ ba mẹ gửi con: “Con cứ đi xa, nhà vẫn để đèn.” Dưới đây là câu viết sẵn theo người nhận, caption cho chính mình và mẫu thiệp để chép.",
  tk=["lời chúc sinh nhật 18 tuổi", "lời chúc sinh nhật 18 tuổi cho con gái", "lời chúc sinh nhật 18 tuổi cho con trai", "lời chúc sinh nhật 18 tuổi cho bản thân", "lời chúc sinh nhật tuổi 18 ngắn gọn", "lời chúc sinh nhật tuổi 18 cho em gái", "lời chúc sinh nhật 18 tuổi ý nghĩa", "caption sinh nhật 18 tuổi", "caption sinh nhật tuổi 18 tiếng Anh"],
  than=f"""<h2>Chọn nhanh: gửi ai thì chép câu nào?</h2>
{bang(["Gửi ai", "Câu gợi ý", "Giọng"], [("Con gái", "“Con cứ đi xa, nhà vẫn để đèn.”", "Ấm, tin tưởng"), ("Con trai", "“Sai thì sửa, mệt thì về, khó thì gọi ba.”", "Thẳng, ngắn"), ("Bạn thân", "“Lớn thì lớn, đừng có nghiêm túc quá.”", "Đùa"), ("Bản thân", "“Hôm nay mình là người lớn, tập sự.”", "Tự trào")])}
<h2>{S2} lời chúc sinh nhật 18 tuổi theo người nhận</h2>
{M2}
<h2>Mẫu thiệp sinh nhật 18 tuổi viết sẵn</h2>
<h3>Mẫu ba mẹ viết cho con</h3>
<blockquote>Gửi con,<br>Mười tám năm trước, ba bế con mà không dám thở mạnh. Hôm nay con đứng cao bằng ba rồi.<br>Từ giờ con tự chọn nhiều hơn. Có lúc con chọn sai, không sao, nhà mình vẫn ở đây.<br>Chúc con tuổi 18 khỏe mạnh và vui.<br>Ba mẹ của con</blockquote>
<h3>Mẫu viết cho bạn thân</h3>
<blockquote>Gửi Vy,<br>Ba năm ngồi cạnh nhau, tui thuộc luôn tiếng bạn cười trong giờ kiểm tra.<br>Chúc bạn 18 tuổi đậu trường mình thích, đi đâu cũng có người tốt bên cạnh. Mà đừng quên tui.<br>Bạn cùng bàn, Khoa</blockquote>
<h3>Thư gửi chính mình tuổi 18</h3>
<p>Viết ba dòng: điều mình tự hào, điều mình sợ, điều mình muốn thử. Cất đi, sang năm mở ra đọc. Cách viết đầy đủ nằm ở bài <a href="/bai-viet/thu-gui-ban-than-1-nam-sau/">thư gửi bản thân 1 năm sau</a>.</p>
<h2>Viết lời chúc tuổi 18 sao cho không sáo?</h2>
{OL(["<b>Nhắc một chuyện thật:</b> lần tập xe, bữa trốn ngủ trưa, ngày đầu đi học.", "<b>Khen một tính tốt</b> bạn đã thấy, không khen chung chung.", "<b>Trao niềm tin:</b> một câu cho thấy bạn tôn trọng lựa chọn của người ấy.", "<b>Bỏ bớt lời dặn.</b> Tuổi này được dặn nhiều rồi, một lời dặn là đủ."])}
<h2>Tặng gì trong sinh nhật 18 tuổi?</h2>
{HINH("thiep-sinh-nhat-18", "Hai mẫu thiệp sinh nhật viết tay chụp thật: Happy Birthday nền vàng và Háp bi new tuổi hình mèo ôm bánh kem", 1200, 480)}
<p>Quà lớn rồi cũng cũ, còn tấm thiệp ba mẹ viết năm 18 tuổi thường được giữ lại. Shop có:</p>
{UL([f"<b>[[sp:{SN}|Thiệp sinh nhật viết tay]]</b>, mẫu “Happy Birthday” và “Háp bi new tuổi”, giá <b>[[gia:{SN}]]</b>.", f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]</b>, có câu cho người sắp thi, giá <b>[[gia:{THE}]]</b>.", f"<b>[[sp:{BAO}|Bao thư trắng A6]]</b> để bỏ thiệp và thư tay, giá <b>[[gia:{BAO}]]</b>."])}{GIA}
<p>Cần thêm câu chúc cho mọi lứa tuổi, bạn xem <a href="/bai-viet/thiep-sinh-nhat-de-thuong/">40 lời chúc sinh nhật theo người nhận</a> và <a href="/bai-viet/thiep-sinh-nhat-viet-tay-cho-ban-than/">16 mẫu thiệp cho bạn thân</a>.</p>
{nhan("Muốn viết cho con mà ngại nói lời thương?", "Nhiều ba mẹ thương con mà khó mở lời. Bạn kể một chuyện nhớ nhất về con, shop gợi ý cách viết thành ba câu.", ["“Shop ơi, con gái mình sắp 18, gợi ý giúp mình một mẫu thiệp và câu viết nha.”", "“Shop ơi, mình tặng bạn thân tròn 18, muốn câu vui vui.”"])}""",
  faq=[("Chúc sinh nhật 18 tuổi ngắn gọn thế nào?", "Bạn có thể viết “Mười tám rồi, chúc bạn tự do và tử tế” hoặc “Tuổi 18 vui vẻ, đừng vội làm người lớn”."),
   ("Ba mẹ nên viết gì cho con tuổi 18?", "Nhắc một kỷ niệm khi con còn nhỏ, nói rằng ba mẹ tin con, và cho con biết lúc nào cũng có thể về nhà. Ba câu là đủ."),
   ("Caption sinh nhật 18 tuổi cho bản thân viết gì?", "Thử “18. Bản cập nhật mới, vẫn còn vài lỗi cũ” hoặc “Hôm nay mình là người lớn, tập sự”. Đăng kèm hình hồi nhỏ sẽ hợp."),
   ("Happy 18th birthday viết sao cho đúng?", "Viết “Happy 18th birthday!”, có chữ th sau số 18. Viết bằng chữ là “Happy eighteenth birthday!”."),
   ("Tặng gì cho sinh nhật 18 tuổi mà ít tiền?", "Một tấm thiệp viết tay, một cuốn sách có lời đề tặng, hoặc một tập hình cũ in ra. Phần khiến người nhận nhớ là lời bạn viết.")])

# ---------- 4/1: quà Valentine ----------
b3 = dict(slug="tang-gi-cho-nguoi-yeu-valentine", chum="valentine", ngay="2027-01-04", img=TY, nut="Tặng gì dịp Valentine", **anh("tang-gi-cho-nguoi-yeu-valentine", "Tặng gì cho người yêu, crush dịp Valentine 2027: thiệp Đưa tay đây nào mãi bên nhau bạn nhớ và phiếu quà"),
  tt="Valentine 2027 tặng gì cho người yêu, crush?", title="Valentine 2027 tặng gì cho người yêu, crush? 18 gợi ý từ quà nhỏ tới tự làm",
  desc="Valentine tặng gì cho người yêu, bạn trai, bạn gái, crush? 18 gợi ý quà nhỏ, quà handmade, việc làm cùng nhau, kèm câu viết và cách chọn khỏi lo tặng hớ.",
  lead="Valentine nên tặng một món nhỏ đúng thói quen của người ấy, kèm vài dòng viết tay. Người yêu thì chọn món dùng chung, crush thì chọn món nhẹ để cả hai không ngại. Valentine 2027 rơi vào Chủ Nhật 14/2, tức mùng 9 Tết, nên đặt quà trước Tết là yên tâm nhất. Dưới đây là 18 gợi ý.",
  tk=["valentine tặng gì cho người yêu", "tặng gì cho người yêu valentine", "tặng gì cho crush", "tặng gì cho crush nam", "tặng gì cho crush nữ", "gợi ý quà valentine cho bạn trai", "quà valentine cho bạn gái", "quà valentine handmade", "valentine tặng gì cho người yêu nam", "quà valentine nhỏ"],
  than=f"""<h2>Chọn nhanh: tặng ai thì tặng gì?</h2>
{bang(["Tặng ai", "Nên tặng", "Nên tránh"], [("Crush, chưa ngỏ lời", "Thiệp nhỏ, đồ ăn vặt, một cuốn sách", "Món đắt tiền, nhẫn, đồ đôi"), ("Mới quen", "Phiếu “chở đi ăn”, đồ uống người ấy thích", "Quà phải giữ cả đời"), ("Yêu lâu", "Món dùng chung, hình in, thư tay", "Món giống hệt năm ngoái"), ("Vợ, chồng", "Một buổi không phải làm việc nhà, bữa ăn hai người", "Đồ gia dụng cho cả nhà"), ("Yêu xa", "Thư gửi trước, gọi video ăn chung", "Quà dễ vỡ, dễ hư khi gửi")])}
<h2>Tặng gì cho người yêu dịp Valentine? 6 món nhỏ</h2>
{UL(["<b>Thiệp viết tay:</b> viết ba câu, có một kỷ niệm thật.", "<b>Bộ phiếu quà:</b> “Miễn giận”, “Ôm thật lâu”, “Khao trà sữa”. Người ấy xé phiếu nào, bạn làm việc đó.", "<b>Hình của hai người in ra,</b> mặt sau ghi ngày và một câu.", "<b>Món người ấy đang dùng mà sắp hết:</b> son dưỡng, tập vở, trà, cà phê. Cho thấy bạn để ý.", "<b>Một cuốn sách có lời đề tặng</b> ở trang đầu.", "<b>Danh sách nhạc</b> mỗi bài gắn với một lần đi chơi, ghi tên bài lên giấy."])}
<h2>Tặng gì cho crush nam, crush nữ mà không bị ngại?</h2>
<p>Quà cho crush nên nhỏ, dùng được liền, và có đường lui. Người ấy cầm món quà mà vẫn thấy thoải mái thì mới có lần sau.</p>
{UL(["<b>Đồ uống người ấy hay gọi,</b> dán một tờ giấy nhỏ: “Hôm nay uống ngọt chút nha”.", "<b>Bookmark hoặc bút</b> cho người hay học, hay đọc.", "<b>Một tấm thiệp không ký tên đầy đủ,</b> để người ấy đoán.", "<b>Kẹo tự gói,</b> mỗi viên một câu đùa."])}
<p>Muốn ngỏ lời luôn mà vẫn vui, bạn thử <a href="/bai-viet/don-xin-lam-nguoi-yeu/">đơn xin làm người yêu</a>. Lỡ người ấy từ chối, hai bên vẫn cười được.</p>
<h2>Gợi ý quà Valentine cho bạn trai và bạn gái</h2>
{bang(["Người ấy là", "Bạn trai", "Bạn gái"], [("Người bận rộn", "Phiếu “ngủ nướng”, đồ ăn mang tới chỗ làm", "Phiếu “rửa chén”, một buổi được nghỉ"), ("Người mê game, phim", "Phiếu “cầm remote”, buổi chơi cùng không cằn nhằn", "Một tối xem phim người ấy chọn"), ("Người thích giữ kỷ niệm", "Giấy chứng nhận tình yêu ghi tên người ấy", "Hình in, thư tay bỏ bao thư"), ("Người hay đùa", "Thiệp “Chúc mừng bạn đã có được tôi”", "Thiệp “Mai đẹt tini”")])}
<h2>Quà Valentine handmade: 4 món làm trong một buổi</h2>
{OL(["<b>Hộp lý do:</b> viết 14 mẩu giấy, mỗi mẩu một lý do bạn thương người ấy, cuộn lại bỏ vào lọ.", "<b>Thiệp gấp 4 mặt:</b> gấp đôi tờ A5, bìa ghi 3 đến 7 chữ, bên trong một kỷ niệm và một lời thương. Xem <a href=\"/bai-viet/cach-viet-thiep-bookcard/\">cách viết từng mặt</a>.", "<b>Phiếu quà tự cắt:</b> 8 phiếu, mỗi phiếu một việc bạn làm thật được. Xem <a href=\"/bai-viet/phieu-qua-tang-nguoi-yeu/\">40 ý tưởng phiếu</a>.", "<b>Thư “mở khi…”:</b> ba phong thư ghi “mở khi buồn”, “mở khi giận anh”, “mở khi nhớ em”."])}
<h2>Không tặng đồ thì làm gì cùng nhau? 4 ý tưởng</h2>
{UL(["Nấu chung một món chưa ai biết nấu.", "Đi lại chỗ gặp nhau lần đầu.", "Mỗi người viết một lá thư, đổi cho nhau đọc.", "Tắt điện thoại hai tiếng, đi bộ rồi kể chuyện năm qua."])}
<h2>Quà nhỏ có sẵn ở Buổi Trưa Hè</h2>
{HINH("qua-valentine", "Quà Valentine nhỏ: phiếu miễn giận, phiếu ôm thật lâu, phiếu chở đi ăn, phiếu khao trà sữa do Buổi Trưa Hè tự vẽ", 1200, 520)}
{bang(["Món", "Giá", "Đặt ở đâu"], [(f"[[sp:{TY}|Thiệp tình yêu viết tay]]", f"[[gia:{TY}]]", "Shopee"), (f"[[sp:{KH}|Giấy khen, giấy chứng nhận vui]]", f"[[gia:{KH}]]", "Shopee"), (f"[[sp:{BAO}|Bao thư trắng A6]]", f"[[gia:{BAO}]]", "Shopee"), (f"[[sp:{BMN}|Bookmark nhựa cứng]]", f"[[gia:{BMN}]]", "Shopee"), ('<a href="/danh-muc/phieu-qua/">Phiếu quà tặng vui</a>', "12.000₫ một phiếu, 75.000₫ bộ 8 phiếu", "Đặt trước qua fanpage")])}{GIA}
<p>Chưa biết viết gì vào thiệp, bạn chép ở <a href="/bai-viet/thiep-valentine-viet-gi/">40 lời chúc Valentine ngắn gọn</a>.</p>
<h2>Đặt quà Valentine 2027 lúc nào để kịp?</h2>
<p>Mùng 1 Tết là 6/2, Valentine là 14/2, chỉ cách 8 ngày. Dịp Tết giao hàng dễ chậm, nên bạn đặt trước Tết rồi cất đi là chắc nhất. Shop phục vụ xuyên Tết, bạn vẫn nhắn được, nhưng ngày giao còn tùy đơn vị vận chuyển. Nhớ xem ngày giao dự kiến trên Shopee trước khi thanh toán.</p>
{nhan("Sợ tặng hớ? Kể shop nghe về người ấy", "Người ấy thích đùa hay ngại, hai bạn quen bao lâu. Chừng đó đủ để shop gợi ý một mẫu thiệp và một câu viết.", ["“Shop ơi, mình muốn tặng crush mà không muốn lộ quá, gợi ý giúp mình nha.”", "“Shop ơi, quen được một năm rồi, nên lấy mẫu thiệp nào ạ?”"])}""",
  faq=[("Valentine tặng gì cho người yêu ít tiền mà ý nghĩa?", "Thiệp viết tay kèm bộ phiếu quà tự làm. Bạn chỉ tốn giấy bút, còn người ấy được một buổi đi ăn, một lần miễn giận thật."),
   ("Valentine nên tặng gì cho crush?", "Món nhỏ, dùng được liền: đồ uống người ấy thích, bookmark, thiệp nhỏ. Tránh món đắt tiền vì dễ làm người ấy khó xử."),
   ("Valentine tặng gì cho người yêu nam?", "Chọn theo thói quen: người bận thì tặng thời gian nghỉ, người mê game thì tặng một buổi chơi cùng, người thích kỷ niệm thì tặng giấy chứng nhận tình yêu có tên."),
   ("Valentine 2027 là ngày nào?", "Chủ Nhật 14/2/2027, tức mùng 9 Tết Đinh Mùi."),
   ("Valentine trắng là ngày nào?", "Là ngày 14/3. Ở một số nước châu Á, người được tặng quà hôm 14/2 sẽ tặng lại vào ngày này."),
   ("Con gái tặng quà trước ngày Valentine có được không?", "Được. Ở Việt Nam hai bên tặng nhau đều vui, không có quy định ai tặng trước.")])

# ---------- 5/1: bánh kem ----------
BK = [
 ("Chữ ghi bánh kem hài hước", "Hợp sinh nhật bạn bè. Đùa chuyện tuổi thì chỉ đùa với người vui tính.", ["Già rồi, ăn đi", "Thêm một tuổi, bớt một tóc", "Tuổi này ăn không mập", "Ước lẹ, đói rồi", "Bánh thật, tuổi giả", "Hết hạn tuổi trẻ", "Hôm nay miễn tính calo", "Chúc mừng, vẫn còn trẻ"]),
 ("Viết gì lên bánh kem cho ngầu?", "Càng ít chữ càng ngầu. Chữ to, nền trơn.", ["Bản nâng cấp mới", "Vẫn đẹp, thêm tuổi", "Level mới, mở khóa", "Tuổi chỉ là số", "Nhân vật chính hôm nay", "Không già, chỉ xịn hơn"]),
 ("Ghi bánh sinh nhật bạn thân hài hước", "Câu nào có chuyện riêng của hai đứa thì càng vui.", ["Tui trả tiền bánh đó", "Bạn thân, bánh nhỏ thôi", "Già cùng nhau nha", "Nợ tui chưa trả", "Đừng chụp, ăn đi", "Bạn tui, tuổi bí mật"]),
 ("Ghi bánh sinh nhật mẹ, ba", "Bỏ câu đùa về tuổi. Một lời thương ngắn là đủ.", ["Mẹ ơi, con thương mẹ", "Mừng tuổi mới của mẹ", "Hôm nay mẹ nghỉ nấu", "Ba là số một", "Chúc ba khỏe, cười nhiều", "Cả nhà thương mẹ"]),
 ("Ghi bánh sinh nhật vợ, chồng", "Nhẹ nhàng hoặc trêu yêu.", ["Vợ nhất nhà", "Chồng ngoan, thêm một tuổi", "Yêu vợ hơn hôm qua", "Sếp lớn nhà mình", "Nắm tay thêm tuổi nữa", "Anh rửa chén hôm nay"]),
 ("Ghi bánh sinh nhật người yêu", "Ngọt vừa thôi, bánh đã ngọt rồi.", ["Tuổi mới có anh", "Em bé hôm nay", "Thương em, miếng to nhất", "Ước gì cũng có mình", "Người yêu tui sinh nhật"]),
 ("Ghi bánh sinh nhật cho con", "Ghi tên bé thật to, thêm số tuổi.", ["Con cười, nhà vui", "Bé ngoan thêm một tuổi", "Mừng con lên năm", "Công chúa nhỏ của ba", "Siêu nhân nhà mình"]),
 ("Ghi bánh sinh nhật sếp, đồng nghiệp", "Lịch sự, vui vừa phải, không nhắc tuổi.", ["Chúc sếp tuổi mới rực rỡ", "Sếp vui, cả phòng vui", "Hôm nay miễn họp", "Cả phòng mừng tuổi mới", "Chúc chị luôn tươi"]),
]
for _t, _m, _c in BK:
    for _x in _c: assert len(_x.split()) <= 8, _x
S4, M4 = muc(BK)
b4 = dict(slug="viet-gi-len-banh-kem", chum="sinh-nhat", ngay="2027-01-05", img=SN, nut="Viết gì lên bánh kem", **anh("viet-gi-len-banh-kem", "Viết gì lên bánh kem sinh nhật cho hài hước, cho ngầu: bánh ghi Ước lẹ, đói rồi"),
  tt=f"Viết gì lên bánh kem? {S4} câu hài, ngầu, ngắn", title=f"Viết gì lên bánh kem sinh nhật? {S4} câu hài hước, ngầu, tối đa 8 chữ",
  desc=f"Viết gì lên bánh kem cho hài, cho ngầu? {S4} câu không quá 8 chữ cho bạn thân, ba mẹ, vợ chồng, người yêu, con, sếp. Kèm cách dặn tiệm để chữ khỏi sai.",
  lead="Viết lên bánh kem nên chọn câu 3 đến 6 chữ, chữ to, có tên người nhận nếu còn chỗ. Muốn hài thì ghi “Ước lẹ, đói rồi”, muốn ngầu thì ghi “Bản nâng cấp mới”, tặng mẹ thì ghi “Hôm nay mẹ nghỉ nấu”. Dưới đây là câu viết sẵn, câu nào cũng không quá 8 chữ.",
  tk=["viết gì lên bánh kem", "viết gì lên bánh kem cho ngầu", "viết gì lên bánh kem sinh nhật", "ghi chữ bánh kem hài hước", "ghi bánh sinh nhật bạn thân hài hước", "ghi bánh sinh nhật mẹ", "ghi bánh sinh nhật cho chồng", "ghi bánh sinh nhật người yêu", "ghi bánh sinh nhật sếp", "ghi bánh sinh nhật cho con gái"],
  than=f"""<h2>Chọn nhanh: bánh tặng ai thì ghi gì?</h2>
{HINH("bon-banh-kem", "Bốn bánh kem ghi chữ hài hước: Ước lẹ đói rồi, Bản nâng cấp mới, Hôm nay mẹ nghỉ nấu, Sếp vui cả phòng vui", 1200, 1000)}
{bang(["Tặng ai", "Câu gợi ý", "Số chữ"], [("Bạn thân", "Ước lẹ, đói rồi", "4"), ("Người thích ngầu", "Bản nâng cấp mới", "4"), ("Mẹ", "Hôm nay mẹ nghỉ nấu", "5"), ("Vợ", "Vợ nhất nhà", "3"), ("Sếp", "Sếp vui, cả phòng vui", "5")])}
<h2>{S4} câu ghi bánh kem ngắn, dễ viết</h2>
<p>Các câu do Buổi Trưa Hè tự viết, bạn đọc cho tiệm bánh ghi là được.</p>
{M4}
<h2>Bánh kem nên ghi mấy chữ?</h2>
{bang(["Cỡ bánh", "Nên ghi", "Ví dụ"], [("Bánh nhỏ, 1 đến 4 người ăn", "2 đến 4 chữ", "Tuổi mới vui"), ("Bánh vừa", "4 đến 6 chữ", "Hôm nay mẹ nghỉ nấu"), ("Bánh lớn", "Tối đa 2 dòng, 8 chữ", "Chúc sếp tuổi mới rực rỡ")])}
<p>Đây là mức gợi ý cho dễ đọc. Bánh có nhiều hoa, trái cây thì chỗ viết ít lại, bạn hỏi tiệm trước khi chốt câu.</p>
<h2>Dặn tiệm bánh sao cho chữ khỏi sai?</h2>
{OL(["<b>Nhắn chữ, đừng chỉ đọc qua điện thoại.</b> Tên riêng rất dễ nghe nhầm.", "<b>Để câu trong một dòng riêng</b> của tin nhắn, đừng viết chung với lời dặn. Có tiệm chép luôn cả lời dặn lên bánh.", "<b>Ghi rõ dấu:</b> “Thảo dấu hỏi”, “Thão” là sai.", "<b>Chọn màu chữ khác màu bánh:</b> chữ nâu, đỏ trên kem trắng dễ đọc hơn chữ vàng.", "<b>Xin tiệm chụp hình</b> trước khi giao."])}
<h2>Viết chữ lên bánh kem ở nhà bằng gì?</h2>
{UL(["<b>Sốt sô-cô-la</b> cho vào túi nhỏ, cắt một lỗ thật bé ở góc.", "<b>Kem bơ pha màu</b> cho vào túi bắt kem có đầu tròn nhỏ.", "<b>Bút viết bánh</b> loại ăn được, bán ở tiệm đồ làm bánh.", "Viết thử lên đĩa trước. Để bánh lạnh thì mặt kem cứng hơn, chữ đỡ lún."])}
<h2>Câu dài quá thì để đâu? Viết vào thiệp</h2>
<p>Bánh ăn một tối là hết, câu trên bánh cũng hết theo. Phần thương nhau thật, bạn viết vào thiệp để người nhận giữ lại.</p>
{UL([f"<b>[[sp:{SN}|Thiệp sinh nhật viết tay]]:</b> mẫu “Háp bi new tuổi” hợp với bánh ghi câu đùa, mẫu “Happy Birthday” ai cũng tặng được, giá <b>[[gia:{SN}]]</b>.", f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]:</b> cắm cạnh bánh hoặc bỏ vào hộp quà, giá <b>[[gia:{THE}]]</b>."])}{GIA}
<p>Chưa biết viết gì bên trong: <a href="/bai-viet/thiep-sinh-nhat-de-thuong/">40 lời chúc sinh nhật</a>, <a href="/bai-viet/thiep-sinh-nhat-viet-tay-cho-ban-than/">16 mẫu cho bạn thân</a>, <a href="/bai-viet/loi-chuc-sinh-nhat-18-tuoi/">lời chúc sinh nhật 18 tuổi</a>.</p>
{nhan("Có bánh rồi, thiếu tấm thiệp?", "Bạn nói tặng ai và định ghi gì lên bánh, shop gợi ý mẫu thiệp cùng một câu cho hợp.", ["“Shop ơi, bánh mình ghi Ước lẹ đói rồi, thiệp viết gì cho hợp ạ?”", "“Shop ơi, mình tặng mẹ, chọn giúp mình một mẫu thiệp nha.”"])}""",
  faq=[("Viết gì lên bánh kem cho ngầu?", "Chọn câu ngắn 3 đến 4 chữ như “Bản nâng cấp mới”, “Tuổi chỉ là số”, “Vẫn đẹp, thêm tuổi”. Chữ to trên nền bánh trơn sẽ rõ hơn."),
   ("Viết gì lên bánh kem cho hài hước?", "Thử “Ước lẹ, đói rồi”, “Già rồi, ăn đi”, “Hôm nay miễn tính calo”. Câu đùa về tuổi chỉ nên dùng với người vui tính."),
   ("Bánh kem ghi được bao nhiêu chữ?", "Tối đa 8 chữ. Bánh nhỏ ghi 2 đến 4 chữ là đẹp. Câu dài hơn thì để dành viết vào thiệp."),
   ("Ghi bánh sinh nhật mẹ câu gì?", "“Hôm nay mẹ nghỉ nấu”, “Mẹ ơi, con thương mẹ” hoặc “Mừng tuổi mới của mẹ”. Tránh nhắc số tuổi nếu mẹ không thích."),
   ("Có nên ghi số tuổi lên bánh không?", "Trẻ nhỏ và tuổi tròn như 18 thì nên ghi. Với người lớn, bạn hỏi trước hoặc bỏ qua.")])

# ---------- 6/1: kỷ niệm ngày yêu ----------
S5, M5 = muc([
 ("Lời chúc kỷ niệm ngày yêu nhau ngắn gọn", "Gửi lúc sáng sớm, người ấy mở điện thoại là thấy.", ["Hôm nay ngày của tụi mình, chúc hai đứa còn dài.", "Thêm một năm, vẫn chọn em.", "Cảm ơn vì hôm đó bạn đã gật đầu.", "Kỷ niệm vui, người bên cạnh còn vui hơn.", "Yêu nhau thêm một vòng lịch nữa nha.", "Ngày này năm đó, mình may mắn thật."]),
 ("Lời chúc kỷ niệm 100 ngày, 200 ngày, 300 ngày yêu nhau", "Giai đoạn đầu, nhẹ và vui là hợp.", ["100 ngày, mình đã thuộc món bạn gọi.", "100 ngày trôi nhanh, vì ngày nào cũng muốn gặp.", "200 ngày, cãi nhau vài lần, thương thêm nhiều lần.", "200 ngày rồi mà nhắn tin vẫn còn hồi hộp.", "300 ngày, sắp đủ một năm để khoe rồi.", "300 ngày qua, ngày nào có bạn cũng đáng nhớ."]),
 ("Lời chúc kỷ niệm 1 năm yêu nhau", "Nhắc một chuyện của năm đầu, rồi nói một điều muốn làm cùng trong năm sau.", ["Một năm trước mình run khi nắm tay em. Giờ hết run, nhưng vẫn thích nắm.", "Đủ bốn mùa có nhau rồi. Cho mình xin thêm vài vòng nữa.", "Năm đầu học cách thương, năm sau học cách thương cho khéo.", "Một năm, cảm ơn vì những lần bạn chờ mình.", "365 ngày, hết giận nhau trước khi ngủ gần đủ 365 lần.", "Chúc mừng tụi mình tròn một tuổi."]),
 ("Lời chúc kỷ niệm 1000 ngày và nhiều năm yêu nhau", "Lúc này câu giản dị thường chạm hơn câu hoa mỹ.", ["1000 ngày, mình quen cả tiếng bước chân của em.", "Yêu lâu không phải hết hồi hộp, mà là thấy yên.", "Mình đã thấy nhau lúc xấu nhất, và vẫn ở đây.", "Bao nhiêu năm rồi, về nhà có bạn vẫn là phần vui nhất trong ngày.", "Cảm ơn vì đã lớn lên cùng nhau."]),
 ("Lời chúc kỷ niệm ngày yêu gửi bạn gái", "Khen một điều cụ thể ở cô ấy.", ["Em cười là anh quên luôn mình đang mệt.", "Cảm ơn em đã kiên nhẫn dạy anh cách nói xin lỗi.", "Năm nay anh hứa ít thôi, làm nhiều hơn.", "Đi với em, đường kẹt xe cũng thành buổi hẹn."]),
 ("Lời chúc kỷ niệm ngày yêu gửi bạn trai", "Con trai cũng thích được khen, nói thẳng ra nha.", ["Cảm ơn anh vì lần nào em khóc anh cũng ngồi yên bên cạnh.", "Anh không nói nhiều, nhưng ngày mưa nào cũng tới đón.", "Em thích cái cách anh nhớ món em không ăn được.", "Kỷ niệm vui nha, người hay giả bộ không nhớ ngày."]),
 ("Lời chúc kỷ niệm ngày yêu hài hước", "Dành cho cặp hay chọc nhau.", ["Chúc mừng bạn đã chịu đựng mình thêm một năm.", "Hợp đồng yêu tự động gia hạn, không cần ký lại.", "Bảo hành một năm đã hết, vẫn không cho đổi trả.", "Quen nhau lâu vậy mà vẫn chưa thống nhất được ăn gì.", "Kỷ niệm này mình quên thì bạn nhắc, bạn quên thì mình giận."]),
 ("Lời chúc kỷ niệm ngày yêu bằng tiếng Anh", "Ngắn, đúng ngữ pháp, có nghĩa kèm theo.", ["Happy anniversary, my love! (Mừng ngày kỷ niệm, người thương của mình!)", "Happy one-year anniversary to us! (Mừng hai đứa tròn một năm!)", "Still my favorite person. (Vẫn là người mình thích nhất.)", "Here’s to many more years together. (Chúc hai đứa còn thật nhiều năm bên nhau.)"]),
])
b5 = dict(slug="loi-chuc-ky-niem-ngay-yeu-nhau", chum="valentine", ngay="2027-01-06", img=TY, nut="Lời chúc kỷ niệm ngày yêu", **anh("loi-chuc-ky-niem-ngay-yeu-nhau", "Lời chúc kỷ niệm ngày yêu nhau viết trên thiệp Chúc mừng bạn đã có được tôi, hình xe hơi hồng"),
  tt=f"{S5} lời chúc kỷ niệm ngày yêu nhau ngắn gọn", title=f"{S5} lời chúc kỷ niệm ngày yêu nhau ngắn gọn: 100 ngày, 1 năm, 1000 ngày",
  desc=f"{S5} lời chúc kỷ niệm ngày yêu nhau ngắn gọn, ý nghĩa, hài hước cho 100 ngày, 1 năm, 1000 ngày. Có câu tiếng Anh, mẫu thiệp và gợi ý quà 1 năm.",
  lead="Lời chúc kỷ niệm ngày yêu nhau nên có ba ý: nhắc một chuyện chỉ hai người biết, cảm ơn một điều cụ thể, rồi rủ người ấy đi tiếp. Câu ngắn dễ gửi nhất: “Cảm ơn vì hôm đó bạn đã gật đầu.” Dưới đây là câu viết sẵn theo từng mốc 100 ngày, 1 năm, 1000 ngày.",
  tk=["lời chúc kỷ niệm ngày yêu nhau", "lời chúc kỷ niệm ngày yêu nhau ngắn gọn", "lời chúc kỷ niệm 1 năm ngày yêu", "lời chúc kỷ niệm 100 ngày yêu nhau", "lời chúc kỷ niệm 1000 ngày yêu nhau", "lời chúc kỷ niệm ngày yêu nhau tiếng Anh", "kỷ niệm 1 năm yêu nhau tặng gì", "kỷ niệm 1 năm yêu nhau nên làm gì", "kỷ niệm 1 năm yêu nhau nên chúc gì"],
  than=f"""<h2>Chọn nhanh theo mốc kỷ niệm</h2>
{bang(["Mốc", "Câu gợi ý", "Làm thêm gì"], [("100 ngày", "“100 ngày, mình đã thuộc món bạn gọi.”", "Gọi đúng món đó cho người ấy"), ("200, 300 ngày", "“200 ngày rồi mà nhắn tin vẫn còn hồi hộp.”", "In một tấm hình chụp chung"), ("1 năm", "“Đủ bốn mùa có nhau rồi. Cho mình xin thêm vài vòng nữa.”", "Đi lại chỗ hẹn đầu tiên"), ("1000 ngày", "“Yêu lâu không phải hết hồi hộp, mà là thấy yên.”", "Viết một lá thư tay")])}
<h2>{S5} lời chúc kỷ niệm ngày yêu nhau</h2>
{M5}
<h2>Mẫu viết thiệp kỷ niệm 1 năm yêu nhau</h2>
<blockquote>Gửi em,<br>Ngày này năm ngoái, anh đứng dưới mưa mà cứ nói là không lạnh.<br>Cảm ơn em đã tin một người nói dối dở như vậy. Năm qua có em, ngày thường cũng thành ngày đáng nhớ.<br>Năm sau mình đi biển như đã hẹn nha.<br>Thương em, và ngày viết</blockquote>
<p>Muốn viết dài hơn thì chia theo từng mặt thiệp, bạn xem <a href="/bai-viet/cach-viet-thiep-bookcard/">cách viết thiệp gấp 4 mặt</a>.</p>
<h2>Kỷ niệm 1 năm yêu nhau nên làm gì, tặng gì?</h2>
{UL(["<b>Đi lại buổi hẹn đầu:</b> đúng quán, đúng món, chụp lại đúng góc.", "<b>In 12 tấm hình,</b> mỗi tháng một tấm, mặt sau ghi một câu.", "<b>Đơn xin gia hạn hợp đồng yêu:</b> hợp cặp hay đùa, có sẵn trong bài <a href=\"/bai-viet/don-xin-lam-nguoi-yeu/\">đơn xin làm người yêu</a>.", "<b>Bộ phiếu quà:</b> người ấy dùng dần cả năm, xem <a href=\"/bai-viet/phieu-qua-tang-nguoi-yeu/\">40 ý tưởng phiếu</a>.", "<b>Thiệp viết tay:</b> cất lại, sang năm lấy ra đọc chung."])}
<p>Gần tới 14/2 thì ghé thêm <a href="/bai-viet/tang-gi-cho-nguoi-yeu-valentine/">18 gợi ý quà Valentine</a>.</p>
<h2>Lỡ quên ngày kỷ niệm thì sao?</h2>
<p>Nói thật là mình quên, đừng bịa lý do. Sau đó làm một việc bù ngay trong ngày. Bạn có thể viết: “Mình quên ngày, nhưng không quên người. Tối nay cho mình chuộc lỗi nha.” Rồi đặt lịch nhắc cho năm sau.</p>
<h2>Thiệp có sẵn cho ngày kỷ niệm</h2>
{HINH("thiep-ky-niem", "Hai mẫu thiệp tình yêu chụp thật: Đưa tay đây nào mãi bên nhau bạn nhớ và Chúc mừng bạn đã có được tôi", 1200, 480)}
<p>[[sp:{TY}|Thiệp tình yêu viết tay]] giá <b>[[gia:{TY}]]</b>, mặt sau có dòng kẻ để bạn viết. Mẫu “Đưa tay đây nào, mãi bên nhau bạn nhớ” hợp cặp dịu dàng, “Chúc mừng bạn đã có được tôi” hợp cặp hay đùa. Bỏ vào [[sp:{BAO}|bao thư A6]] giá <b>[[gia:{BAO}]]</b> là thành món quà nhỏ.</p>{GIA}
{nhan("Sắp tới ngày mà chưa biết viết gì?", "Bạn kể hai người quen nhau ra sao, shop gợi ý mẫu thiệp và một câu đúng chuyện của hai bạn.", ["“Shop ơi, mình sắp kỷ niệm 1 năm, gợi ý giúp mình một mẫu thiệp nha.”", "“Shop ơi, bạn mình hay đùa, câu nào vui mà vẫn tình cảm ạ?”"])}""",
  faq=[("Lời chúc kỷ niệm ngày yêu nhau ngắn gọn nhất?", "“Thêm một năm, vẫn chọn em” hoặc “Cảm ơn vì hôm đó bạn đã gật đầu”. Câu ngắn mà nhắc đúng chuyện của hai người thì không cần viết dài."),
   ("Kỷ niệm 1 năm yêu nhau nên chúc gì?", "Nhắc một chuyện của năm đầu, cảm ơn một điều cụ thể, rồi nói một việc muốn làm cùng trong năm tới. Ví dụ: “Đủ bốn mùa có nhau rồi. Cho mình xin thêm vài vòng nữa.”"),
   ("Kỷ niệm ngày yêu nhau tiếng Anh viết sao?", "Viết “Happy anniversary!”. Tròn một năm thì viết “Happy one-year anniversary to us!”."),
   ("100 ngày yêu nhau tính từ ngày nào?", "Nhiều cặp tính ngày nhận lời là ngày thứ nhất, nên 100 ngày là 99 ngày sau đó. Hai bạn thống nhất một cách tính là được."),
   ("Kỷ niệm 1 năm yêu nhau tặng gì ít tiền?", "Thiệp viết tay, hình in có ghi chú phía sau, hoặc bộ phiếu quà tự làm. Phần đáng giá là kỷ niệm bạn viết vào.")])
BAI_THANG_1 = [b for b in (b1, b2, b3, b4, b5) if RA(b["ngay"])]
