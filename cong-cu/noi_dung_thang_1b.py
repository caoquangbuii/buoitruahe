"""Hai bài 8/1 và 9/1/2027, mỗi bài chỉ lên web từ ngày `ngay` (RA trong noi_dung_hot.py). Xem thử trước: đặt XEM_HET=1.
Hình: ../images/thang-1/ (vẽ từ ../../anh-bai-thang-1/ve_b.py)."""
from noi_dung_hot import UL, OL, RA
from noi_dung_thang_1 import BAO, THE, DL, SN, KH, BMN, anh, HINH, muc, bang, nhan, GIA

# ---------- 8/1: sinh nhật cô giáo ----------
S6, M6 = muc([
 ("Lời chúc sinh nhật cô giáo ngắn gọn", "Hợp ghi thiệp nhỏ, thẻ kèm hoa hoặc tin nhắn.", ["Em chúc cô sinh nhật vui, luôn khỏe và luôn cười.", "Chúc cô tuổi mới bình an, học trò ngoan, giấc ngủ tròn.", "Sinh nhật cô, em gửi một lời cảm ơn thật lòng.", "Chúc cô hôm nay được nhận nhiều niềm vui như cô vẫn cho tụi em.", "Em chúc cô một ngày không phải chấm bài.", "Chúc cô luôn thương nghề và được nghề thương lại."]),
 ("Lời chúc sinh nhật cô giáo chủ nhiệm từ học sinh", "Nhắc một việc cô đã làm cho lớp, cô sẽ nhớ ngay ai viết.", ["Cô nhớ tên từng đứa ngay tuần đầu. Hôm nay cả lớp nhớ ngày của cô.", "Em chúc cô sinh nhật vui. Cảm ơn cô đã hỏi em có ổn không, đúng hôm em không ổn.", "Lớp mình ồn thật, nhưng ai cũng thương cô.", "Chúc cô tuổi mới bớt phải nhắc “các em trật tự”.", "Cảm ơn cô đã tin tụi em trước khi tụi em tin mình.", "Cả lớp xin hứa ngoan trọn ngày hôm nay làm quà tặng cô."]),
 ("Lời chúc sinh nhật cô giáo chủ nhiệm của con", "Phụ huynh viết nên lễ phép, ngắn, nhắc một thay đổi của con.", ["Gia đình chúc cô sinh nhật vui và nhiều sức khỏe. Cảm ơn cô đã kiên nhẫn với cháu.", "Từ ngày học cô, cháu về nhà hay kể chuyện lớp. Gia đình cảm ơn cô và chúc cô tuổi mới an vui.", "Chúc cô luôn mạnh khỏe, công việc nhẹ nhàng, học trò tiến bộ mỗi ngày.", "Cháu nói cô cười đẹp lắm. Gia đình chúc cô hôm nay cười thật nhiều.", "Cảm ơn cô đã thương cháu như người nhà. Kính chúc cô một sinh nhật ấm áp."]),
 ("Lời chúc sinh nhật cô giáo mầm non", "Có thể viết theo giọng của bé, rồi để bé tô thêm một bông hoa.", ["Con chúc cô sinh nhật vui, cô ăn bánh nhiều nha cô.", "Con thương cô vì cô dỗ con ngủ trưa.", "Cô ơi, hôm nay con không khóc đâu, con tặng cô đó.", "Cảm ơn cô đã buộc tóc cho con thật đẹp. Con chúc cô vui cả ngày.", "Gia đình cảm ơn cô đã lo cho bé từng muỗng cơm. Chúc cô luôn khỏe và luôn yêu các con.", "Nhờ cô mà bé biết tự mang giày. Chúc cô sinh nhật thật vui."]),
 ("Lời chúc sinh nhật cô giáo cũ", "Xưng tên, năm học, lớp trước. Cô dạy nhiều lứa nên cần gợi nhớ.", ["Em là Minh, lớp 9A hồi đó hay ngồi bàn cuối. Em chúc cô sinh nhật vui và vẫn khỏe như ngày dạy tụi em.", "Lâu rồi em chưa ghé trường, nhưng câu cô dặn em vẫn còn dùng.", "Tụi em lớn hết rồi cô ơi, chỉ có cô trong trí nhớ là không già.", "Em đi làm rồi mới hiểu ngày xưa cô mệt cỡ nào. Em cảm ơn cô.", "Chúc cô tuổi mới bình an. Có dịp em xin về thăm cô."]),
 ("Lời chúc sinh nhật thầy giáo", "Giữ lễ phép, thêm một chút vui nếu thầy hay đùa.", ["Em chúc thầy sinh nhật vui, nhiều sức khỏe, giọng luôn vang.", "Cảm ơn thầy đã giảng lại lần thứ ba mà vẫn cười.", "Chúc thầy tuổi mới bình an, phấn trắng nhưng tóc đừng vội trắng.", "Em nhớ thầy nhất ở câu “sai thì làm lại”. Em kính chúc thầy sinh nhật vui.", "Chúc thầy có thật nhiều học trò giỏi hơn em."]),
 ("Lời chúc sinh nhật cô giáo bằng tiếng Anh", "Dùng cho cô dạy tiếng Anh, câu đơn giản là đủ.", ["Happy birthday, dear teacher! (Chúc mừng sinh nhật cô giáo thân yêu!)", "Thank you for believing in me. (Cảm ơn cô đã tin em.)", "Wishing you a day as kind as you are. (Chúc cô một ngày dịu dàng như cô.)"]),
])
b6 = dict(slug="loi-chuc-sinh-nhat-co-giao", chum="sinh-nhat", ngay="2027-01-08", img=SN, nut="Lời chúc sinh nhật cô giáo", **anh("loi-chuc-sinh-nhat-co-giao", "Lời chúc sinh nhật cô giáo của phụ huynh và học sinh, kèm thiệp Happy Birthday nền vàng"),
  tt=f"{S6} lời chúc sinh nhật cô giáo ngắn gọn, ý nghĩa", title=f"{S6} lời chúc sinh nhật cô giáo chủ nhiệm, cô mầm non, cô giáo cũ",
  desc=f"{S6} lời chúc sinh nhật cô giáo ngắn gọn cho học sinh và phụ huynh: cô chủ nhiệm, cô mầm non, cô giáo cũ, thầy giáo. Kèm mẫu thiệp và gợi ý tặng gì.",
  lead="Lời chúc sinh nhật cô giáo nên có ba ý: chúc sức khỏe, cảm ơn một việc cô đã làm và ký tên rõ ràng. Câu ngắn dễ dùng nhất là “Em chúc cô sinh nhật vui, luôn khỏe và luôn cười”. Dưới đây là câu viết sẵn cho học sinh, cho phụ huynh và cho học trò cũ.",
  tk=["lời chúc sinh nhật cô giáo", "lời chúc sinh nhật cô giáo ngắn gọn", "lời chúc sinh nhật cô giáo chủ nhiệm", "lời chúc sinh nhật cô giáo chủ nhiệm của con", "lời chúc sinh nhật cô giáo mầm non", "lời chúc sinh nhật cô giáo cũ", "lời chúc sinh nhật thầy giáo", "viết thiệp sinh nhật tặng cô giáo", "sinh nhật cô giáo tặng gì"],
  than=f"""<h2>Chọn nhanh: ai viết, viết cho cô nào?</h2>
{bang(["Người viết", "Câu gợi ý", "Xưng hô"], [("Học sinh gửi cô chủ nhiệm", "“Cảm ơn cô đã tin tụi em trước khi tụi em tin mình.”", "Em, cô"), ("Phụ huynh gửi cô của con", "“Cảm ơn cô đã kiên nhẫn với cháu.”", "Gia đình, cháu, cô"), ("Bé gửi cô mầm non", "“Con thương cô vì cô dỗ con ngủ trưa.”", "Con, cô"), ("Học trò cũ", "“Lâu rồi em chưa ghé trường, nhưng câu cô dặn em vẫn còn dùng.”", "Em, cô, ghi thêm lớp cũ")])}
<h2>{S6} lời chúc sinh nhật cô giáo theo từng trường hợp</h2>
{M6}
<h2>Cách viết thiệp sinh nhật tặng cô giáo</h2>
{OL(["<b>Mở đầu:</b> “Kính gửi cô Lan” hoặc “Thương gửi cô Lan”, có tên cô.", "<b>Chúc:</b> một câu về sức khỏe, niềm vui.", "<b>Cảm ơn:</b> một việc cô đã làm, càng cụ thể càng tốt.", "<b>Ký tên:</b> tên học sinh, lớp. Phụ huynh thì ghi “Phụ huynh bé …”."])}
<h3>Mẫu của học sinh</h3>
<blockquote>Kính gửi cô Lan,<br>Em chúc cô sinh nhật thật vui và nhiều sức khỏe.<br>Em cảm ơn cô đã ở lại sau giờ học giảng cho em bài hình. Lần đó em được 8 điểm, em vẫn giữ tờ kiểm tra.<br>Học trò của cô, Ngọc, lớp 8A2</blockquote>
<h3>Mẫu của phụ huynh</h3>
<blockquote>Kính gửi cô Hạnh,<br>Gia đình chúc cô sinh nhật an vui, mạnh khỏe.<br>Hồi đầu năm bé An còn khóc trước cổng, bây giờ sáng nào cũng giục mẹ đi sớm. Gia đình cảm ơn cô nhiều.<br>Phụ huynh bé An, lớp Lá 1</blockquote>
<h2>Sinh nhật cô giáo nên tặng gì?</h2>
<p>Món nhỏ, có chữ viết tay, thường dễ nhận và dễ giữ hơn món đắt tiền.</p>
{UL(["<b>Thiệp cả lớp cùng ký:</b> mỗi bạn một dòng, chừa giữa cho lời chúc chung.", "<b>Bookmark kẹp sách:</b> hợp cô hay đọc, xem [[sp:" + BMN + "|bookmark nhựa dễ thương]].", "<b>Một bó hoa nhỏ kèm thẻ:</b> xem [[sp:" + THE + "|thẻ lời chúc may mắn]].", "<b>Hình chụp cả lớp:</b> mặt sau ghi ngày và tên lớp.", "<b>Với cô mầm non:</b> tranh bé tự vẽ, ba mẹ viết thêm một câu phía dưới."])}
<p>Trường con có quy định về quà tặng thì bạn làm theo quy định. Khi chưa rõ, một tấm thiệp là đủ.</p>
<h2>Thiệp nào hợp tặng cô?</h2>
{HINH("thiep-sinh-nhat-18", "Hai mẫu thiệp sinh nhật chụp thật, mẫu Happy Birthday nền vàng hợp tặng cô giáo", 1200, 480)}
<p>Trong [[sp:{SN}|thiệp sinh nhật viết tay]], mẫu “Happy Birthday” nền vàng lịch sự hơn các mẫu đùa, nên hợp với cô. Mặt sau có dòng kẻ để viết. Giá <b>[[gia:{SN}]]</b>, bỏ vào [[sp:{BAO}|bao thư A6]] giá <b>[[gia:{BAO}]]</b>.</p>{GIA}
<p>Xem thêm: <a href="/bai-viet/thiep-sinh-nhat-de-thuong/">cách viết thiệp sinh nhật cho mọi người</a>, <a href="/bai-viet/cach-viet-thiep-bookcard/">cách viết thiệp gấp 4 mặt</a>.</p>
{nhan("Sắp tới sinh nhật cô mà chưa biết viết gì?", "Bạn nói cô dạy lớp nào, bạn là học sinh hay phụ huynh. Shop gợi ý mẫu thiệp và một câu cho đúng.", ["“Shop ơi, sinh nhật cô chủ nhiệm của con mình, gợi ý giúp một mẫu thiệp và một câu nha.”", "“Shop ơi, lớp mình muốn cả lớp cùng ký, mẫu nào rộng chỗ viết ạ?”"])}""",
  faq=[("Lời chúc sinh nhật cô giáo ngắn gọn nhất là gì?", "“Em chúc cô sinh nhật vui, luôn khỏe và luôn cười.” Có thêm chỗ thì viết một câu cảm ơn về việc cô đã làm cho bạn."),
   ("Phụ huynh viết lời chúc sinh nhật cô giáo của con thế nào?", "Xưng “gia đình”, gọi con là “cháu” hoặc “bé”. Ví dụ: “Gia đình chúc cô sinh nhật vui và nhiều sức khỏe. Cảm ơn cô đã kiên nhẫn với cháu.” Cuối thư ghi “Phụ huynh bé …”."),
   ("Sinh nhật cô giáo mầm non tặng gì?", "Tranh bé tự vẽ kèm một câu của ba mẹ, thiệp viết tay hoặc bó hoa nhỏ. Nếu trường có quy định về quà tặng thì làm theo quy định."),
   ("Nhắn tin chúc sinh nhật cô giáo cũ nên mở đầu sao?", "Xưng tên, lớp, năm học trước, ví dụ “Em là Minh, lớp 9A năm 2018”. Sau đó mới chúc và nhắc một kỷ niệm."),
   ("Có nên viết lời chúc hài hước cho cô giáo không?", "Được, nếu cô hay đùa với lớp. Tránh đùa về tuổi, ngoại hình, chuyện chồng con. Viết cho cô mới quen thì chọn câu lễ phép.")])

