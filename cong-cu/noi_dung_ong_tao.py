"""Bài ngày ông Công ông Táo 2027 (đăng 27/12/2026). Nối vào BAI_TET trong tao_trang.py. Hình: anh-bai-tet/ve_tao.py.
Đã tra: 23 tháng Chạp Bính Ngọ = thứ Bảy 30/1/2027. Nguồn: VnExpress 4707266 (giờ, lễ vật, tự khấn), Tri Thức Znews 1291733 (ba miền), VOH 514448 (cá chép), VTC News 849276 (sự tích).
Văn khấn do shop soạn theo bố cục chung, không chép nguyên bài của báo."""
from noi_dung_tet import b, ds, THIEP
from noi_dung_tet_tre import N, m, khung, bang
VNE = "https://vnexpress.net/nghi-thuc-cung-ong-tao-4707266.html"; ZN = "https://znews.vn/luu-y-khi-bay-mam-cung-ong-cong-ong-tao-post1291733.html"
VOH = "https://voh.com.vn/thuong-thuc/ca-chep-cung-ong-cong-ong-tao-514448.html"; VTC = "https://vtcnews.vn/nguon-goc-y-nghia-ngay-tet-ong-cong-ong-tao-ar849276.html"
BAI_ONG_TAO = [
b("ngay-ong-tao-2027", "Ngày ông Táo 2027", "Ngày ông Táo 2027: cúng giờ nào, mâm cúng, văn khấn",
  "Ngày ông Táo 2027 là ngày nào? Giờ cúng, mâm cúng và văn khấn",
  "Ngày ông Công ông Táo 2027 là thứ Bảy 30/1/2027 (23 tháng Chạp). Giờ cúng, mâm cúng ba miền, văn khấn ngắn, cách thả cá chép và sự tích.",
  "Ngày ông Công ông Táo 2027 là <b>thứ Bảy 30/1/2027</b>, tức 23 tháng Chạp năm Bính Ngọ, trước mùng Một Tết đúng 7 ngày. Nhiều nhà cúng buổi sáng, xong trước 12 giờ trưa. Bận thì cúng tối 22 hoặc trước 23 giờ ngày 23 cũng được. Mâm cúng gọn chỉ cần hương, hoa, trái cây, bánh kẹo, chén nước, ba bộ mũ áo giấy và cá chép.",
  "Ba chiếc mũ ông Công ông Táo bên bếp lửa và cá chép đỏ, minh họa ngày 23 tháng Chạp",
  "<h2>Ngày ông Táo 2027 là ngày mấy, cúng mấy giờ?</h2>" +
  '<table class="xuong"><tbody><tr><th>Dương lịch</th><td>Thứ Bảy 30/1/2027</td></tr><tr><th>Âm lịch</th><td>23 tháng Chạp năm Bính Ngọ</td></tr><tr><th>Giờ hay chọn</th><td>Buổi sáng, xong trước 12 giờ trưa</td></tr><tr><th>Trễ nhất</th><td>Trước 23 giờ ngày 23</td></tr><tr><th>Cúng sớm</th><td>Trưa hoặc tối thứ Sáu 29/1 (22 tháng Chạp)</td></tr><tr><th>Đón ông Táo về</th><td>Đêm giao thừa thứ Sáu 5/2/2027</td></tr></tbody></table>' +
  f"""<p>Giờ cúng mỗi nơi nói một khác. {N(VNE, "VnExpress")} ghi rằng ngày 23 không cần chọn giờ, cúng xong trước 23 giờ là được. Nhà thả cá sống thì hay làm trước giờ trưa. Bạn theo nếp nhà mình là đúng nhất.</p>
<h2>Mâm cúng ông Công ông Táo gồm những gì?</h2>
""" + bang(("Mức", "Gồm có", "Hợp với"), ("Gọn nhất", "Hương, đèn, chén nước, trái cây hoặc bánh kẹo", "Phòng trọ, người ở một mình"), ("Vừa đủ", "Thêm hoa, trầu cau, xôi hoặc chè, ba bộ mũ áo giấy, cá chép giấy", "Nhà ít người"), ("Đầy đủ", "Thêm gà luộc, giò, canh, rau xào, ba chén rượu, đĩa gạo, đĩa muối", "Nhà nhiều thế hệ")) +
  f"""<p>Ba bộ mũ áo dành cho hai ông và một bà. {N(ZN, "Tri Thức Znews")} mô tả mũ của Táo ông có cánh chuồn, mũ của Táo bà không có. Món ngọt thì nên có, vì dân gian mong ông Táo “ngọt miệng” khi thưa chuyện nhà mình.</p>
<h2>Cúng ông Táo miền Bắc, Trung, Nam khác nhau chỗ nào?</h2>
""" + bang(("Miền", "Nét riêng thường gặp"), ("Bắc", "Cá chép sống để trong chậu nước cạnh mâm, cúng xong đem thả"), ("Trung", "Thay cá bằng ngựa giấy có dây cương. Ở Huế có nhà thay cát lư hương, tiễn tượng Táo cũ bằng đất nung"), ("Nam", "Hoa tươi, nhang, đèn, ba ly nước, bộ giấy “cò bay ngựa chạy” và kẹo thèo lèo")) +
  f"""<p>Đây là nét thường gặp, không đúng cho mọi nhà. Nhà có dâu rể hai miền thì chọn mỗi bên một món, ai cũng thấy Tết của mình trong đó.</p>
<h2>Văn khấn ông Công ông Táo ngắn gọn, dễ đọc</h2>
<p>Chủ nhà tự khấn được, không cần mời thầy. Hai bài dưới đây do Buổi Trưa Hè soạn theo bố cục chung: xưng tên, thưa ngày, dâng lễ, cảm ơn, xin lỗi, cầu mong. Nhà bạn có bài ông bà truyền lại thì nên dùng bài đó.</p>
<h3>Bài đầy đủ</h3>""" +
  khung("Con kính lạy chín phương Trời, mười phương chư Phật.", "Con kính lạy ngài Đông Trù Tư Mệnh Táo Phủ Thần Quân.", "Con kính lạy các vị thần linh cai quản trong nhà, trong đất này.", "", "Hôm nay là ngày 23 tháng Chạp năm Bính Ngọ. Con là (họ và tên), cùng cả nhà ở tại (địa chỉ).", "Nhà con sửa soạn hương hoa, trà quả, mũ áo, cá chép, kính dâng lên các ngài.", "", "Một năm qua, nhờ các ngài coi sóc, bếp nhà con còn đỏ lửa, người trong nhà còn ngồi chung mâm. Chúng con xin tạ ơn.", "Trong năm có lời nặng, có việc sai, chúng con xin nhận lỗi và hứa sửa: (nói điều muốn sửa).", "", "Kính tiễn các ngài về trời. Xin các ngài thưa giúp điều lành, cho nhà con năm Đinh Mùi khỏe mạnh, thuận hòa, làm ăn ngay thẳng và no đủ.", "Đêm giao thừa, chúng con kính mong được đón các ngài về lại bếp nhà.", "", "Chúng con lễ mọn lòng thành, cúi xin các ngài chứng giám.") +
  "<h3>Bài ngắn cho người bận</h3>" +
  khung("Con kính lạy ông Công, ông Táo. Con là (họ và tên), ở (địa chỉ).", "Hôm nay 23 tháng Chạp, con dâng chút lễ mọn tiễn ông bà về trời.", "Con cảm ơn một năm bếp ấm, xin lỗi những điều con làm chưa tốt.", "Xin ông bà nói giúp điều hay, cho nhà con năm mới bình an. Con kính lạy.") +
  "<h2>Thứ tự cúng ông Táo trong một buổi sáng</h2><ol><li><b>Tối 29/1:</b> lau bếp, mua hoa quả và đồ giấy.</li><li><b>7 đến 8 giờ sáng 30/1:</b> nấu xôi hoặc chè, mua cá.</li><li><b>9 giờ:</b> bày lễ ở bàn thờ hoặc chỗ sạch gần bếp, thắp hương, đọc văn khấn.</li><li><b>Hương tàn:</b> hóa mũ áo giấy trong chậu kim loại, ngoài trời, có người đứng trông. Phòng trọ, chung cư thì bỏ qua bước đốt.</li><li><b>Trước trưa:</b> thả cá, rồi cả nhà ăn cơm.</li></ol>" +
  f"""<h2>Thả cá chép ngày ông Táo sao cho cá sống?</h2>
<p>Dân gian kể cá chép hóa rồng nên chở được ông Táo về trời. {N(VOH, "VOH")} cho biết cá thật hay cá giấy đều được, đã dùng loại này thì thôi loại kia.</p>""" +
  ds("Mua một hoặc ba con, chọn con bơi khỏe, mua sát giờ cúng.", "Đựng trong chậu rộng. Nước máy còn mùi clo dễ làm cá chết, nên hứng sẵn từ hôm trước.", "Chọn hồ, sông nước sạch và nơi cho phép thả. Đứng chỗ bằng phẳng, trẻ em phải có người lớn đi cùng.", "Hạ chậu sát mặt nước cho cá tự bơi ra. Đừng ném từ trên cầu.", "Mang túi ni lông về. Đừng đổ tro, chân nhang xuống nước.", "Không có chỗ thả thì dùng cá giấy tự gấp, hoặc cá bằng xôi, bằng thạch.") +
  f"""<h2>Sự tích ông Táo: vì sao là hai ông một bà?</h2>
<p>Chuyện có nhiều bản kể. Bản quen thuộc theo {N(VTC, "VTC News")} thế này: Trọng Cao và Thị Nhi lấy nhau lâu mà không có con, sinh ra cãi vã. Thị Nhi bị đuổi đi, sau thành vợ của Phạm Lang hiền lành. Trọng Cao hối hận đi tìm, hết tiền phải ăn xin, tình cờ gõ đúng cửa nhà vợ cũ. Thị Nhi đãi cơm rồi giấu chồng cũ trong đống rơm. Phạm Lang không biết, đốt rơm lấy tro bón ruộng. Trọng Cao mất trong lửa, Thị Nhi thương xót lao vào, Phạm Lang cứu vợ cũng mất theo. Ngọc Hoàng cảm động, cho cả ba làm thần Bếp.</p>
<p>Kể cho trẻ nhỏ, bạn có thể dừng ở ý: ba người thương nhau nên cùng giữ lửa cho mọi nhà. Bản dịu hơn cho bé nằm trong bài <a href="/bai-viet/ke-chuyen-tet-cho-be/">kể chuyện Tết cho bé</a>.</p>
<h2>Người trẻ ở trọ, ở xa thì đón ngày ông Táo thế nào?</h2>""" +
  ds("<b>Ở phòng trọ:</b> lau bếp, bày đĩa trái cây và ly nước, đọc bài khấn ngắn. Không đốt vàng mã trong phòng, thắp nhang thì đứng trông tới khi tàn.", "<b>Ở xa nhà:</b> gọi video lúc ba mẹ cúng, nhờ ba mẹ thắp giùm một nén.", f"<b>Nhà có con nhỏ:</b> cho bé tô màu cá chép, gấp mũ giấy. Xem thêm <a href=\"/bai-viet/trang-tri-tet-bang-giay/\">trang trí Tết bằng giấy</a>.", "<b>Viết “sớ Táo Quân” gia đình:</b> mỗi người ghi một điều vui, một điều muốn sửa trong năm, rồi đọc cho nhau nghe trong bữa cơm.", f"<b>Gửi lời chúc sớm:</b> còn một tuần là Tết, vừa đủ để viết <a href=\"/danh-muc/thiep/\">thiệp giấy</a> hoặc {THIEP}.") +
  "<h2>16 lời chúc và caption ngày ông Táo</h2>" +
  m("Nhắn ba mẹ, ông bà", "Ngắn, gửi buổi sáng 23.", "Ông Táo về trời, còn con sắp về nhà. Ba mẹ chờ con nha.", "Con chúc bếp nhà mình năm mới lúc nào cũng thơm và đông người ăn.", "Bữa nay mẹ nấu ít thôi, để dành sức chờ tụi con về nấu chung.", "Con nhờ ông Táo thưa giùm: ba mẹ con là tốt nhất.") +
  m("Nhắn bạn bè, đồng nghiệp", "Vui mà không chê ai.", "Năm nay tui ngoan, ông Táo xác nhận giùm nha.", "Chúc bạn hôm nay được báo cáo toàn điều hay.", "Cá chép đi rồi, deadline cũng đi luôn cho nhẹ.", "Còn bảy ngày nữa Tết, ráng lên chút xíu nữa thôi.") +
  m("Nhắn người thương", "Dễ thương, dễ gửi.", "Anh khai hết với ông Táo rồi: năm nay anh thương em nhiều.", "Sang năm mình góp gạo chung một bếp nha.", "Ông Táo có đôi có bạn, còn em có anh là đủ.", "Nhờ ông Táo xin giùm: năm tới tụi mình vẫn cãi nhau rồi vẫn làm lành.") +
  m("Caption đăng ảnh", "Hợp ảnh mâm cúng, góc bếp, con cá chép.", "23 tháng Chạp, bếp sạch, lòng nhẹ.", "Tiễn ông Táo, đón Tết về.", "Cá chép nhỏ, chuyến đi dài.", "Sớ năm nay ngắn: cả nhà vẫn khỏe.") +
  """<h2>Cúng ông Táo cần tránh điều gì?</h2>""" +
  ds("Mua sắm quá sức. Lễ nhỏ mà cả nhà có mặt vẫn hơn.", "Đốt nhang, vàng mã gần rèm cửa, bình ga, hoặc bỏ đi khi lửa còn cháy.", "Thả cá xuống nước bẩn, ném cá, xả rác xuống hồ.", "Cãi nhau vì cúng đúng hay sai giờ. Mỗi vùng một nếp.") +
  """<p>Tiễn ông Táo xong là vào tuần dọn nhà. Bạn xem tiếp <a href="/bai-viet/chuan-bi-tet-can-lam-gi/">việc cần làm trước Tết</a> và <a href="/bai-viet/bai-cung-giao-thua-2027/">bài cúng giao thừa 2027</a>.</p>""",
  [("Ngày ông Táo 2027 là ngày nào?", "Là thứ Bảy 30/1/2027 dương lịch, tức 23 tháng Chạp năm Bính Ngọ, trước mùng Một Tết Đinh Mùi 7 ngày."),
   ("Cúng ông Táo mấy giờ là tốt nhất?", "Nhiều nhà cúng buổi sáng ngày 23, xong trước 12 giờ trưa. Không có giờ bắt buộc, cúng xong trước 23 giờ là được."),
   ("Cúng ông Táo trước ngày 23 được không?", "Được. Nhiều nhà cúng trưa hoặc tối 22 tháng Chạp, tức thứ Sáu 29/1/2027, để kịp giờ đi làm."),
   ("Cúng ông Táo cần mấy con cá chép?", "Một hoặc ba con đều được. Bạn có thể dùng cá sống, cá giấy, hoặc cá làm bằng xôi, bằng thạch."),
   ("Không có bàn thờ thì cúng ông Táo ở đâu?", "Bày lễ ở một chỗ sạch gần bếp, tránh rèm cửa và bình ga. Một đĩa trái cây và ly nước là đủ cho phòng trọ."),
   ("Ông Táo về lại nhà ngày nào?", "Theo dân gian, ông Táo trở về đêm giao thừa. Năm nay là đêm thứ Sáu 5/2/2027.")]),
]
for k in BAI_ONG_TAO: k["ngay"] = "2026-12-27"; k["tk"] = ["ngày ông Táo 2027", "ông Công ông Táo 2027", "cúng ông Táo ngày nào", "cúng ông Táo mấy giờ", "mâm cúng ông Công ông Táo", "văn khấn ông Táo", "văn khấn ông Công ông Táo", "23 tháng Chạp 2027", "sự tích ông Táo", "thả cá chép ngày ông Táo", "lời chúc ngày ông Táo"]
