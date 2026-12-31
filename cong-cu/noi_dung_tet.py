"""Chùm 10 bài ngày Tết Việt Nam 2027. Được nối vào BAI_KHAC trong tao_trang.py.
Mốc đã tra: tháng Chạp Bính Ngọ có 29 ngày; giao thừa thứ Sáu 5/2/2027; mùng Một thứ Bảy 6/2/2027; 23 tháng Chạp là thứ Bảy 30/1/2027.
Lịch nghỉ khu vực nhà nước 4/2 đến 10/2/2027: báo Nhân Dân dẫn Thông báo 11483/TB-BNV ngày 9/10/2026."""
def ds(*c): return "<ul>" + "".join(f"<li>{x}</li>" for x in c) + "</ul>"
def b(slug, nut, tt, title, desc, lead, alt, than, faq):
    return dict(slug=slug, ngay="2026-12-26", img="58023336755", chum="tet", nut=nut, tt=tt, title=title, desc=desc, lead=lead, than=than, faq=faq,
                nho=f"images/tet/{slug}-nho.jpg", anh=(f"images/tet/{slug}.jpg", alt, 1200, 630))
THIEP = '<a href="/thiet-ke-thiep/tet/">làm thiệp Tết online miễn phí</a>'

BAI_TET = [
b("bai-cung-giao-thua-2027", "Bài cúng giao thừa 2027", "Bài cúng giao thừa 2027 ngoài trời và trong nhà",
  "Bài cúng giao thừa 2027: văn khấn ngoài trời, trong nhà và mâm cúng",
  "Bài cúng giao thừa Tết Đinh Mùi 2027 ngoài trời và trong nhà, bản đầy đủ và ngắn gọn. Kèm giờ cúng, mâm cúng gồm những gì, thứ tự làm lễ.",
  "Cúng giao thừa Tết Đinh Mùi 2027 làm trong đêm thứ Sáu 5/2/2027 (29 tháng Chạp), từ 23 giờ đến trước 1 giờ sáng, nhiều nhà khấn đúng 0 giờ. Cúng ngoài trời trước, trong nhà sau. Dưới đây là văn khấn cho cả hai lễ, bản đầy đủ và bản ngắn gọn, cùng danh sách mâm cúng.",
  "Bàn cúng giao thừa vẽ tay có lư hương, nến, bình mai và mâm quả dưới trời pháo hoa",
  '''<h2>Cúng giao thừa 2027 mấy giờ, ngày nào?</h2>
<table class="xuong"><tbody>
<tr><th>Ngày cúng</th><td>Đêm thứ Sáu 5/2/2027, tức 29 tháng Chạp năm Bính Ngọ</td></tr>
<tr><th>Giờ cúng</th><td>Giờ Tý: từ 23 giờ đến trước 1 giờ sáng 6/2</td></tr>
<tr><th>Thứ tự</th><td>Ngoài trời trước, trong nhà sau</td></tr>
<tr><th>Bày lễ xong</th><td>Khoảng 22 giờ 30 để không vội</td></tr></tbody></table>
<p>Năm nay tháng Chạp thiếu nên không có ngày 30. Đừng đợi “ba mươi Tết” mà lỡ lễ, xem thêm <a href="/bai-viet/tet-2027-la-ngay-nao/">lịch Tết 2027</a>.</p>
<h2>Văn khấn giao thừa ngoài trời năm 2027</h2>
<p>Lễ ngoài trời để tiễn vị thần coi việc năm cũ và đón vị thần năm mới. Bạn thay phần trong ngoặc bằng tên và địa chỉ nhà mình.</p>
<div class="van-khan"><p>Nam mô A Di Đà Phật! (3 lần)</p>
<p>Con kính lạy chín phương Trời, mười phương chư Phật.</p>
<p>Con kính lạy ngài Cựu niên Đương cai Hành khiển năm Bính Ngọ.</p>
<p>Con kính lạy ngài Tân niên Đương cai Hành khiển năm Đinh Mùi: Tống Vương Hành khiển, Ngũ Đạo hành binh chi thần, Lâm Tào phán quan.</p>
<p>Con kính lạy các ngài Thành hoàng, Thổ địa, Táo quân và chư vị Tôn thần cai quản nơi này.</p>
<p>Nay là phút giao thừa, năm Bính Ngọ sắp qua, năm Đinh Mùi vừa tới.</p>
<p>Tín chủ con là (họ và tên), cùng cả gia đình, ngụ tại (địa chỉ).</p>
<p>Chúng con thành tâm sắm hương hoa, trà quả và lễ vật, bày trước án, kính dâng lên các ngài.</p>
<p>Kính tiễn ngài Cựu niên về trời, chúng con tạ ơn một năm được che chở. Kính đón ngài Tân niên xuống cõi trần, coi sóc việc năm mới.</p>
<p>Cúi xin các ngài chứng giám lòng thành, phù hộ cho gia đình chúng con người người mạnh khỏe, việc làm thuận lợi, trong nhà hòa thuận, đi lại bình an.</p>
<p>Chúng con lễ bạc tâm thành, cúi xin được chứng giám.</p>
<p>Nam mô A Di Đà Phật! (3 lần)</p></div>
<h2>Văn khấn giao thừa trong nhà năm 2027</h2>
<p>Khấn trước bàn thờ gia tiên, sau khi xong lễ ngoài trời.</p>
<div class="van-khan"><p>Nam mô A Di Đà Phật! (3 lần)</p>
<p>Con kính lạy chín phương Trời, mười phương chư Phật.</p>
<p>Con kính lạy ngài Bản gia Táo quân, ngài Thổ địa và chư vị Tôn thần trong nhà.</p>
<p>Con kính lạy tổ tiên nội ngoại họ (họ của gia đình), các cụ, ông bà, cô bác đã khuất.</p>
<p>Nay là phút giao thừa, bước từ năm Bính Ngọ sang năm Đinh Mùi.</p>
<p>Con là (họ và tên), cùng vợ chồng, con cháu trong nhà, ngụ tại (địa chỉ).</p>
<p>Chúng con sửa soạn hương hoa, cơm bánh, trà rượu, thắp nén hương thơm dâng lên trước án.</p>
<p>Kính mời các cụ, ông bà về chung vui đón năm mới cùng con cháu, hưởng lễ vật và chứng giám lòng thành.</p>
<p>Cầu xin ông bà phù hộ cho cả nhà sang năm mới khỏe mạnh, bình an, người lớn thuận việc, trẻ nhỏ chăm ngoan, anh em thương nhau.</p>
<p>Chúng con cúi xin được chứng giám.</p>
<p>Nam mô A Di Đà Phật! (3 lần)</p></div>
<h2>Bài cúng giao thừa ngắn gọn, dễ nhớ</h2>
<p><b>Ngoài trời:</b></p>
<div class="van-khan"><p>Con kính lạy Trời Phật, kính lạy ngài Đương niên Hành khiển và các vị thần nơi này. Phút giao thừa năm Đinh Mùi, con là (họ và tên), ở (địa chỉ), dâng chút lễ mọn, tạ ơn năm cũ, kính đón năm mới. Xin các ngài phù hộ cho cả nhà con mạnh khỏe, bình an.</p></div>
<p><b>Trong nhà:</b></p>
<div class="van-khan"><p>Con kính lạy tổ tiên, ông bà. Giao thừa đã tới, con cháu thắp hương mời ông bà về ăn Tết với cả nhà. Xin ông bà phù hộ cho con cháu một năm mạnh khỏe, hòa thuận, làm ăn thuận lợi.</p></div>
<p>Nhà không theo đạo Phật thì bỏ câu niệm Phật ở đầu và cuối, phần còn lại giữ nguyên.</p>
<h2>Mâm cúng giao thừa ngoài trời gồm những gì?</h2>
<ul><li>Hương, hai cây nến hoặc đèn dầu, một bình hoa</li><li>Gà luộc hoặc khoanh giò, nhà cúng chay thì thay bằng đĩa trái cây</li><li>Xôi hoặc bánh chưng, bánh tét</li><li>Trái cây, bánh mứt, trầu cau</li><li>Ba chén trà hoặc rượu, đĩa gạo và đĩa muối</li></ul>
<p>Đặt trên chiếc bàn nhỏ ở sân, trước cửa hoặc ban công. Nhà chung cư thì chọn chỗ thoáng, xa rèm cửa, hoặc cúng gọn trong nhà theo quy định của tòa nhà.</p>
<h2>Mâm cúng giao thừa trong nhà gồm những gì?</h2>
<table class="xuong"><thead><tr><th>Phần</th><th>Thường có</th></tr></thead><tbody>
<tr><td>Bàn thờ</td><td><a href="/bai-viet/mam-ngu-qua-ngay-tet/">Mâm ngũ quả</a>, hoa, hương, nến, trà</td></tr>
<tr><td>Mâm cỗ miền Bắc</td><td>Bánh chưng, gà luộc, giò, xôi gấc, canh măng</td></tr>
<tr><td>Mâm cúng miền Nam</td><td>Bánh tét, thịt kho trứng, canh khổ qua, dưa giá</td></tr>
<tr><td>Mâm đơn giản</td><td>Trái cây, bánh mứt, ấm trà nóng</td></tr></tbody></table>
<p>Nhà ít người chọn mâm đơn giản là đủ. Lễ gọn mà sạch sẽ, chỉn chu vẫn trang trọng.</p>
<h2>Cách cúng giao thừa theo từng bước</h2>
<ol><li><b>22 giờ 30:</b> bày bàn ngoài trời, bày bàn thờ trong nhà.</li><li><b>Sau 23 giờ:</b> người đại diện mặc đồ kín đáo, thắp đèn, thắp hương ngoài trời rồi đọc văn khấn.</li><li><b>Chờ hương cháy khoảng hai phần ba:</b> vái tạ, hóa vàng mã nếu có, rải gạo muối theo nếp nhà.</li><li><b>Vào nhà:</b> thắp hương bàn thờ, đọc văn khấn gia tiên.</li><li><b>Sau lễ:</b> cả nhà chúc nhau câu đầu năm, trao <a href="/bai-viet/li-xi-ngay-tet/">lì xì</a>.</li></ol>
<p>Đứng cạnh trông lửa tới khi hương và vàng mã tắt hẳn, để sẵn xô nước.</p>
[[video]]
<h2>Vì sao văn khấn năm 2027 nhắc Tống Vương Hành khiển?</h2>
<p>Dân gian tin mỗi năm có một vị Hành khiển coi việc nhân gian, mười hai vị luân phiên theo mười hai con giáp. Năm Mùi là Tống Vương Hành khiển, Ngũ Đạo hành binh chi thần và Lâm Tào phán quan, theo bảng vương hiệu đăng trên <a href="https://baocaobang.vn/Vuong-hieu-cua-12-vi-Hanh-Khien-va-cac-Phan-Quan-theo-tung-nam-36865.html" target="_blank" rel="noopener">báo Cao Bằng</a>. Cách ghi có thể khác đôi chút giữa các sách. Không nhớ tên, bạn khấn “ngài Đương niên Hành khiển” là được.</p>
<h2>Bookmark vẽ tay: Giao thừa, lật sang trang mới</h2>
<div class="the-bai"><a href="/danh-muc/bookmark-tet/#giao-thua"><img src="/images/bookmark-tet/giao-thua.jpg" alt="Bookmark vẽ tay Giao thừa, lật sang trang mới: bàn cúng, pháo hoa, cuốn sách 2027, hạt đậu đội nón lá chắp tay và chú dê con" width="480" height="1440" loading="lazy"></a><div><p>Buổi Trưa Hè vẽ riêng mẫu này cho đêm giao thừa: khói hương bay lên thành cuốn sách, trang bên phải ghi 2027. Bên dưới, hạt đậu đội nón lá chắp tay cạnh chú dê con quàng khăn đỏ.</p><p>Bạn có thể chép bản khấn ngắn vào mẩu giấy, kẹp cùng bookmark trong cuốn sổ gia đình để năm sau lấy ra dùng.</p><p>Mẫu này nhận đặt trước. Bạn chọn ở <a href="/danh-muc/bookmark-tet/#giao-thua">trang bookmark Tết vẽ tay</a> rồi nhắn tin fanpage.</p></div></div>
<h2>Về bài khấn trong trang này</h2>
<p>Văn khấn do Buổi Trưa Hè soạn lại theo lối khấn quen thuộc, lời gọn để dễ đọc. Mỗi vùng, mỗi nhà có câu chữ riêng. Nhà bạn có bài ông bà truyền lại thì nên dùng bài đó.</p>''',
  [("Cúng giao thừa ngoài trời trước hay trong nhà trước?", "Phần lớn cúng ngoài trời trước để tiễn thần năm cũ, đón thần năm mới, rồi mới vào nhà khấn tổ tiên."),
   ("Cúng giao thừa trước 12 giờ được không?", "Được nếu trong khoảng từ 23 giờ, vì giờ Tý bắt đầu lúc đó. Nhà có trẻ nhỏ hoặc người già có thể làm sớm hơn cho tiện, theo nếp nhà."),
   ("Gà cúng giao thừa ngoài trời quay hướng nào?", "Nhiều nhà đặt đầu gà quay ra đường để đón thần năm mới. Trên bàn thờ trong nhà thì đầu gà thường hướng về bát hương. Đây là tục lệ, không phải quy định."),
   ("Cúng giao thừa thắp mấy nén hương?", "Thường là số lẻ, một hoặc ba nén. Thắp ít cho đỡ khói và an toàn, nhất là trong căn hộ."),
   ("Ai là người đọc văn khấn giao thừa?", "Thường là người lớn trong nhà. Ở một mình thì bạn tự khấn, đọc chậm, rõ tên và địa chỉ."),
   ("Cầm giấy hay điện thoại đọc văn khấn được không?", "Được. Bạn nên chép ra giấy hoặc tắt chuông điện thoại để không bị ngắt giữa lễ.")]),

b("tet-2027-la-ngay-nao", "Tết 2027 là ngày nào", "Tết 2027 là ngày nào? Lịch nghỉ Tết Đinh Mùi",
  "Tết 2027 là ngày nào? Lịch nghỉ Tết Đinh Mùi và các mốc cần nhớ",
  "Mùng Một Tết Đinh Mùi là thứ Bảy 6/2/2027. Xem ngày cúng ông Táo, giao thừa, lịch nghỉ Tết 2027 và bảng đổi ngày âm sang dương.",
  "Tết Nguyên đán 2027 rơi vào thứ Bảy, ngày 6/2/2027 dương lịch, tức mùng Một Tết Đinh Mùi. Năm nay tháng Chạp chỉ có 29 ngày, nên giao thừa rơi vào tối 29 tháng Chạp, tức thứ Sáu 5/2/2027, và không có ngày 30 Tết.",
  "Tờ lịch ghi thứ Bảy ngày 6 tháng 2 năm 2027, mùng Một Tết Đinh Mùi",
  '''<h2>Còn bao nhiêu ngày nữa đến Tết Nguyên đán 2027?</h2>
<p id="dem-tet">Tính từ ngày 26/12/2026, còn 42 ngày nữa là tới mùng Một Tết Đinh Mùi.</p>
<script>(()=>{const n=new Date(),d=Math.round((Date.UTC(2027,1,6)-Date.UTC(n.getFullYear(),n.getMonth(),n.getDate()))/864e5),e=document.getElementById("dem-tet");e.textContent=d>0?`Hôm nay còn ${d} ngày nữa là tới mùng Một Tết Đinh Mùi.`:d===0?"Hôm nay là mùng Một Tết Đinh Mùi. Chúc mừng năm mới!":"Tết Đinh Mùi 2027 đã qua. Hẹn bạn mùa Tết sau!"})()</script>
<h2>Bảng ngày âm, ngày dương dịp Tết 2027</h2>
<table class="xuong"><thead><tr><th>Âm lịch</th><th>Dương lịch</th><th>Ngày gì</th></tr></thead><tbody>
<tr><td>15 tháng Chạp</td><td>Thứ Sáu 22/1/2027</td><td>Rằm cuối năm</td></tr>
<tr><td>23 tháng Chạp</td><td>Thứ Bảy 30/1/2027</td><td>Cúng ông Công, ông Táo</td></tr>
<tr><td>28 tháng Chạp</td><td>Thứ Năm 4/2/2027</td><td>Ngày nghỉ Tết đầu tiên của khối nhà nước</td></tr>
<tr><td>29 tháng Chạp</td><td>Thứ Sáu 5/2/2027</td><td>Tất niên và giao thừa</td></tr>
<tr><td>Mùng 1 tháng Giêng</td><td>Thứ Bảy 6/2/2027</td><td>Mùng Một Tết Đinh Mùi</td></tr>
<tr><td>Mùng 2 tháng Giêng</td><td>Chủ Nhật 7/2/2027</td><td>Mùng Hai</td></tr>
<tr><td>Mùng 3 tháng Giêng</td><td>Thứ Hai 8/2/2027</td><td>Mùng Ba</td></tr>
<tr><td>Mùng 5 tháng Giêng</td><td>Thứ Tư 10/2/2027</td><td>Ngày nghỉ cuối của khối nhà nước</td></tr>
<tr><td>15 tháng Giêng</td><td>Thứ Bảy 20/2/2027</td><td>Rằm tháng Giêng</td></tr></tbody></table>
<p>Cần chuẩn bị lễ đêm 5/2, bạn xem <a href="/bai-viet/bai-cung-giao-thua-2027/">bài cúng giao thừa 2027 và mâm cúng</a>.</p>
<h2>Lịch nghỉ Tết 2027 của người đi làm</h2>
<p><b>Cán bộ, công chức, viên chức:</b> nghỉ 7 ngày liền, từ thứ Năm 4/2 đến hết thứ Tư 10/2/2027. Trong đó có 5 ngày nghỉ Tết và 2 ngày nghỉ bù cho thứ Bảy, Chủ Nhật.</p>
<p><b>Người làm ở doanh nghiệp:</b> được nghỉ Tết 5 ngày hưởng nguyên lương. Nghỉ trước hay sau Tết mấy ngày là do công ty chọn, nên bạn xem thông báo của nơi mình làm.</p>
<p>Thông tin nghỉ khối nhà nước theo <a href="https://nhandan.vn/tet-nguyen-dan-nam-2027-cong-chuc-vien-chuc-duoc-nghi-7-ngay-lien-tuc-post994234.html" target="_blank" rel="noopener">báo Nhân Dân</a>.</p>
<h2>Lịch nghỉ Tết 2027 của học sinh</h2>
<p>Mỗi tỉnh, thành tự quyết định, nên học sinh các nơi nghỉ khác nhau. Một số nơi đã công bố:</p>
<table class="xuong"><thead><tr><th>Nơi học</th><th>Nghỉ từ</th><th>Đến hết</th></tr></thead><tbody>
<tr><td>TP. Hồ Chí Minh</td><td>Thứ Hai 1/2/2027</td><td>Thứ Tư 10/2/2027 (10 ngày)</td></tr>
<tr><td>Hà Nội</td><td>Thứ Năm 4/2/2027</td><td>Thứ Tư 10/2/2027 (7 ngày)</td></tr></tbody></table>
<p>Theo <a href="https://cafef.vn/hoc-sinh-tphcm-nghi-tet-nguyen-dan-10-ngay-188261217144705543.chn" target="_blank" rel="noopener">CafeF</a> và <a href="https://tuoitre.vn/hoc-sinh-ha-noi-nghi-tet-nguyen-dan-dinh-mui-7-ngay-100261221102837321.htm" target="_blank" rel="noopener">Tuổi Trẻ</a>. Nơi khác, trường tư và đại học thì bạn xem thông báo của trường.</p>
<h2>Tết 2027 có 30 Tết không?</h2>
<p>Không. Tháng âm lịch tính theo chu kỳ mặt trăng, dài khoảng 29,5 ngày, nên có tháng 29 ngày và có tháng 30 ngày. Tháng Chạp năm Bính Ngọ là tháng thiếu, chỉ có 29 ngày. Nhiều nhà vẫn quen miệng gọi ngày cuối năm là “ba mươi Tết”, nhưng khi xem lịch để cúng tất niên thì bạn chọn ngày 29. Năm nào có lại 30 Tết, bạn xem bài <a href="/bai-viet/tet-2027-khong-co-ngay-30/">Tết 2027 không có ngày 30</a>.</p>
<h2>Năm 2027 là năm con gì?</h2>
<p>Năm 2027 là năm Đinh Mùi, tức năm con Dê. Năm Mùi bắt đầu từ mùng Một Tết, nên em bé sinh trước ngày 6/2/2027 vẫn tính tuổi Bính Ngọ, cầm tinh con Ngựa.</p>
<h2>Nên lo gì trước để Tết đỡ vội?</h2>
<p>Vé xe, quà gửi xa và thiệp giấy cần làm sớm nhất, vì cuối tháng Chạp đường đông và đơn vị giao hàng thường chậm hơn. Bạn xem <a href="/bai-viet/chuan-bi-tet-can-lam-gi/">danh sách việc chuẩn bị Tết theo từng ngày</a>. Sát ngày quá thì ''' + THIEP + ''' rồi gửi qua Zalo.</p>''',
  [("Tết 2027 rơi vào thứ mấy?", "Mùng Một Tết Đinh Mùi là thứ Bảy, ngày 6/2/2027."),
   ("Giao thừa Tết 2027 là ngày nào?", "Tối thứ Sáu 5/2/2027, tức 29 tháng Chạp. Năm nay không có ngày 30 Tết."),
   ("Cúng ông Công ông Táo 2027 ngày nào?", "Ngày 23 tháng Chạp là thứ Bảy 30/1/2027. Nhiều nhà cúng sớm hơn một, hai ngày cho tiện."),
   ("Valentine 2027 có trùng Tết không?", "Không. Ngày 14/2/2027 là mùng 9 tháng Giêng, sau Tết vài ngày.")]),

b("loi-chuc-tet-2027", "Lời chúc Tết 2027", "40 lời chúc Tết 2027 hay, ngắn gọn, ý nghĩa",
  "40 lời chúc Tết 2027 hay, ngắn gọn, ý nghĩa theo từng người nhận",
  "40 lời chúc Tết 2027 ngắn gọn gửi ông bà, ba mẹ, thầy cô, sếp, đồng nghiệp, bạn bè, người yêu và các bé. Chép là gửi được ngay.",
  "Lời chúc Tết 2027 dễ nhớ nhất là câu nhắc đúng một điều của riêng người nhận: sức khỏe của bà, vườn cây của ba, kỳ thi của em. Dưới đây là 40 lời chúc Tết ngắn gọn, chia theo 8 nhóm, bạn chép rồi đổi tên và cách xưng hô.",
  "Tấm thiệp đỏ chữ Chúc Tết và hai khung lời nhắn",
  '''<h2>Lời chúc Tết ông bà nội, ông bà ngoại</h2>''' + ds("Con chúc ông bà năm Mùi mạnh khỏe, sáng nào cũng thong thả uống trà.", "Năm mới con chúc ông bà ăn ngon, ngủ ngon, ngày nào cũng có cháu gọi điện.", "Con chúc ông bà thêm tuổi, thêm vui, thêm nhiều lần kể chuyện cho cháu nghe.", "Chúc ông bà một cái Tết ấm, con cháu về đủ, mâm cơm phải nối thêm bàn.", "Con xa nhà, chỉ mong ông bà giữ sức để hè này con về ở lâu hơn.") +
  '''<h2>Lời chúc Tết ba mẹ</h2>''' + ds("Con chúc ba mẹ năm mới bớt lo cho con, thêm ngày đi chơi cho mình.", "Con lớn rồi, năm nay để con lo Tết. Ba mẹ chỉ cần khỏe và vui.", "Chúc ba mẹ sang năm mới thảnh thơi, giấc ngủ sâu, việc gì cũng thuận.", "Cảm ơn ba mẹ đã để đèn chờ con suốt một năm. Năm mới con sẽ về sớm hơn.", "Con chúc ba mẹ an khang, hai người vẫn hay cằn nhằn nhau mà không ai giận lâu.") +
  '''<h2>Lời chúc Tết thầy cô</h2>''' + ds("Em chúc thầy cô năm mới nhiều sức khỏe, lớp nào cũng ngoan, cổ họng luôn khỏe.", "Năm mới em chúc cô thật nhiều niềm vui ngoài trang giáo án.", "Em cảm ơn thầy vì đã kiên nhẫn với em. Chúc thầy và gia đình một năm bình an.", "Kính chúc thầy cô năm Đinh Mùi an lành, học trò cũ về thăm đông vui.", "Em vẫn nhớ lời thầy dặn hôm ra trường. Chúc thầy năm mới mạnh khỏe.") +
  '''<h2>Lời chúc Tết sếp, khách hàng ngắn gọn</h2>''' + ds("Chúc anh chị năm mới nhiều sức khỏe, công việc hanh thông, gia đình êm ấm.", "Cảm ơn anh chị đã tin tưởng suốt năm qua. Chúc anh chị một năm Đinh Mùi thuận lợi.", "Kính chúc quý khách năm mới an khang. Mong tiếp tục được phục vụ quý khách.", "Chúc sếp năm mới nhiều quyết định đúng và nhiều buổi chiều về sớm.", "Chúc cửa hàng của anh chị năm mới khách quen quay lại, khách mới ghé thêm.") +
  '''<h2>Lời chúc Tết đồng nghiệp hài hước</h2>''' + ds("Chúc bạn năm mới họp ngắn, lương dài.", "Cảm ơn vì đã gánh cùng mình những ngày chạy việc. Năm mới nhẹ nhàng hơn nha.", "Chúc phòng mình năm mới việc xong trước hạn, trà sữa luôn đúng vị.", "Chúc bạn thư nào gửi đi cũng được trả lời ngay lần đầu.", "Nghỉ Tết nhớ quên mật khẩu máy tính nhé. Hẹn gặp lại với cái bụng no.") +
  '''<h2>Lời chúc Tết bạn bè</h2>''' + ds("Năm mới chúc bạn đủ tiền tiêu, đủ giấc ngủ và đủ bạn thân.", "Chúc bạn năm Mùi lạc quan như dê, leo dốc nào cũng tới.", "Năm cũ khó mấy cũng qua rồi. Năm mới mình đi chậm mà vui nha.", "Chúc bạn sang năm mới đi đâu cũng có người đón.", "Bạn không cần hơn ai hết. Chúc bạn năm nay thoải mái với chính mình.") +
  '''<h2>Lời chúc Tết người yêu</h2>''' + ds("Tết này mỗi người một quê, nhưng câu chúc đầu tiên anh vẫn để dành cho em.", "Chúc em năm mới bình an. Phần vui, để anh góp một tay.", "Mong năm Mùi mình cãi nhau ít hơn, đi chơi nhiều hơn.", "Cảm ơn em đã ở cạnh anh suốt bốn mùa. Mình thêm một năm nữa nhé.", "Năm mới chúc mình cùng tiết kiệm được một khoản và cùng tiêu hết cho một chuyến đi.") +
  '''<h2>Lời chúc Tết thiếu nhi, các bé</h2>''' + ds("Chúc con năm mới cao thêm một chút, ngoan thêm một chút, cười nhiều thật nhiều.", "Chúc bé năm con Dê hay ăn chóng lớn, ngủ một giấc tới sáng.", "Chúc con đi học vui, có thêm bạn mới và nhiều sách hay.", "Cô chú mừng tuổi con, chúc con luôn tò mò và hỏi thật nhiều câu “vì sao”.", "Chúc con năm nay tự buộc được dây giày, tự đọc được một cuốn truyện.") +
  '''<h2>Lời chúc Tết bằng tiếng Anh</h2>
<table class="xuong"><thead><tr><th>Gửi ai</th><th>Câu tiếng Anh</th><th>Nghĩa</th></tr></thead><tbody>
<tr><td>Mọi người</td><td>Happy Lunar New Year 2027!</td><td>Chúc mừng năm mới âm lịch 2027!</td></tr>
<tr><td>Ông bà</td><td>Wishing you good health and many happy days with the family.</td><td>Con chúc ông bà mạnh khỏe, vui bên con cháu.</td></tr>
<tr><td>Sếp, khách hàng</td><td>Wishing you a healthy and successful Year of the Goat.</td><td>Chúc anh chị một năm Mùi mạnh khỏe, thành công.</td></tr>
<tr><td>Bạn bè</td><td>New year, same good friends. Happy Tết!</td><td>Năm mới, vẫn những người bạn cũ. Tết vui nhé!</td></tr></tbody></table>
<h2>Cách biến câu mẫu thành câu của bạn</h2>
<ol><li>Gọi tên hoặc cách gọi ở nhà của người nhận ngay đầu câu.</li><li>Thêm một chi tiết thật: món bà hay nấu, chuyến đi hai người đã hẹn.</li><li>Chúc một điều thôi. Chúc năm bảy điều cùng lúc thì không ai nhớ điều nào.</li></ol>
<p>Muốn lời chúc có hình có tên, bạn ''' + THIEP + ''', chọn mẫu rồi dán câu vừa chọn vào. Gửi đúng đêm giao thừa thì xem thêm <a href="/bai-viet/loi-chuc-nam-moi-2027/">lời chúc năm mới 2027</a>.</p>''',
  [("Thế nào là một lời chúc Tết ý nghĩa?", "Là câu nói đúng điều người nhận đang mong: ông bà mong khỏe, ba mẹ mong con về, bạn bè mong công việc thuận. Một điều đúng người hơn năm điều chung chung."),
   ("Chúc Tết người lớn tuổi nên tránh gì?", "Tránh nhắc bệnh tật, chuyện buồn trong năm và những câu đùa về tuổi tác. Chúc sức khỏe, giấc ngủ, con cháu sum vầy là hợp nhất."),
   ("Nên gửi lời chúc Tết lúc nào?", "Từ chiều cuối năm đến hết mùng Ba. Tối giao thừa mạng hay chậm, nên người thân ở xa bạn có thể gửi sớm hơn một chút."),
   ("Nhắn tin hay viết thiệp tay thì hơn?", "Người ở gần thì viết tay vài dòng để họ giữ lại. Người ở xa thì gửi thiệp online có ghi tên, nhận được ngay trong ngày.")]),

b("cau-doi-tet", "Câu đối Tết", "Câu đối Tết 2027 hay, ngắn gọn, năm Đinh Mùi",
  "Câu đối Tết 2027 năm Đinh Mùi hay, ngắn gọn và ý nghĩa",
  "Câu đối Tết quen thuộc kèm giải nghĩa, 8 câu đối thuần Việt mới viết cho năm Đinh Mùi 2027 và cách tự viết một cặp đúng luật.",
  "Câu đối Tết gồm hai vế dài bằng nhau, đối nhau cả ý lẫn thanh, thường viết trên giấy đỏ và treo hai bên cửa hoặc bàn thờ. Dưới đây là những câu quen thuộc kèm nghĩa, 8 câu đối Tết 7 chữ do shop viết cho năm Đinh Mùi và cách bạn tự viết một cặp.",
  "Hai dải câu đối đỏ viết: Xuân đến mai vàng cười trước ngõ, Tết về bánh tét ấm trong nhà",
  '''<h2>Câu đối Tết quen thuộc hay và ý nghĩa</h2>
<p><b>Thịt mỡ, dưa hành, câu đối đỏ<br>Cây nêu, tràng pháo, bánh chưng xanh</b></p>
<p>Câu dân gian gọi tên sáu thứ làm nên cái Tết xưa: món ăn, đồ treo trong nhà và tiếng pháo ngoài sân. Ngày nay pháo nổ không còn được đốt, nhưng câu này vẫn hay được treo nhất.</p>
<p><b>Tân niên hạnh phúc bình an tiến<br>Xuân nhật vinh hoa phú quý lai</b></p>
<p>Năm mới, hạnh phúc và bình an cùng tới; ngày xuân, vinh hoa phú quý cùng về.</p>
<p><b>Thiên tăng tuế nguyệt, nhân tăng thọ<br>Xuân mãn càn khôn, phúc mãn đường</b></p>
<p>Trời thêm năm tháng, người thêm tuổi thọ; xuân đầy đất trời, phúc đầy nhà. Câu này hợp treo ở nhà có ông bà lớn tuổi.</p>
<p><b>Chiều ba mươi, nợ hỏi tít mù, co cẳng đạp thằng Bần ra cửa<br>Sáng mồng một, rượu say túy lúy, giơ tay bồng ông Phúc vào nhà</b></p>
<p>Câu đối tương truyền của Nguyễn Công Trứ, có nhiều dị bản. Nghèo mà vẫn vui: đuổi cái nghèo ra khỏi cửa, bế cái phúc vào nhà.</p>
<h2>8 câu đối Tết năm Đinh Mùi 2027, thuần Việt</h2>
<p>Các câu dưới đây do Buổi Trưa Hè tự viết, bạn cứ chép ra giấy đỏ để dùng trong nhà.</p>
<table class="xuong"><thead><tr><th>Hợp treo ở</th><th>Câu đối</th></tr></thead><tbody>
<tr><td>Cửa nhà</td><td>Xuân đến, mai vàng cười trước ngõ<br>Tết về, bánh tét ấm trong nhà</td></tr>
<tr><td>Phòng khách</td><td>Tiễn Ngọ, gói buồn vào tháng Chạp<br>Đón Mùi, rải nắng giữa sân nhà</td></tr>
<tr><td>Nhà ông bà</td><td>Ông bà khỏe, cả nhà có Tết<br>Con cháu về, trước ngõ đầy xuân</td></tr>
<tr><td>Bàn học</td><td>Năm cũ khép, giữ điều đã học<br>Xuân mới sang, thử việc chưa làm</td></tr>
<tr><td>Bàn trà</td><td>Một chén trà thơm, nghe chuyện cũ<br>Đôi cành mai nở, đón ngày vui</td></tr>
<tr><td>Cửa hàng</td><td>Hàng thật, lời hiền, thêm khách quý<br>Giá mềm, tay khéo, đẹp lòng nhau</td></tr>
<tr><td>Căn bếp</td><td>Bếp đỏ lửa, chờ người về muộn<br>Cơm thơm nhà, gọi Tết sang mau</td></tr>
<tr><td>Phòng trọ</td><td>Phòng nhỏ, một mình lo đủ việc<br>Đường xa, cả Tết ở bên nhau</td></tr></tbody></table>
<h2>Câu đối Tết ngắn gọn năm con Dê</h2>
<p>Bốn cặp 4 và 5 chữ, hợp viết lên thiệp, bao lì xì hoặc giấy đỏ khổ nhỏ:</p>
<ul><li>Mai vàng gọi Tết / Bếp đỏ chờ người</li><li>Cửa mở đón lộc / Nhà vui thêm người</li><li>Dê vàng mang lộc đến / Mai thắm rước xuân về</li><li>Năm Mùi an khang tới / Cửa nhà phúc lộc sang</li></ul>
<h2>Cách viết câu đối Tết đúng luật</h2>
<ol><li><b>Đếm chữ:</b> hai vế phải bằng số chữ. Người mới nên viết 5 đến 7 chữ.</li><li><b>Đối ý:</b> “xuân đến” đi với “Tết về”, “trước ngõ” đi với “trong nhà”. Danh từ đối danh từ, động từ đối động từ.</li><li><b>Đối thanh ở chữ cuối:</b> vế trên thường kết bằng thanh trắc (sắc, hỏi, ngã, nặng), vế dưới kết bằng thanh bằng (ngang, huyền). Ví dụ “ngõ” và “nhà”.</li><li><b>Đọc to lên:</b> chỗ nào vấp thì đổi chữ.</li></ol>
<h2>Treo câu đối bên nào trước?</h2>
<p>Theo cách treo truyền thống, vế trên nằm bên phải của người đứng nhìn vào, vế dưới nằm bên trái, vì chữ Nho đọc từ phải sang trái. Với câu đối chữ quốc ngữ, nhiều nhà treo vế trên bên trái cho dễ đọc. Cả hai cách đều gặp, bạn chọn một cách rồi treo hai vế cao bằng nhau.</p>
<h2>Tự làm câu đối giấy đỏ tại nhà</h2>
<p>Cắt hai dải giấy đỏ bằng nhau, chừng 10 x 60 cm. Gấp nhẹ thành các ô vuông để lấy dấu, mỗi ô một chữ. Viết bằng bút lông màu vàng hoặc đen, chờ khô rồi dán nẹp giấy ở hai đầu. Thêm ý trang trí khác ở bài <a href="/bai-viet/trang-tri-tet-bang-giay/">trang trí Tết bằng giấy</a>.</p>
<p>Shop cũng có mẫu thiệp online “Câu đối trước hiên”, bạn ''' + THIEP + ''' rồi ghi câu mình thích vào phần lời chúc.</p>''',
  [("Câu đối Tết thường viết trên giấy màu gì?", "Giấy đỏ, chữ đen hoặc vàng. Màu đỏ gợi may mắn và nổi bật khi treo ở cửa."),
   ("Câu đối và lời chúc khác nhau thế nào?", "Câu đối có hai vế cân nhau về số chữ, ý và thanh. Lời chúc thì viết tự do, dài ngắn tùy bạn."),
   ("Viết câu đối Tết con Dê 2027 có cần nhắc chữ Mùi không?", "Không bắt buộc. Muốn hợp năm thì nhắc chữ “Mùi”, ví dụ “Tiễn Ngọ” đi với “Đón Mùi”.")]),

b("caption-tet", "Caption Tết", "50 caption Tết 2027 hài hước, ngắn gọn, ý nghĩa",
  "50 caption Tết 2027 hài hước, ngắn gọn, ý nghĩa để đăng ảnh",
  "50 caption Tết 2027 cho ảnh áo dài, về quê, nấu bánh chưng, lì xì, du xuân, ăn Tết xa nhà. Câu ngắn, tự viết, chép là đăng được.",
  "Caption Tết (stt Tết, cap Tết) hay thường dưới 15 chữ và nói đúng điều có trong ảnh. Dưới đây là 50 câu ngắn chia theo từng kiểu ảnh, từ chụp áo dài, về quê đến Tết xa nhà. Câu nào cũng chép dùng ngay được.",
  "Điện thoại đang mở một tấm ảnh hoa mai với nút tim",
  '''<h2>Caption Tết về quê</h2>''' + ds("Đường về nhà, kẹt mấy cũng vui.", "Vali nặng vì quà, lòng nhẹ vì sắp tới nhà.", "Cả năm chạy, hôm nay chạy về.", "Quê mình có gì? Có mẹ đứng ngóng ngoài cửa.", "Đã tới nơi có cơm nóng và wifi yếu.", "Vé về quê: món quà tự thưởng xứng đáng nhất năm.", "Về để thấy phòng mình đã thành kho chứa đồ.") +
  '''<h2>Cap Tết áo dài</h2>''' + ds("Một năm mặc đồ thun, ba ngày mặc áo dài.", "Áo dài đã ủi, nụ cười có sẵn.", "Xuân này đẹp nhờ áo, nhờ nắng và nhờ người chụp.", "Hai trăm tấm, chọn được một. Đáng.", "Nhờ mẹ cài nút áo, tự nhiên thấy mình còn nhỏ.", "Mai vàng, áo đỏ, người vừa đủ xinh.", "Đi chậm thôi, kẻo giẫm tà áo.") +
  '''<h2>Caption nấu bánh, dọn nhà</h2>''' + ds("Đêm nay thức canh nồi bánh, không phải canh deadline.", "Bánh hơi méo, tình thì vuông.", "Dọn nhà ba ngày, tìm được cả tuổi thơ.", "Lau xong cái cửa thì Tết cũng vừa tới.", "Nhiệm vụ của em: ăn thử nhân bánh.", "Khói bếp cay mắt mà ai cũng cười.", "Tết là lúc cả nhà cùng bận một việc.") +
  '''<h2>Stt Tết đêm giao thừa</h2>''' + ds("Ba, hai, một. Chào năm Mùi.", "Tạm biệt Ngọ, cảm ơn vì đã chở tụi mình tới đây.", "Năm mới, vẫn là mình, ngủ đủ hơn.", "Ước một điều, giữ bí mật một điều.", "Đồng hồ sang ngày mới, mẹ sang chuyện lấy chồng.", "Pháo hoa mười lăm phút, ôm nhau lâu hơn.", "Năm cũ, mình ổn. Năm mới, mình vui.") +
  '''<h2>Caption Tết hài hước về lì xì</h2>''' + ds("Đã lớn. Đã chuyển từ nhận sang phát.", "Bao mỏng, lòng dày.", "Lì xì ít thôi, thương nhau nhiều vào.", "Mẹ giữ giùm từ năm 2005, mẹ vẫn đang giữ.", "Chúc trước, nhận sau, đúng quy trình.", "Tuổi này còn được lì xì là còn hạnh phúc.", "Xin chào, em đến để chúc Tết ạ.") +
  '''<h2>Caption du xuân cùng bạn bè</h2>''' + ds("Đủ người, đủ mặt, thiếu mỗi tiền.", "Hẹn từ mùng Hai năm ngoái, nay mới gặp.", "Lên đồ vì nhau, lên hình vì năm mới.", "Bạn cũ, quán cũ, chuyện cũ kể lại vẫn cười.", "Xuân này không ai bị bỏ lại ngoài khung hình.", "Mùng Ba hết bánh, còn bạn.", "Đi chơi Tết, về mang theo hai ký.") +
  '''<h2>Cap Tết xa nhà</h2>''' + ds("Tết ở đây cũng ấm, chỉ thiếu tiếng mẹ gọi.", "Gọi video cho cả nhà, ai cũng chỉ lộ nửa mặt.", "Xa nhà mà vẫn có bánh chưng: cảm ơn tủ đông.", "Năm nay chưa về được. Cả nhà chừa con một chén.", "Giao thừa một mình, tin nhắn thì đầy máy.", "Đi làm mùng Một, ăn Tết mùng Mười.", "Múi giờ khác nhau, giao thừa giống nhau.", "Mang Tết theo bằng một cành mai giấy.") +
  '''<h2>Mẹo viết caption Tết của riêng bạn</h2>
<ul><li>Nói một chi tiết người xem không thấy trong ảnh: ai chụp, chụp lần thứ mấy, mẹ vừa la gì.</li><li>Để câu vui ở cuối. Người ta đọc lướt, đoạn cuối là chỗ dễ nhớ.</li><li>Gắn tên người trong ảnh thay cho một dãy hashtag dài.</li></ul>
<p>Muốn đăng kèm một tấm thiệp có tên bạn bè, bạn ''' + THIEP + ''' rồi tải ảnh về đăng chung. Cần câu dài hơn để nhắn riêng thì xem <a href="/bai-viet/loi-chuc-tet-2027/">40 lời chúc Tết theo người nhận</a>.</p>''',
  [("Caption, stt Tết ngắn gọn nên dài bao nhiêu chữ?", "Dưới 15 chữ là vừa, vì phần sau hay bị ẩn dưới nút “Xem thêm”. Có chuyện muốn kể thì để câu ngắn lên đầu rồi kể tiếp bên dưới."),
   ("Chép caption này đăng có cần ghi nguồn không?", "Không cần. Các câu trong bài do Buổi Trưa Hè tự viết để bạn dùng trên trang cá nhân."),
   ("Đăng ảnh Tết lúc nào thì hợp?", "Ảnh áo dài, chợ hoa đăng trước Tết vài ngày. Ảnh gia đình đăng tối giao thừa hoặc sáng mùng Một, khi mọi người rảnh lướt điện thoại.")]),

b("mam-ngu-qua-ngay-tet", "Mâm ngũ quả ngày Tết", "Mâm ngũ quả ngày Tết 3 miền gồm những gì?",
  "Mâm ngũ quả ngày Tết ba miền: gồm những quả gì, ý nghĩa và cách bày",
  "Mâm ngũ quả miền Bắc, Trung, Nam gồm những quả gì, ý nghĩa từng loại, vì sao miền Nam tránh chuối và cách bày không bị đổ.",
  "Mâm ngũ quả là mâm trái cây bày trên bàn thờ ngày Tết, thường có năm loại quả, năm màu. Miền Bắc hay lấy nải chuối xanh làm nền, miền Nam chọn mãng cầu, sung, dừa, đu đủ, xoài để đọc thành “cầu sung vừa đủ xài”, miền Trung thì có gì bày nấy.",
  "Mâm ngũ quả có dừa, đu đủ, xoài, mãng cầu và chùm sung",
  '''<h2>Mâm ngũ quả ba miền khác nhau thế nào?</h2>
<table class="xuong"><thead><tr><th>Vùng</th><th>Quả thường gặp</th><th>Điểm riêng</th></tr></thead><tbody>
<tr><td>Miền Bắc</td><td>Chuối xanh, bưởi hoặc phật thủ, cam, quýt, hồng, ớt đỏ</td><td>Nải chuối làm nền, bưởi đặt giữa</td></tr>
<tr><td>Miền Trung</td><td>Chuối, thanh long, dứa, dưa hấu, cam, mãng cầu</td><td>Không gò bó, vườn có gì bày nấy</td></tr>
<tr><td>Miền Nam</td><td>Mãng cầu, sung, dừa, đu đủ, xoài, thêm dứa và dưa hấu</td><td>Chọn quả theo cách đọc tên</td></tr></tbody></table>
<p>Đây là cách bày phổ biến, không phải luật. Hai nhà cùng xóm vẫn có thể bày khác nhau.</p>
<h2>Mâm ngũ quả miền Bắc gồm những gì?</h2>
<p>Nải chuối xanh, bưởi hoặc phật thủ, thêm cam, quýt, hồng hoặc ớt đỏ cho đủ màu. Chuối đặt dưới cùng, ôm lấy quả bưởi ở giữa, quả nhỏ xếp quanh.</p>
<h2>Mâm ngũ quả miền Trung gồm những gì?</h2>
<p>Không có danh sách cố định. Nhà nào có thanh long, dứa, dưa hấu, cam, chuối hay mãng cầu thì bày thứ đó, miễn tươi và sạch.</p>
<h2>Mâm ngũ quả miền Nam gồm những trái gì?</h2>
<p>Mãng cầu, sung, dừa, đu đủ, xoài. Nhiều nhà đặt thêm cặp dưa hấu hai bên và một trái dứa. Đây cũng là cách bày mâm ngũ quả không có chuối quen thuộc nhất.</p>
<h2>Vì sao miền Nam có câu “cầu sung vừa đủ xài”?</h2>
<p>Đây là lối chơi chữ theo tên quả: mãng <b>cầu</b>, <b>sung</b>, <b>dừa</b> (người miền Nam đọc gần như “vừa”), <b>đu đủ</b> và <b>xoài</b> (gần với “xài”). Ghép lại thành lời ước năm mới sung túc, vừa đủ để tiêu. Nhà nào không tìm được sung thì đọc “cầu vừa đủ xài”, bày bốn quả chính rồi thêm một loại khác.</p>
<h2>Ý nghĩa từng loại quả</h2>
<ul><li><b>Chuối xanh:</b> nải chuối như bàn tay đỡ lấy các quả khác, gợi sự che chở, sum vầy.</li><li><b>Bưởi, dưa hấu:</b> tròn, căng, gợi sự đầy đặn.</li><li><b>Phật thủ:</b> hình như bàn tay Phật, thơm lâu.</li><li><b>Cam, quýt:</b> màu vàng cam rực, gợi may mắn.</li><li><b>Sung:</b> ra thành chùm, gợi sung túc.</li><li><b>Dứa:</b> có chùm lá như vương miện, thơm cả gian phòng.</li><li><b>Đu đủ:</b> tên gọi đã là lời chúc đủ đầy.</li></ul>
<h2>Miền Nam tránh quả gì, vì sao?</h2>
<p>Nhiều nhà miền Nam không bày chuối vì tên đọc gần với “chúi”, nghe như đi xuống. Cam, quýt đôi khi cũng bị tránh vì câu “quýt làm cam chịu”. Miền Bắc thì ngược lại, thiếu nải chuối xanh là thấy thiếu Tết. Nếu nhà có hai quê, bạn cứ hỏi người lớn trong nhà rồi bày theo ý họ.</p>
<h2>Cách bày mâm ngũ quả ngày Tết đẹp, đơn giản</h2>
<ol><li>Chọn mâm hoặc đĩa có chân, lòng hơi trũng. Lót một lớp lá hoặc khăn giấy bên dưới cho quả khỏi trượt.</li><li>Đặt quả nặng trước: chuối, dừa, đu đủ, dưa hấu. Quả nặng nằm dưới và phía sau.</li><li>Dựng quả cao như dứa ở giữa, xoài và mãng cầu dựa quanh.</li><li>Lấp khe hở bằng quả nhỏ: quýt, sung, ớt.</li><li>Lùi lại nhìn từ phía trước, xoay mặt đẹp của quả ra ngoài.</li></ol>
<h2>Chọn quả để giữ được qua mùng Ba</h2>
<p>Mua khoảng 26 đến 28 tháng Chạp. Chọn quả vừa chín tới, vỏ lành, còn cuống. Xoài, đu đủ, mãng cầu nên hơi xanh vì sẽ chín tiếp trên bàn thờ. Lau bằng khăn khô, không rửa nước vì quả ẩm dễ thâm. Cúng xong thì chia nhau ăn, đừng để hỏng.</p>
<h2>Trang trí thêm cho mâm quả</h2>
<p>Hai dải <a href="/bai-viet/cau-doi-tet/">câu đối đỏ</a> hai bên hoặc vài bông <a href="/bai-viet/trang-tri-tet-bang-giay/">hoa mai giấy tự làm</a> là đủ đẹp. Đặt giấy và hoa giấy cách xa nhang, nến.</p>''',
  [("Mâm ngũ quả gồm những gì, có bắt buộc đúng năm loại không?", "Thường là năm loại quả khác màu, tùy vùng, nhưng không bắt buộc. Nhiều nhà bày sáu, bảy loại hoặc hơn. Con số năm gắn với ngũ hành, còn tấm lòng thì không đếm bằng quả."),
   ("Bày mâm ngũ quả ngày nào?", "Đa số nhà bày trong khoảng 27 đến 29 tháng Chạp, trước lễ tất niên. Năm nay tất niên là ngày 29 tháng Chạp, tức 5/2/2027."),
   ("Dùng trái cây giả được không?", "Được nếu nhà bạn thấy ổn, nhiều nơi dùng cho khỏi hỏng. Bàn thờ gia đình thì đa số vẫn chọn trái cây tươi."),
   ("Khi nào hạ mâm ngũ quả?", "Thường sau lễ hóa vàng, khoảng mùng Ba đến mùng Năm. Quả nào chín sớm thì hạ trước để ăn.")]),

b("chuan-bi-tet-can-lam-gi", "Chuẩn bị Tết cần làm gì", "Chuẩn bị Tết 2027: những thứ cần làm, cần mua",
  "Chuẩn bị Tết 2027 cần làm gì, mua gì? Danh sách theo từng ngày",
  "Danh sách việc chuẩn bị Tết 2027 chia theo tuần và theo ngày, từ đầu tháng Chạp đến giao thừa 5/2/2027, để nhà không bị dồn việc.",
  "Chuẩn bị Tết Nguyên đán nhẹ nhất khi chia thành bốn chặng: đầu tháng Chạp lo việc cần đặt trước, sau ông Táo thì dọn nhà, ba ngày cuối đi chợ và nấu nướng, chiều 29 chỉ còn cúng tất niên. Dưới đây là danh sách theo đúng ngày của Tết 2027.",
  "Tờ giấy ghi các việc chuẩn bị Tết đã đánh dấu",
  '''<h2>Lịch chuẩn bị Tết 2027 nhìn nhanh</h2>
<table class="xuong"><thead><tr><th>Khoảng ngày</th><th>Việc chính</th></tr></thead><tbody>
<tr><td>8/1 đến 22/1 (đầu tháng Chạp đến rằm)</td><td>Vé xe, quà gửi xa, may đồ, sửa đồ hỏng</td></tr>
<tr><td>23/1 đến 30/1 (16 đến 23 tháng Chạp)</td><td>Dọn tủ, gửi thiệp, cúng ông Táo</td></tr>
<tr><td>31/1 đến 3/2 (24 đến 27 tháng Chạp)</td><td>Lau nhà, mua hoa, mua đồ khô, gói bánh</td></tr>
<tr><td>4/2 và 5/2 (28, 29 tháng Chạp)</td><td>Đồ tươi, mâm ngũ quả, tất niên, giao thừa</td></tr></tbody></table>
<h2>Đầu tháng Chạp: việc phải đặt trước</h2>''' + ds("Mua vé xe, vé tàu, vé máy bay cả hai chiều.", "Chốt danh sách người cần tặng quà, đặt tổng số tiền trước rồi mới chọn món.", "Đặt quà, <a href=\"/danh-muc/bookmark-tet/\">bookmark Tết</a> và <a href=\"/danh-muc/thiep/\">thiệp giấy</a> cho người ở xa, vì cuối tháng giao hàng hay chậm.", "Gọi thợ sửa vòi nước, bếp, xe máy. Sát Tết khó tìm người.", "May hoặc thử áo dài, chừa thời gian sửa.") +
  '''<h2>Tuần cúng ông Táo: dọn nhà đón Tết từng góc</h2>''' + ds("Mỗi tối dọn một góc: tủ áo, tủ lạnh, kệ sách, kệ bếp.", "Xem lại cống bếp, cống nhà tắm trước khi thợ nghỉ Tết: <a href=\"/bai-viet/thong-tac-bon-rua-bat/\">cách thông tắc bồn rửa bát, thoát sàn</a>.", "Gom đồ còn tốt để cho, đồ hỏng bỏ hẳn.", "Trả đồ mượn, trả nợ nhỏ cho nhẹ đầu.", "<a href=\"/bai-viet/ngay-ong-tao-2027/\">Cúng ông Công, ông Táo</a> ngày 30/1 (23 tháng Chạp). Nếu thả cá, thả nhẹ tay sát mặt nước và mang túi ni lông về.", "Gửi thiệp cho thầy cô, khách quen.") +
  '''<h2>Từ 24 đến 27 tháng Chạp: nhà cửa và đồ khô</h2>''' + ds("Lau cửa kính, giặt rèm, giặt chăn ga vào ngày có nắng.", "Mua hoa. Mai, đào nên chọn cành nhiều nụ để nở đúng mùng Một.", "Mua đồ để được lâu: gạo nếp, đậu xanh, mứt, trà, khăn giấy, nước rửa chén.", "Gói bánh chưng, bánh tét hoặc đặt nơi quen.", "Chuẩn bị bao lì xì và tiền mệnh giá phù hợp.", "Trang trí góc nhà, xem <a href=\"/bai-viet/trang-tri-tet-bang-giay/\">8 cách trang trí Tết bằng giấy</a>.") +
  '''<h2>Ngày 28 và 29 tháng Chạp: việc cuối</h2>''' + ds("Mua thịt, rau, trái cây tươi. Đi chợ sớm cho đỡ chen.", "Bày <a href=\"/bai-viet/mam-ngu-qua-ngay-tet/\">mâm ngũ quả</a>, lau bàn thờ.", "Kho nồi thịt, làm dưa món, nấu canh.", "Sạc đầy điện thoại, rút sẵn tiền mặt, mua thuốc thông dụng.", "Đổ rác, quét nhà trước giao thừa vì nhiều nhà kiêng quét mùng Một.", "Cúng tất niên chiều 5/2, rồi ăn cơm cùng cả nhà.", "Bày mâm và chép sẵn <a href=\"/bai-viet/bai-cung-giao-thua-2027/\">văn khấn giao thừa</a> trước 22 giờ 30.") +
  '''<h2>Những thứ cần chuẩn bị Tết âm lịch: danh sách mua sắm Tết 2027</h2>
<table class="xuong"><thead><tr><th>Nhóm</th><th>Cần mua</th></tr></thead><tbody>
<tr><td>Bàn thờ</td><td>Nhang, nến, hoa, năm loại quả, bánh, trà</td></tr>
<tr><td>Căn bếp</td><td>Gạo nếp, đậu xanh, thịt, trứng, dưa món, gia vị, gas dự phòng</td></tr>
<tr><td>Đãi khách</td><td>Mứt, hạt dưa, bánh kẹo, trà, nước ngọt</td></tr>
<tr><td>Quà và lời chúc</td><td>Bao lì xì, tiền lì xì, thiệp, giấy gói quà</td></tr>
<tr><td>Trang trí</td><td>Hoa mai hoặc đào, câu đối, lồng đèn, giấy đỏ</td></tr>
<tr><td>Dùng hằng ngày</td><td>Khăn giấy, nước rửa chén, túi rác, thuốc thông dụng</td></tr></tbody></table>
<h2>Mẹo để không ai bị dồn việc</h2>
<ol><li>Viết danh sách ra giấy, dán tủ lạnh, mỗi việc ghi một tên người làm.</li><li>Trẻ nhỏ cũng có việc: xếp bao lì xì, dán hoa giấy, lau lá cây.</li><li>Chọn ba món nhà mình thích nhất để nấu, phần còn lại mua. Ba ngày Tết hàng quán mở lại khá sớm.</li></ol>
<h2>Chưa kịp chuẩn bị thì bỏ bớt gì?</h2>
<p>Bỏ bớt món ăn, đồ trang trí và quà cho người bạn chỉ gặp xã giao. Giữ lại ba thứ: nhà gọn, bữa cơm tất niên và lời hỏi thăm người thân. Thiệp giấy không kịp gửi thì ''' + THIEP + ''', làm xong gửi được liền.</p>''',
  [("Nên bắt đầu dọn nhà đón Tết từ ngày nào?", "Khoảng 16 tháng Chạp, mỗi ngày một góc. Để tới 27, 28 mới dọn thì dễ mệt và cáu."),
   ("Mua hoa Tết ngày nào là hợp?", "Mai, đào khoảng 23 đến 26 tháng Chạp. Hoa cắt cành như cúc, lay ơn mua ngày 27, 28 để tươi qua mùng Ba."),
   ("Tết 2027 cúng tất niên ngày nào?", "Đa số cúng chiều 29 tháng Chạp, tức thứ Sáu 5/2/2027, vì năm nay không có ngày 30.")]),

b("li-xi-ngay-tet", "Lì xì ngày Tết", "Lì xì Tết 2027: ý nghĩa, câu chúc lì xì hay",
  "Lì xì Tết 2027: ý nghĩa, 20 câu chúc lì xì hay và cách trao",
  "Ý nghĩa của lì xì ngày Tết, trao cho ai, bao nhiêu là hợp, 20 câu ngắn viết lên bao lì xì và cách tự gấp bao bằng một tờ giấy.",
  "Lì xì Tết, còn gọi là mừng tuổi, là món tiền nhỏ bỏ trong bao đỏ để chúc người nhận thêm một tuổi khỏe mạnh, may mắn. Số tiền chỉ mang tính tượng trưng. Điều làm bao lì xì đáng nhớ là câu chúc viết tay bên ngoài.",
  "Ba bao lì xì đỏ, vàng có hình hoa mai",
  '''<h2>Ý nghĩa lì xì ngày Tết</h2>
<p>Người lớn mừng tuổi trẻ em để chúc hay ăn chóng lớn, con cháu mừng tuổi ông bà để chúc sống lâu. Bao giấy kín giúp người nhận không so ai nhiều ai ít. Màu đỏ và vàng được chuộng vì gợi niềm vui và may mắn.</p>
<h2>Lì xì cho ai, bao nhiêu là hợp?</h2>
<p>Không có con số chuẩn. Cách dễ nhất là đặt trước tổng số tiền cho cả Tết, đếm số người rồi chia. Vài gợi ý:</p>
<ul><li><b>Trẻ em trong nhà:</b> các bé cùng lứa nên bằng nhau để khỏi tủi thân.</li><li><b>Ông bà, ba mẹ:</b> trao riêng, kèm một câu chúc sức khỏe.</li><li><b>Con của khách, hàng xóm:</b> bao nhỏ lấy vui, chuẩn bị dư vài bao trong túi.</li><li><b>Đồng nghiệp, bạn bè:</b> nhiều nhóm rút thăm bao có câu chúc vui, tiền ít mà cười nhiều.</li></ul>
<h2>20 câu chúc lì xì hài hước, ý nghĩa để viết trên bao</h2>
<h3>Cho các bé</h3>''' + ds("Hay ăn chóng lớn nha con.", "Cao bằng cửa sổ, ngoan bằng ông bụt.", "Năm nay ngủ sớm, mai mốt cao hơn cô.", "Học vui, chơi cũng vui.", "Tiền này để mua sách hoặc kem, con chọn.") +
  '''<h3>Cho ông bà, ba mẹ</h3>''' + ds("Con chúc bà khỏe thêm một tuổi.", "Ông giữ sức, hè con về chơi cờ.", "Mẹ dùng cho mình, đừng để dành cho con.", "Ba thêm tuổi, thêm vui.", "Cả nhà mình bình an.") +
  '''<h3>Cho bạn bè, đồng nghiệp</h3>''' + ds("Mở ra ít thôi, may mắn nhiều.", "Năm mới bớt họp, thêm lương.", "Vé số trúng thì nhớ mình.", "Dùng để mua một ly trà sữa đầu năm.", "Chúc bạn đi đâu cũng gặp đèn xanh.") +
  '''<h3>Cho người thương</h3>''' + ds("Phần may mắn của anh, chia em một nửa.", "Thêm một tuổi, thêm một năm bên nhau.", "Không cần đổi lại, cười là được.", "Để dành cho chuyến đi của mình.", "Năm Mùi, mình vẫn đi cùng.") +
  '''<h2>Câu chúc khi nhận lì xì</h2>
<ul><li>Con cảm ơn bác, con chúc bác năm mới mạnh khỏe.</li><li>Con xin ạ. Con chúc ông bà sống lâu, vui cùng con cháu.</li><li>Em cảm ơn anh chị, chúc nhà mình năm mới bình an.</li><li>Cảm ơn cậu, chúc cậu lì xì ra một mà lộc vào mười.</li></ul>
<h2>Trao và nhận lì xì cho đẹp</h2>
<ul><li>Nói lời chúc trước, đưa bao bằng hai tay.</li><li>Người nhận cảm ơn, cất vào túi, không mở trước mặt người cho.</li><li>Dạy bé chúc lại một câu. “Con chúc bác mạnh khỏe” là đủ.</li><li>Phụ huynh không nên hỏi con được bao nhiêu trước mặt khách.</li></ul>
<h2>Cách làm bao lì xì đỏ từ một tờ giấy</h2>
<ol><li>Cắt tờ giấy đỏ 20 x 20 cm, xoay thành hình thoi.</li><li>Gấp góc trái và góc phải vào giữa cho chồng lên nhau khoảng 1 cm, dán mép.</li><li>Gấp góc dưới lên quá giữa, dán lại thành đáy bao.</li><li>Gấp góc trên xuống làm nắp, dán bằng một miếng sticker.</li></ol>
<p>Muốn thành bao lì xì con Dê cho năm Đinh Mùi, bạn vẽ lên nắp hai chiếc sừng cong, hai mắt tròn và chòm râu nhỏ.</p>
<p>Muốn bỏ kèm lá thư ngắn, bạn dùng [[sp:52423270379|bao thư trắng A6]] của shop, cỡ 16 x 11 cm, giá [[gia:52423270379]], rồi vẽ thêm hoa mai bên ngoài. Tờ 500.000₫ dài khoảng 15,2 cm, để phẳng vẫn vừa.</p>
<h2>Không gặp nhau thì mừng tuổi thế nào?</h2>
<p>Nhiều người chuyển khoản và ghi lời chúc ở phần nội dung. Để bớt khô, bạn ''' + THIEP + ''' có tên người nhận rồi gửi trước, sau đó mới chuyển tiền. Trước khi chuyển, gọi hỏi lại số tài khoản vì dịp Tết có nhiều tin nhắn giả mạo người quen.</p>''',
  [("Lì xì ngày Tết đến mùng mấy thì hết?", "Phổ biến nhất là ba ngày đầu năm. Gặp lần đầu trong năm thì tới rằm tháng Giêng mừng tuổi vẫn vui."),
   ("Người chưa đi làm có cần lì xì không?", "Không cần. Học sinh, sinh viên chỉ cần lời chúc, hoặc một tấm thiệp tự viết cho ông bà, ba mẹ."),
   ("Nên dùng tiền mới hay tiền cũ?", "Tiền mới cho đẹp, tiền cũ phẳng phiu cũng không sao. Cần đổi tiền mới thì hỏi ngân hàng nơi bạn có tài khoản từ sớm, tránh dịch vụ đổi tiền lạ trên mạng."),
   ("Trẻ nhỏ nhận lì xì thì ai giữ tiền?", "Ba mẹ nên nói rõ với bé: giữ hộ, ghi sổ, và để bé tự dùng một phần nhỏ. Bé học được cách tiêu tiền.")]),

b("trang-tri-tet-bang-giay", "Trang trí Tết bằng giấy", "8 cách trang trí Tết bằng giấy đơn giản, đẹp",
  "8 cách trang trí Tết bằng giấy đơn giản, đẹp cho nhà và lớp học",
  "8 món trang trí Tết bằng giấy: hoa mai, lồng đèn, câu đối, dây treo, cây lộc lời chúc. Kèm nguyên liệu và cách làm từng bước.",
  "Trang trí Tết bằng giấy chỉ cần giấy đỏ, giấy vàng, kéo, keo và một buổi chiều. Dễ nhất là lồng đèn giấy và dây cờ, nổi nhất là cành mai giấy. Dưới đây là 8 cách trang trí Tết 2027 làm được tại nhà, lớp học hoặc phòng trọ.",
  "Lồng đèn giấy đỏ treo giữa dây hoa mai và cờ tam giác",
  '''<h2>Chọn nhanh: món nào hợp chỗ nào?</h2>
<table class="xuong"><thead><tr><th>Món</th><th>Hợp treo ở</th><th>Độ khó</th></tr></thead><tbody>
<tr><td>Lồng đèn giấy</td><td>Cửa sổ, trần lớp học</td><td>Rất dễ</td></tr>
<tr><td>Dây cờ tam giác</td><td>Tường, kệ sách</td><td>Rất dễ</td></tr>
<tr><td>Chữ dán tường</td><td>Phòng khách</td><td>Rất dễ</td></tr>
<tr><td>Cây lộc lời chúc</td><td>Góc bàn, quầy cửa hàng</td><td>Dễ</td></tr>
<tr><td>Quạt giấy tròn</td><td>Nền chụp ảnh</td><td>Dễ</td></tr>
<tr><td>Hoa mai giấy</td><td>Bình cành khô</td><td>Vừa</td></tr>
<tr><td>Câu đối giấy đỏ</td><td>Hai bên cửa</td><td>Vừa</td></tr>
<tr><td>Góc ảnh gia đình</td><td>Tủ, tường trống</td><td>Dễ</td></tr></tbody></table>
<h2>Lồng đèn giấy</h2>
<ol><li>Gấp đôi tờ giấy đỏ theo chiều dài.</li><li>Từ mép gấp, cắt các đường song song cách nhau 2 cm, chừa lại 2 cm ở mép đối diện.</li><li>Mở ra, cuộn tròn thành ống rồi dán mép.</li><li>Ấn nhẹ hai đầu cho thân phồng ra, dán quai và tua vàng.</li></ol>
<h2>Dây cờ tam giác</h2>
<p>Cắt giấy đỏ và vàng thành hình thoi, gập đôi qua sợi dây rồi dán hai nửa vào nhau. Xếp xen kẽ hai màu, cách nhau một đốt ngón tay. Muốn có chữ, bạn viết mỗi cờ một chữ cái của câu “Chúc mừng năm mới”.</p>
<h2>Chữ dán tường</h2>
<p>In hoặc vẽ chữ to lên giấy vàng, cắt ra, dán lên nền giấy đỏ hình vuông xoay chéo. Bốn chữ “Xuân”, “An”, “Vui”, “Đủ” ngắn và dễ cắt. Dùng băng keo giấy để khỏi tróc sơn tường.</p>
<h2>Cây lộc lời chúc</h2>
<ol><li>Cắm một cành khô vào lọ có sỏi.</li><li>Cắt thẻ giấy nhỏ 4 x 7 cm, đục lỗ, xỏ chỉ đỏ.</li><li>Mỗi người viết một câu chúc rồi treo lên. Mùng Một, khách tới nhà hái một thẻ mang về.</li></ol>
<p>Chưa biết viết gì, bạn lấy câu ngắn trong <a href="/bai-viet/loi-chuc-tet-2027/">40 lời chúc Tết</a>.</p>
<h2>Trang trí Tết bằng giấy gấp quạt</h2>
<p>Gấp giấy thành nếp như quạt, mỗi nếp 1,5 cm. Buộc giữa, xòe hai bên rồi dán các mép lại thành hình tròn. Làm ba cỡ khác nhau, dán chụm lên tường là có nền chụp ảnh.</p>
<h2>Hoa mai giấy nhún</h2>
<ol><li>Cắt giấy vàng thành hình vuông 6 cm, gấp thành năm phần quanh tâm rồi cắt bo đầu để được năm cánh.</li><li>Vuốt cong từng cánh quanh thân bút chì.</li><li>Dán hai lớp cánh so le, chấm nhụy bằng giấy cam cuộn nhỏ.</li><li>Dán lên cành khô, chừa vài nụ gấp tròn cho giống thật.</li></ol>
<p>Đổi sang giấy hồng là bạn có cành đào.</p>
<h2>Câu đối giấy đỏ</h2>
<p>Cắt hai dải giấy bằng nhau, viết mỗi dải một vế. Chọn câu và xem cách treo ở bài <a href="/bai-viet/cau-doi-tet/">câu đối Tết</a>.</p>
<h2>Góc ảnh gia đình</h2>
<p>Căng hai sợi dây, kẹp ảnh cũ của cả nhà bằng kẹp gỗ, xen vài tấm thiệp. Khách tới chơi sẽ có chuyện để hỏi. Tấm [[sp:49973297873|thiệp hoạt hình]] hoặc postcard khổ nhỏ kẹp chung rất vừa.</p>
<h2>Trang trí Tết lớp học đơn giản</h2>
<ul><li><b>Lớp mầm non:</b> lồng đèn giấy và hoa in từ bàn tay các bé. Treo cao hơn tầm với, không dùng ghim.</li><li><b>Lớp tiểu học:</b> mỗi bạn viết một điều ước lên thẻ giấy rồi treo thành cây lộc của lớp.</li><li><b>Lớp THCS, THPT:</b> dây cờ, hai dải câu đối do lớp tự viết và mảng quạt giấy làm nền chụp ảnh.</li></ul>
<h2>Trang trí Tết năm con Dê 2027</h2>
<p>Cắt giấy trắng thành thân hình đám mây, dán đầu và chân bằng giấy nâu, thêm hai sừng cong là có chú dê Đinh Mùi. Dán ba chú dê lớn nhỏ quanh cành mai giấy để thành một góc riêng của năm nay.</p>
<h2>Lưu ý khi trang trí bằng giấy</h2>
<ul><li>Giữ giấy cách xa nhang, nến, bếp và ổ điện.</li><li>Không quấn giấy quanh bóng đèn đang nóng.</li><li>Trẻ nhỏ dùng kéo đầu tròn, có người lớn ngồi cùng.</li></ul>
<p>Thích làm đồ thủ công quanh năm, bạn xem thêm <a href="/bai-viet/do-handmade-de-lam/">8 món đồ handmade cho người mới</a>.</p>''',
  [("Trang trí Tết bằng giấy cần mua gì?", "Giấy màu đỏ và vàng loại dày vừa, kéo, keo sữa, chỉ đỏ và băng keo giấy. Từng đó đủ làm cả 8 món."),
   ("Phòng trọ nhỏ trang trí Tết đơn giản, đẹp bằng gì?", "Một dây cờ trên tường và một lọ cành khô gắn hoa mai giấy. Cả hai không chiếm chỗ và tháo ra không để lại dấu."),
   ("Giấy nào làm hoa mai đẹp?", "Giấy nhún mềm, cánh trông giống thật. Giấy thủ công thường thì cứng hơn nhưng dễ cắt, hợp cho bé làm.")]),

b("tro-choi-ngay-tet", "Trò chơi ngày Tết", "10 trò chơi ngày Tết cho gia đình, học sinh, bé",
  "10 trò chơi ngày Tết tại nhà cho gia đình, học sinh và các bé",
  "10 trò chơi ngày Tết cho gia đình: ô ăn quan, lô tô, bịt mắt bắt dê, đoán chữ, rút thăm lời chúc. Kèm luật chơi và số người.",
  "Trò chơi ngày Tết vui nhất là trò ông bà và cháu nhỏ cùng chơi được. Dưới đây là 10 trò quen thuộc, có cả trò chơi dân gian, có luật ngắn, số người và đồ cần chuẩn bị. Người thua chỉ bị phạt vui như hát một bài, rửa chén, không ăn tiền.",
  "Bàn chơi ô ăn quan với các viên sỏi nhiều màu",
  '''<h2>Chọn trò theo số người và chỗ chơi</h2>
<table class="xuong"><thead><tr><th>Trò</th><th>Số người</th><th>Chỗ chơi</th></tr></thead><tbody>
<tr><td>Ô ăn quan</td><td>2</td><td>Sàn nhà, sân</td></tr><tr><td>Lô tô</td><td>4 trở lên</td><td>Trong nhà</td></tr><tr><td>Cờ cá ngựa</td><td>2 đến 4</td><td>Trong nhà</td></tr>
<tr><td>Bịt mắt bắt dê</td><td>6 trở lên</td><td>Sân trống</td></tr><tr><td>Đoán chữ bằng hành động</td><td>6 trở lên</td><td>Trong nhà</td></tr><tr><td>Rút thăm lời chúc</td><td>Bao nhiêu cũng được</td><td>Bàn ăn</td></tr>
<tr><td>Kéo co</td><td>8 trở lên</td><td>Sân đất, bãi cỏ</td></tr><tr><td>Nhảy bao bố</td><td>4 trở lên</td><td>Sân, bãi cỏ</td></tr><tr><td>Đoán ảnh ngày xưa</td><td>3 trở lên</td><td>Trong nhà</td></tr><tr><td>Đập niêu</td><td>5 trở lên</td><td>Sân rộng</td></tr></tbody></table>
<h2>Ô ăn quan</h2>
<p>Vẽ hình chữ nhật chia 10 ô vuông, mỗi bên 5 ô, thêm hai ô quan hình bán nguyệt ở hai đầu. Mỗi ô vuông đặt 5 viên sỏi, mỗi ô quan một viên lớn. Tới lượt, bạn bốc hết sỏi của một ô bên mình rồi rải lần lượt từng ô. Rải xong mà ô kế tiếp còn sỏi thì bốc ô đó rải tiếp, gặp ô quan thì dừng. Nếu ô kế tiếp trống và ô sau đó có sỏi thì được ăn ô đó. Khi hai ô quan hết, ai nhiều hơn thì thắng. Thường tính một quan bằng 10 dân, hai bên thống nhất trước khi chơi.</p>
<h2>Lô tô</h2>
<p>Mỗi người một tờ có số. Người hô rút từng số, đọc kèm một câu vè cho vui. Ai kín một hàng ngang trước thì hô “Kinh!”. Quà thắng là kẹo, bánh hoặc quyền chọn kênh tivi.</p>
<h2>Cờ cá ngựa</h2>
<p>Tung xúc xắc để đưa ngựa ra chuồng và về đích, gặp ngựa khác thì đá về. Luật dễ, bé 5, 6 tuổi chơi chung được. Nhà đông thì chia đội hai người một màu.</p>
<h2>Bịt mắt bắt dê</h2>
<p>Đúng trò của năm con Dê. Một người bịt mắt, những người khác đứng quanh, vừa né vừa kêu “be be”. Bắt được ai và đoán đúng tên thì người đó vào thay. Dọn hết ghế, vật nhọn trước khi chơi, tránh xa cầu thang và ao.</p>
<h2>Đoán chữ bằng hành động</h2>
<p>Viết các cụm từ ngày Tết lên giấy: gói bánh chưng, múa lân, đi chợ hoa, bị hỏi khi nào cưới. Một người diễn, không nói, đội mình đoán trong một phút. Đội đoán đúng nhiều hơn được miễn rửa chén.</p>
<h2>Rút thăm lời chúc</h2>
<p>Mỗi người viết ba mẩu giấy, mỗi mẩu một câu chúc hoặc một việc nhỏ như “ôm người ngồi bên trái”. Bỏ chung vào tô, lần lượt rút và làm theo. Trò này hợp bữa cơm tất niên. Có thể dùng <a href="/san-pham/the-loi-chuc-may-man/">thẻ lời chúc</a> thay cho mẩu giấy để người rút giữ lại.</p>
<h2>Kéo co</h2>
<p>Hai đội cân sức nắm một sợi dây to, buộc khăn đỏ ở giữa. Đội nào kéo khăn qua vạch của mình thì thắng, đấu ba hiệp. Đừng quấn dây quanh tay vì dễ bị thương khi dây giật.</p>
<h2>Nhảy bao bố</h2>
<p>Đứng trong bao, hai tay giữ miệng bao, nhảy tới vạch đích rồi về. Chơi tiếp sức theo đội thì ai cũng có phần. Chọn bãi cỏ hoặc sân đất cho đỡ đau khi ngã.</p>
<h2>Đoán ảnh ngày xưa</h2>
<p>Lấy album cũ, che một phần ảnh rồi đố cả nhà: ai đây, chụp năm nào, ở đâu. Người lớn kể chuyện sau tấm ảnh. Trò này không cần chuẩn bị gì, mà thường ngồi lâu nhất.</p>
<h2>Đập niêu</h2>
<p>Treo niêu đất có kẹo bên trong lên dây. Người chơi bịt mắt, cầm gậy, nghe mọi người chỉ đường rồi đập. Người xem đứng cách xa ít nhất vài mét. Nhà có bé nhỏ thì thay niêu bằng hộp giấy cho khỏi mảnh vỡ.</p>
<h2>Trò chơi ngày Tết cho học sinh và trẻ mầm non</h2>
<table class="xuong"><thead><tr><th>Lứa tuổi</th><th>Trò hợp</th><th>Chỉnh lại cho vừa</th></tr></thead><tbody>
<tr><td>Trẻ mầm non</td><td>Bịt mắt bắt dê, đoán ảnh</td><td>Người lớn làm “dê”, bé đi tìm trong vòng tròn nhỏ</td></tr>
<tr><td>Học sinh tiểu học</td><td>Ô ăn quan, nhảy bao bố, cờ cá ngựa</td><td>Chia đội đều, mỗi lượt ngắn để ai cũng được chơi</td></tr>
<tr><td>Học sinh THCS, THPT</td><td>Đoán chữ, kéo co, rút thăm lời chúc</td><td>Chơi theo tổ, cộng điểm qua nhiều vòng</td></tr></tbody></table>
<h2>Vài điều để cuộc chơi vui tới cuối</h2>
<ul><li>Nói luật một lần cho tất cả nghe, chơi thử một lượt.</li><li>Phạt nhẹ và công bằng: hát, kể chuyện cười, rót trà.</li><li>Đánh bài, đá gà ăn tiền là đánh bạc, có thể bị xử lý theo luật, dù chơi trong ngày Tết.</li></ul>
<p>Chơi xong, chụp cả nhà một tấm rồi chọn câu ở bài <a href="/bai-viet/caption-tet/">caption Tết</a> để đăng.</p>''',
  [("Trò chơi ngày Tết cho gia đình ít người là gì?", "Ô ăn quan, cờ cá ngựa và đoán ảnh ngày xưa. Hai, ba người vẫn chơi vui."),
   ("Trò nào chơi được ngay trên bàn ăn?", "Rút thăm lời chúc và lô tô. Chỉ cần giấy bút hoặc một bộ lô tô nhỏ."),
   ("Trò chơi dân gian ngày Tết nào hợp với trẻ em?", "Bịt mắt bắt dê, nhảy bao bố, ô ăn quan. Người lớn nên đứng cạnh và dọn chỗ chơi an toàn trước.")]),

b("phong-tuc-ngay-tet-viet-nam", "Phong tục ngày Tết Việt Nam", "12 phong tục ngày Tết Việt Nam và ý nghĩa",
  "12 phong tục ngày Tết cổ truyền Việt Nam và ý nghĩa",
  "12 phong tục ngày Tết Việt Nam từ cúng ông Táo, gói bánh chưng, xông đất, lì xì đến hóa vàng: ý nghĩa và cách làm ngày nay.",
  "Ngày Tết Việt Nam, hay Tết Nguyên đán, là dịp mừng năm mới theo âm lịch và là kỳ sum họp lớn nhất trong năm của người Việt. Mỗi vùng ăn Tết một kiểu, nhưng 12 phong tục dưới đây nhiều nhà vẫn giữ, từ cúng ông Táo 23 tháng Chạp đến lễ hóa vàng.",
  "Bánh chưng xanh buộc lạt đỏ cạnh cành mai vàng",
  '''<h2>Cúng ông Công, ông Táo</h2>
<p>Ngày 23 tháng Chạp, các nhà cúng tiễn Táo quân về trời báo việc trong năm. Miền Bắc hay cúng cá chép, theo tích cá hóa rồng đưa ông Táo đi. Năm nay ngày này là thứ Bảy 30/1/2027.</p>
<h2>Dọn nhà, lau bàn thờ</h2>
<p>Dọn nhà cuối năm để bỏ điều cũ, đón điều mới. Bàn thờ thường do người lớn trong nhà lau, làm chậm và cẩn thận. Chia việc theo ngày thì xem <a href="/bai-viet/chuan-bi-tet-can-lam-gi/">danh sách chuẩn bị Tết</a>.</p>
<h2>Gói bánh chưng, bánh tét</h2>
<p>Miền Bắc gói bánh chưng vuông, miền Trung và miền Nam gói bánh tét hình trụ. Cả hai đều từ gạo nếp, đậu xanh, thịt heo, gói lá rồi luộc nhiều giờ. Sự tích Lang Liêu kể rằng bánh chưng tượng trưng cho đất, bánh giầy tượng trưng cho trời.</p>
<h2>Chưng hoa mai, hoa đào</h2>
<p>Miền Bắc chưng đào hồng, miền Nam chưng mai vàng, nhiều nhà thêm quất, cúc vạn thọ. Người ta canh tuốt lá, chọn nụ để hoa nở đúng mấy ngày Tết.</p>
<h2>Bày mâm ngũ quả</h2>
<p>Năm loại quả trên bàn thờ là lời ước đủ đầy. Quả gì, bày thế nào tùy vùng, xem kỹ ở bài <a href="/bai-viet/mam-ngu-qua-ngay-tet/">mâm ngũ quả ba miền</a>.</p>
<h2>Treo câu đối, dựng cây nêu</h2>
<p>Câu đối đỏ treo hai bên cửa. Cây nêu là cây tre cao dựng trước sân, xưa tin là để xua điều xấu. Ngày nay cây nêu còn thấy ở đình làng, lễ hội và một số vùng quê.</p>
<h2>Cúng tất niên</h2>
<p>Bữa cơm chiều cuối năm mời tổ tiên về ăn Tết cùng con cháu. Đây là bữa nhiều người cố về cho kịp. Năm nay tất niên rơi vào 29 tháng Chạp, thứ Sáu 5/2/2027.</p>
<h2>Đón giao thừa</h2>
<p>Khoảnh khắc nửa đêm chuyển sang năm mới. Nhiều nhà có mâm cúng ngoài trời và trong nhà, rồi mọi người chúc nhau câu đầu tiên. Bạn xem <a href="/bai-viet/bai-cung-giao-thua-2027/">bài cúng giao thừa 2027</a> cho cả hai lễ. Có nơi đi chùa hoặc hái lộc, ngày nay nhiều người mua cây mía, cành lộc nhỏ thay vì bẻ cành cây công cộng.</p>
<h2>Xông đất</h2>
<p>Người đầu tiên bước vào nhà sau giao thừa được xem là mang vận may cả năm. Nhiều nhà nhờ sẵn người vui tính, khỏe mạnh, hợp tuổi. Không được nhờ thì bạn nên hỏi trước khi ghé nhà ai sáng sớm mùng Một.</p>
<h2>Chúc Tết và lì xì</h2>
<p>Dân gian có câu “Mùng Một Tết cha, mùng Hai Tết mẹ, mùng Ba Tết thầy”: thăm nhà nội, nhà ngoại rồi tới thầy cô. Người lớn mừng tuổi trẻ nhỏ bằng bao đỏ. Xem <a href="/bai-viet/li-xi-ngay-tet/">viết gì lên bao lì xì</a> và <a href="/bai-viet/loi-chuc-tet-2027/">lời chúc theo từng người</a>.</p>
<h2>Kiêng quét nhà ngày đầu năm</h2>
<p>Nhiều nhà không quét nhà, đổ rác mùng Một vì sợ quét mất lộc. Cũng có nhà kiêng cãi nhau, làm vỡ đồ, cho lửa. Đây là quan niệm để mọi người nói năng nhẹ nhàng và nghỉ ngơi, bạn theo nếp nhà mình là được.</p>
<h2>Khai bút và hóa vàng</h2>
<p>Khai bút là viết những chữ đầu tiên của năm, học sinh hay chọn giờ đẹp để viết điều mình mong. Lễ hóa vàng, thường từ mùng Ba đến mùng Năm, tiễn tổ tiên sau mấy ngày Tết và khép lại phần lễ.</p>
<h2>Phong tục ngày Tết ở các vùng miền khác nhau thế nào?</h2>
<table class="xuong"><thead><tr><th>Vùng</th><th>Hoa</th><th>Bánh</th><th>Nét riêng</th></tr></thead><tbody>
<tr><td>Miền Bắc</td><td>Đào, quất</td><td>Bánh chưng</td><td>Mâm cỗ có thịt đông, dưa hành</td></tr>
<tr><td>Miền Trung</td><td>Mai, cúc</td><td>Bánh tét, bánh tổ</td><td>Nhiều loại bánh mứt, dưa món</td></tr>
<tr><td>Miền Nam</td><td>Mai vàng</td><td>Bánh tét</td><td>Thịt kho trứng, canh khổ qua</td></tr></tbody></table>
<h2>Người trẻ giữ Tết theo cách nào?</h2>
<p>Không cần làm đủ 12 điều. Chọn một việc mỗi năm cả nhà cùng làm, như gói bánh, viết thiệp cho ông bà hay chụp một tấm ảnh trước cửa, lặp lại vài năm là thành nếp riêng. Ở xa không về được, bạn ''' + THIEP + ''' ghi tên từng người rồi gọi video lúc giao thừa.</p>''',
  [("Tết Nguyên đán Việt Nam là gì?", "Là Tết mừng năm mới theo âm lịch, dịp sum họp gia đình, tưởng nhớ tổ tiên và chúc nhau điều lành. Năm 2027, mùng Một Tết là thứ Bảy 6/2."),
   ("Tết ba miền khác nhau ở điểm nào?", "Dễ thấy nhất là hoa và bánh: miền Bắc có đào và bánh chưng, miền Nam có mai và bánh tét, miền Trung có cả bánh tét và nhiều món bánh, mứt riêng."),
   ("Mùng Một Tết nên kiêng gì?", "Phổ biến là kiêng quét nhà, cãi nhau, làm vỡ đồ và tới nhà người khác quá sớm khi chưa được mời. Mỗi nhà một nếp, bạn hỏi người lớn trong nhà."),
   ("Ăn Tết đến ngày nào thì hết?", "Phần lễ thường khép lại sau hóa vàng, từ mùng Ba đến mùng Năm. Nhiều nơi còn hội xuân tới hết tháng Giêng.")]),
]
# Từ khóa người dùng gõ thật (lấy từ gợi ý tìm kiếm của Google 26/12/2026): hiện cuối bài, trong thẻ keywords và dữ liệu Article.
TK_TET = {
 "bai-cung-giao-thua-2027": ["bài cúng giao thừa", "bài cúng giao thừa 2027", "văn khấn giao thừa ngoài trời", "văn khấn giao thừa trong nhà", "mâm cúng giao thừa gồm những gì", "cúng giao thừa mấy giờ", "bài cúng giao thừa ngắn gọn"],
 "tet-2027-la-ngay-nao": ["Tết 2027 là ngày nào", "Tết Nguyên đán 2027", "lịch nghỉ Tết 2027", "còn bao nhiêu ngày nữa đến Tết", "Tết 2027 có 30 Tết không", "lịch nghỉ Tết 2027 của học sinh"],
 "loi-chuc-tet-2027": ["lời chúc Tết 2027", "lời chúc Tết ngắn gọn", "chúc Tết ông bà", "chúc Tết sếp", "lời chúc Tết ý nghĩa", "lời chúc Tết bằng tiếng Anh"],
 "cau-doi-tet": ["câu đối Tết", "câu đối Tết 2027", "câu đối Tết năm Đinh Mùi", "câu đối Tết 7 chữ", "câu đối Tết ngắn gọn", "câu đối Tết con Dê"],
 "caption-tet": ["caption Tết", "caption Tết 2027", "caption Tết hài hước", "stt Tết ngắn gọn", "cap Tết áo dài", "cap Tết xa nhà"],
 "mam-ngu-qua-ngay-tet": ["mâm ngũ quả ngày Tết", "mâm ngũ quả miền Bắc", "mâm ngũ quả miền Trung", "mâm ngũ quả miền Nam", "cách bày mâm ngũ quả", "mâm ngũ quả gồm những gì"],
 "chuan-bi-tet-can-lam-gi": ["chuẩn bị Tết", "những thứ cần chuẩn bị Tết", "chuẩn bị Tết Nguyên đán", "dọn nhà đón Tết", "mua sắm Tết 2027"],
 "li-xi-ngay-tet": ["lì xì Tết 2027", "câu chúc lì xì", "câu chúc lì xì hài hước", "bao lì xì con Dê", "câu chúc khi nhận lì xì", "ý nghĩa lì xì"],
 "trang-tri-tet-bang-giay": ["trang trí Tết bằng giấy", "trang trí Tết 2027", "trang trí Tết lớp học", "trang trí Tết đơn giản, đẹp", "hoa mai giấy", "trang trí Tết năm con Dê"],
 "tro-choi-ngay-tet": ["trò chơi ngày Tết", "trò chơi ngày Tết cho gia đình", "trò chơi ngày Tết cho học sinh", "trò chơi ngày Tết cho trẻ mầm non", "trò chơi dân gian ngày Tết"],
 "phong-tuc-ngay-tet-viet-nam": ["phong tục ngày Tết", "ngày Tết Việt Nam", "phong tục ngày Tết cổ truyền", "phong tục ngày Tết ở các vùng miền", "Tết Nguyên đán Việt Nam"],
}
for k in BAI_TET: k["tk"] = TK_TET[k["slug"]]
BAI_TET[0]["video"] = dict(id="l8Ja7HJwqVc", ngang=True, dau="Xem video hướng dẫn cúng giao thừa 2027", ten="Hướng dẫn cúng giao thừa 2027 từng bước: giờ cúng, mâm cúng, văn khấn", mo="Chú Trưa mặc áo dài khăn đóng hướng dẫn cúng giao thừa 2027 trong 84 giây: ngày giờ, mâm ngoài trời, mâm trong nhà, năm bước làm lễ và văn khấn ngắn.", ngay="2026-12-26T21:38:00+07:00", dai="PT1M24S")