# ---------- 9/1: tốt nghiệp ----------
S7, M7 = muc([
 ("Lời chúc tốt nghiệp ngắn gọn", "Vừa thiệp nhỏ, vừa thẻ kẹp bó hoa.", ["Chúc mừng tốt nghiệp! Bạn làm được rồi.", "Học xong rồi, thở một cái đi đã.", "Chúc bạn ra trường vững bước, đi đâu cũng gặp người tốt.", "Tấm bằng này có công của những đêm thức trắng.", "Chúc mừng tân cử nhân!", "Từ nay đường dài, cứ đi theo nhịp của mình.", "Mừng ngày ra trường, thương cả quãng đường đã qua."]),
 ("Lời chúc tốt nghiệp hài hước", "Hợp bạn thân, người hay đùa.", ["Chúc mừng bạn, từ nay hết được giảm giá sinh viên.", "Hết deadline của thầy, tới deadline của sếp.", "Chúc bạn có việc làm trước khi hết tiền làm lễ.", "Bằng tốt nghiệp đẹp, hình tốt nghiệp còn đẹp hơn.", "Chúc mừng! Từ nay thứ Hai mới thật sự là thứ Hai.", "Bạn đã qua môn cuối. Môn tiếp theo tên là đi làm."]),
 ("Lời chúc tốt nghiệp đại học cho bạn thân", "Nhắc chuyện hai đứa đã trải qua cùng nhau.", ["Từ hồi hỏi nhau phòng học ở đâu, giờ hai đứa mặc áo cử nhân.", "Cảm ơn vì đã cho tui mượn vở suốt bốn năm.", "Mai mốt đi làm xa, nhớ vẫn là hội ăn khuya của tui.", "Có hôm bạn định bỏ cuộc. Hôm nay nhìn bạn, tui vui muốn khóc.", "Ra trường rồi, nhưng nhóm chat thì cấm giải tán."]),
 ("Lời chúc tốt nghiệp cho người yêu", "Tự hào trước, tình cảm sau.", ["Hôm nay em đẹp nhất trường. Anh nói với tư cách người đã chờ em thi xong.", "Anh cố gắng thế nào, em đều thấy hết.", "Chúc mừng người thương ra trường. Từ nay mình tính chuyện xa hơn chút nha.", "Bốn năm em học, bốn năm anh học cách chờ em. Hai đứa cùng tốt nghiệp.", "Tự hào về bạn, hôm nay và cả những hôm chưa ai vỗ tay."]),
 ("Lời chúc tốt nghiệp cho em gái, em trai", "Giọng anh chị, vừa chọc vừa thương.", ["Em gái ra trường rồi, từ nay tới lượt em trả tiền trà sữa.", "Hồi nhỏ em khóc đòi nghỉ học, giờ em mặc áo cử nhân. Chị tự hào lắm.", "Đi làm mệt thì về, anh vẫn để phần cơm.", "Em cứ thử, sai thì về nhà mình tính tiếp.", "Em trai giỏi lắm. Nói một lần thôi nên nhớ kỹ nha."]),
 ("Lời chúc tốt nghiệp cho con", "Ba mẹ viết ngắn thôi, con sẽ giữ rất lâu.", ["Ba mẹ mừng vì con học xong, và mừng hơn vì con đã không bỏ cuộc.", "Con đi làm chưa giỏi ngay cũng không sao. Ba mẹ đợi được.", "Ngày đầu đưa con vào lớp một, mẹ khóc. Hôm nay mẹ cười.", "Tấm bằng là của con, còn niềm vui thì cho ba mẹ xin một nửa.", "Con cứ bay cao, nhà vẫn ở đây."]),
 ("Lời chúc tốt nghiệp cho anh, chị", "Lễ phép mà gần gũi.", ["Chúc mừng chị ra trường. Chị là lý do em ráng học.", "Chúc anh tốt nghiệp vui, sớm có việc đúng ý.", "Chị học xong rồi, giờ cho em xin lại bộ đề nha.", "Nhà mình có thêm một cử nhân, em khoe cả xóm rồi."]),
 ("Lời chúc tốt nghiệp cấp 2, cấp 3", "Dùng ký áo, viết lưu bút cũng hợp.", ["Hết cấp hai rồi, chúc bạn vào đúng trường mình thích.", "Ba năm cấp ba gói lại trong một tấm hình, nhớ giữ kỹ.", "Chúc bạn đậu nơi mong muốn, và nếu chưa đậu thì vẫn đi được đường khác.", "Mai mốt mỗi đứa một nơi, gặp lại nhớ gọi tên cũ.", "Lớp mình tan, tình bạn không tan."]),
 ("Lời chúc tốt nghiệp bằng tiếng Anh", "Câu ngắn, có nghĩa kèm theo.", ["Congratulations, graduate! (Chúc mừng tân cử nhân!)", "You did it! So proud of you. (Bạn làm được rồi! Tự hào về bạn lắm.)", "The best is yet to come. (Điều đẹp nhất còn ở phía trước.)", "Class dismissed! (Tan học rồi!)"]),
 ("Lời chúc tốt nghiệp bằng tiếng Trung, tiếng Hàn, tiếng Nhật", "Mỗi thứ tiếng một câu dùng được với mọi người.", ["毕业快乐！ (Tiếng Trung: tốt nghiệp vui vẻ!)", "졸업을 축하합니다! (Tiếng Hàn: chúc mừng tốt nghiệp!)", "ご卒業おめでとうございます。 (Tiếng Nhật: chúc mừng tốt nghiệp.)"]),
])
b7 = dict(slug="loi-chuc-tot-nghiep", chum="thu-postcard", ngay="2027-01-09", img=KH, nut="Lời chúc tốt nghiệp", **anh("loi-chuc-tot-nghiep", "Lời chúc tốt nghiệp viết trên thiệp Giấy chứng nhận Tốt nghiệp viền xanh, huy hiệu mèo đội mũ cử nhân"),
  tt=f"{S7} lời chúc tốt nghiệp ngắn gọn, hài hước, ý nghĩa", title=f"{S7} lời chúc tốt nghiệp ngắn gọn, hài hước cho bạn thân, người yêu, em gái, con",
  desc=f"{S7} lời chúc tốt nghiệp ngắn gọn, hài hước cho bạn thân, người yêu, em gái, con. Có câu cấp 2, cấp 3, tiếng Anh, mẫu viết thiệp và gợi ý tặng gì.",
  lead="Lời chúc tốt nghiệp hay thường có ba ý: chúc mừng, nhắc một đoạn vất vả bạn đã thấy, rồi chúc chặng sắp tới. Câu ngắn dùng được với mọi người: “Chúc mừng tốt nghiệp! Bạn làm được rồi.” Dưới đây là câu viết sẵn cho từng người nhận, và cách ghi thiệp tốt nghiệp trong 4 dòng.",
  tk=["lời chúc tốt nghiệp", "lời chúc tốt nghiệp ngắn gọn", "lời chúc tốt nghiệp hài hước", "lời chúc tốt nghiệp đại học", "lời chúc tốt nghiệp cho bạn thân", "lời chúc tốt nghiệp đại học cho người yêu", "lời chúc tốt nghiệp cho em gái", "lời chúc tốt nghiệp cho con", "lời chúc tốt nghiệp cấp 2 ngắn gọn", "lời chúc tốt nghiệp tiếng Anh", "thiệp tốt nghiệp nên ghi gì", "tốt nghiệp tặng gì"],
  than=f"""<h2>Chọn nhanh: tặng ai thì ghi câu nào?</h2>
{bang(["Người nhận", "Câu gợi ý", "Tặng kèm"], [("Bạn thân", "“Ra trường rồi, nhưng nhóm chat thì cấm giải tán.”", "Thiệp giấy chứng nhận vui"), ("Người yêu", "“Tự hào về bạn, hôm nay và cả những hôm chưa ai vỗ tay.”", "Hoa và thiệp viết tay"), ("Em gái, em trai", "“Em cứ thử, sai thì về nhà mình tính tiếp.”", "Phong bì nhỏ, thẻ lời chúc"), ("Con", "“Con cứ bay cao, nhà vẫn ở đây.”", "Thư tay của ba mẹ")])}
<h2>{S7} lời chúc tốt nghiệp theo người nhận</h2>
{M7}
<h2>Thiệp tốt nghiệp nên ghi gì?</h2>
{OL(["<b>Gọi tên</b> người nhận theo cách bạn vẫn gọi.", "<b>Chúc mừng</b> bằng một câu ngắn.", "<b>Nhắc một chuyện thật:</b> môn học lại, đêm làm đồ án, chuyến xe về quê.", "<b>Chúc chặng tới,</b> rồi ký tên và ghi ngày."])}
<blockquote>Gửi Vy,<br>Chúc mừng tân cử nhân! Tui vẫn nhớ đêm bạn mất file đồ án, ngồi khóc rồi làm lại từ đầu.<br>Người làm lại được từ đầu thì đi đâu cũng sống được.<br>Chúc bạn sớm có chỗ làm vui, sếp hiền.<br>Bạn cùng phòng của Vy, Thảo</blockquote>
<h2>Tốt nghiệp tặng gì ngoài hoa?</h2>
{UL(["<b>Thiệp viết tay:</b> thứ người nhận còn đọc lại khi hoa đã tàn.", "<b>Bạn nam:</b> sổ tay, bút, ví thẻ hoặc bữa ăn cả nhóm.", "<b>Bạn sắp đi làm:</b> bình nước, túi vải, đồ dùng để bàn.", "<b>Hình in cả nhóm:</b> mặt sau mỗi người ghi một câu.", "<b>Bạn hay đùa:</b> một tờ <a href=\"/bai-viet/giay-khen-vui/\">giấy khen vui</a> ghi đúng “thành tích” bốn năm."])}
<h2>Thiệp Giấy chứng nhận Tốt nghiệp</h2>
{HINH("thiep-tot-nghiep", "Hai thiệp giấy chứng nhận chụp thật: Tốt nghiệp viền xanh dương và Bạn giỏi viền xanh lá, đều có dòng trống để điền tên", 1200, 500)}
<p>[[sp:{KH}|Thiệp giấy khen, giấy chứng nhận vui]] có mẫu Tốt nghiệp viền xanh, huy hiệu mèo đội mũ cử nhân. Bạn điền tên vào dòng “Nhiệt liệt chúc mừng”, phía dưới in sẵn lời đùa: “Tạm biệt bài vở, chào đón công sở văn phòng, deadline và những buổi sáng thứ hai không muốn ra khỏi giường.”</p>
<p>Người nhận thích lời dịu hơn thì chọn mẫu Bạn giỏi. Mỗi thiệp giá <b>[[gia:{KH}]]</b>, bỏ vào [[sp:{BAO}|bao thư A6]] giá <b>[[gia:{BAO}]]</b>. Muốn tự viết nhiều thì dùng [[sp:{DL}|thiệp động lực]] giá <b>[[gia:{DL}]]</b>.</p>{GIA}
<p>Bạn còn thi thì xem <a href="/bai-viet/loi-chuc-thi-tot/">lời chúc thi tốt</a>. Bạn đang chưa có việc thì gửi <a href="/bai-viet/loi-dong-vien-ban-be/">lời động viên bạn bè</a>.</p>
{nhan("Lễ tốt nghiệp sắp tới, bạn cần thiệp cho ai?", "Bạn nói người nhận là ai, tính vui hay hiền, ngày lễ là ngày nào. Shop gợi ý mẫu và một câu ghi thiệp.", ["“Shop ơi, em gái mình sắp tốt nghiệp, gợi ý giúp mình một mẫu thiệp và một câu nha.”", "“Shop ơi, lễ tốt nghiệp ngày …, đặt bây giờ kịp nhận không ạ?”"])}""",
  faq=[("Lời chúc tốt nghiệp ngắn gọn nhất là gì?", "“Chúc mừng tốt nghiệp! Bạn làm được rồi.” Câu này dùng được cho bạn bè, em út và đồng nghiệp trẻ."),
   ("Thiệp tốt nghiệp nên ghi gì?", "Ghi tên người nhận, một câu chúc mừng, một chuyện vất vả có thật mà bạn đã thấy, rồi lời chúc cho chặng tới. Bốn dòng là đủ."),
   ("Chúc mừng tốt nghiệp tiếng Anh viết sao?", "Viết “Congratulations, graduate!” hoặc “You did it! So proud of you.”"),
   ("Dự lễ tốt nghiệp của bạn thì tặng gì?", "Hoa để chụp hình và thiệp để giữ lại. Muốn thiết thực hơn thì tặng sổ tay, bút, bình nước dùng khi đi làm."),
   ("Bạn tốt nghiệp trễ thì chúc thế nào?", "Chúc mừng như mọi người, đừng nhắc chuyện trễ. Ví dụ: “Mừng ngày ra trường, thương cả quãng đường đã qua.”"),
   ("Mua thiệp tốt nghiệp ở đâu, giá bao nhiêu?", f"Buổi Trưa Hè bán [[sp:{KH}|thiệp Giấy chứng nhận Tốt nghiệp]] trên Shopee, giá [[gia:{KH}]], ghi nhận ngày [[ngay]].")])
BAI_THANG_1B = [b for b in (b6, b7) if RA(b["ngay"])]
