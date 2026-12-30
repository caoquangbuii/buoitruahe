"""Bài "Cách làm thiệp chúc mừng năm mới", chỉ lên web từ ngày 31/12/2026 (biến `ngay`, xem RA trong noi_dung_hot.py). Xem thử trước: đặt XEM_HET=1.
Hình: ../images/nam-moi-2027/ (vẽ từ ../../thiet-ke-nam-moi-2027/). Trang /thiet-ke-thiep/nam-moi/ lo từ khóa "thiệp online", bài này lo "cách làm, tự làm, đơn giản, giấy A4"."""
from noi_dung_hot import UL, OL, RA
from khung import NHAN_TIN
BAO, THE = "52423270379", "58023336755"
A = "images/nam-moi-2027/"
CAU = [
 ("Câu ngắn cho mặt trước", "Mặt trước chỉ cần 3 đến 7 chữ, viết to.", [
  "Chúc mừng năm mới 2027",
  "Năm mới, mình vẫn là bạn nha",
  "2027 ơi, nhẹ tay thôi",
  "Năm mới ăn ngon ngủ kỹ"]),
 ("Lời viết bên trong, gửi bạn bè", "Nhắc một chuyện của hai đứa, rồi chúc một điều nhỏ.", [
  "Năm rồi tụi mình cười nhiều hơn khóc, vậy là lời. Năm mới cười tiếp nha.",
  "Chúc bạn 2027 mở app ngân hàng ra là thấy vui.",
  "Năm mới bớt thức khuya, nếu có thức thì nhớ rủ mình.",
  "Cảm ơn vì đã nghe mình than cả năm. Năm sau mình than ít lại, chắc vậy."]),
 ("Lời viết bên trong, gửi ba mẹ, thầy cô", "Giản dị, có một việc cụ thể.", [
  "Năm mới con mong ba mẹ khỏe. Cuối tuần này con về ăn cơm.",
  "Con cảm ơn mẹ vì những bữa cơm chờ con. Chúc mẹ năm mới ngủ ngon hơn.",
  "Em cảm ơn thầy cô đã kiên nhẫn với em. Chúc thầy cô năm mới nhiều niềm vui."]),
]
SO = sum(len(x[2]) for x in CAU); assert SO == 11
MUC = "".join(f"<h3>{t}</h3><p>{m}</p>{UL(c)}" for t, m, c in CAU)
bai = dict(slug="cach-lam-thiep-chuc-mung-nam-moi", chum="thu-postcard", ngay="2026-12-31", img=THE, nut="Cách làm thiệp năm mới",
  nho=A+"cach-lam-thiep-chuc-mung-nam-moi-nho.jpg", anh=(A+"cach-lam-thiep-chuc-mung-nam-moi.jpg", "Cách làm thiệp chúc mừng năm mới đơn giản bằng giấy A4, hình mèo Cam, dê Bông và chó Mực đội nón tiệc do Buổi Trưa Hè vẽ", 1200, 630),
  tt="Cách làm thiệp chúc mừng năm mới 2027",
  title="Cách làm thiệp chúc mừng năm mới 2027 đơn giản bằng giấy A4",
  desc="Cách làm thiệp chúc mừng năm mới 2027 đơn giản bằng giấy A4: 5 bước, 4 ý tưởng trang trí, kích thước thiệp, câu viết tiếng Việt, tiếng Anh, kèm mẫu để vẽ theo.",
  lead="Cách làm thiệp chúc mừng năm mới đơn giản nhất: cắt đôi tờ giấy A4, gấp đôi mỗi nửa thành thiệp khổ A6, vẽ mặt trước, viết lời chúc bên trong rồi bỏ vào bao thư. Một tờ A4 làm được 2 tấm. Dưới đây là từng bước, 4 ý tưởng trang trí và câu viết sẵn để bạn chép.",
  tk=["cách làm thiệp chúc mừng năm mới", "cách làm thiệp chúc mừng năm mới đơn giản", "cách làm thiệp chúc mừng năm mới bằng giấy A4", "thiệp chúc mừng năm mới 2027", "thiệp chúc mừng năm mới tự làm", "vẽ thiệp chúc mừng năm mới 2027", "thiệp chúc mừng năm mới kích thước", "thiệp chúc mừng năm mới bằng tiếng Anh", "cách viết thiệp chúc mừng năm mới", "mẫu thiệp chúc mừng năm mới"],
  than=f"""<h2>Cần chuẩn bị gì?</h2>
{UL(["<b>Giấy:</b> 1 tờ A4. Giấy dày thì thiệp đứng và ít bị lem mực sang mặt sau.", "<b>Bút:</b> 1 bút chì để phác, vài màu tươi để tô và viền.", "<b>Kéo, thước.</b> Có keo và giấy màu thì làm thêm được kiểu dán hình.", "<b>Bao thư:</b> loại đựng vừa giấy A6."])}
<h2>5 bước làm thiệp chúc mừng năm mới bằng giấy A4</h2>
<img class="anh-rong" src="/{A}gap-giay-a4-lam-thiep.jpg" alt="Ba bước gấp giấy A4 làm thiệp chúc mừng năm mới: cắt đôi tờ A4, gấp đôi tờ A5 thành khổ A6, vẽ mặt trước" width="1200" height="560" loading="lazy">
{OL(["<b>Cắt đôi tờ A4.</b> Cắt theo đường giữa của cạnh dài, bạn có 2 tờ A5.", "<b>Gấp đôi tờ A5.</b> Miết nếp gấp bằng cạnh thước cho phẳng. Thiệp gấp lại là khổ A6.", "<b>Phác bằng bút chì.</b> Chia mặt trước làm hai: nửa trên để chữ, nửa dưới để hình.", "<b>Tô màu rồi viền.</b> Chọn 3 đến 4 màu tươi, viền bằng màu đậm hơn cùng tông để hình rõ nét mà vẫn tươi. Chờ mực khô rồi mới tẩy nét chì.", "<b>Viết lời chúc bên trong.</b> Viết nháp ra giấy khác trước, ký tên và ghi ngày ở góc."])}
<h2>Vẽ gì trên thiệp chúc mừng năm mới 2027?</h2>
<p>Bạn có thể vẽ theo mẫu này của Buổi Trưa Hè. Ba nhân vật là mèo Cam, dê Bông và chó Mực. Có bạn dê vì Tết Nguyên đán 2027 là Tết Đinh Mùi.</p>
<img class="anh-rong" src="/{A}thiep-chuc-mung-nam-moi-2027.jpg" alt="Mẫu thiệp chúc mừng năm mới 2027 ghi Buổi Trưa Hè chúc mừng năm mới, có mèo Cam, dê Bông và chó Mực đội nón tiệc trước ông mặt trời, có dây cờ và bong bóng" width="1080" height="1350" loading="lazy">
<h3>4 ý tưởng trang trí dễ làm</h3>
{UL(["<b>Pháo hoa bằng nét thẳng:</b> chấm một chấm giữa, kẻ 8 đến 10 nét tỏa ra, chấm thêm một chấm ở đầu mỗi nét.", "<b>Số 2027 thật to:</b> vẽ bốn con số tròn mập, mỗi số một màu tươi.", "<b>Con vật đội nón tiệc:</b> vẽ một hình tròn làm mặt, thêm tai, rồi đặt một hình tam giác lên đầu.", "<b>Hình nổi 3D:</b> khi thiệp đang gấp, từ mép có nếp gấp cắt thẳng vào trong 2 đường song song, vuông góc với nếp gấp, mỗi đường dài khoảng 2 cm. Mở ra, đẩy phần giữa hai đường cắt vào trong thành cái bậc, rồi dán hình lên bậc."])}
<h2>Kích thước thiệp chúc mừng năm mới</h2>
<table class="xuong"><thead><tr><th>Giấy bạn có</th><th>Cách làm</th><th>Kích thước thiệp làm xong</th></tr></thead><tbody>
<tr><td><b>Nửa tờ A4 (A5)</b></td><td>Gấp đôi</td><td>A6: 10,5 x 14,8 cm</td></tr>
<tr><td><b>Một tờ A4</b></td><td>Gấp đôi</td><td>A5: 14,8 x 21 cm</td></tr>
<tr><td><b>Một phần tư tờ A4 (A6)</b></td><td>Để phẳng, không gấp</td><td>Kiểu postcard: 10,5 x 14,8 cm</td></tr></tbody></table>
<p>Khổ A6 dễ tìm bao thư và đủ chỗ viết 3 đến 5 câu. Bao thư nên lớn hơn thiệp một chút, ví dụ 16 x 11 cm, để bỏ vào không bị cấn. Xem thêm <a href="/bai-viet/bao-thu-a6-dung-giay-gi/">bao thư A6 đựng vừa giấy gì</a>.</p>
<h2>Cách viết thiệp chúc mừng năm mới</h2>
<p>Viết theo ba ý: gọi tên người nhận, nhắc một chuyện trong năm cũ, chúc một điều nhỏ cho năm mới. Các câu dưới đây do Buổi Trưa Hè tự viết, bạn đổi xưng hô cho hợp.</p>
{MUC}
<p>Cần thêm câu theo từng người nhận, bạn xem <a href="/bai-viet/loi-chuc-nam-moi-2027/">30 lời chúc năm mới 2027</a>.</p>
<p><b>Cầm bút mà vẫn bí chữ?</b> Bạn <a href="{NHAN_TIN}" target="_blank" rel="noopener">nhắn fanpage Buổi Trưa Hè</a>, kể shop nghe bạn tặng ai, shop gợi ý câu viết cho hợp.</p>
<h2>Viết thiệp chúc mừng năm mới bằng tiếng Anh</h2>
{UL(["Happy New Year 2027! (Chúc mừng năm mới 2027!)", "Wishing you a happy and healthy New Year. (Chúc bạn một năm mới vui và khỏe.)", "Thank you for a wonderful year. (Cảm ơn bạn vì một năm thật đẹp.)", "Here’s to new adventures together! (Cùng nhau đi thêm nhiều chuyến mới nha!)"])}
<p>Viết “New Year” thì nhớ viết hoa chữ N và chữ Y.</p>
<h2>Không kịp làm thiệp giấy thì sao?</h2>
{UL(["<b>Làm thiệp trên điện thoại:</b> mở <a href=\"/thiet-ke-thiep/nam-moi/\">trang làm thiệp năm mới online</a>, chọn mẫu, ghi tên rồi gửi link. Miễn phí, không cần đăng nhập.", "<b>Chụp tấm thiệp giấy gửi trước:</b> tối giao thừa gửi ảnh, hôm sau trao thiệp thật.", f"<b>Dùng món có sẵn:</b> [[sp:{THE}|thẻ lời chúc may mắn]] giá <b>[[gia:{THE}]]</b>, [[sp:{BAO}|bao thư trắng A6]] giá <b>[[gia:{BAO}]]</b> trên Shopee."])}
<p>Giá ghi nhận ngày [[ngay]].</p>
<p><a class="btn" href="/thiet-ke-thiep/nam-moi/">Làm thiệp năm mới online</a></p>
<h2>Chưa biết chọn thẻ nào để tặng năm mới?</h2>
<p>Có người bạn cả năm nghe bạn than, có người mẹ tối nào cũng chờ cơm. Một tấm thẻ nhỏ ghi đúng tên họ là đủ để họ biết bạn nhớ. Bạn chỉ cần nói tặng ai, shop gợi ý mẫu cùng câu viết.</p>
<p>Chép một câu dưới đây gửi shop là được:</p>
{UL(["“Shop ơi, mình muốn tặng bạn thân, gợi ý giúp mình 1 mẫu thẻ nha.”", "“Shop ơi, mình tặng ba mẹ dịp năm mới, nên viết câu gì ạ?”", "“Shop ơi, mình cần thẻ kèm bao thư, còn mẫu nào vui vui không?”"])}
<p>Cần quà gấp thì nhớ nói ngày bạn định tặng, để shop xem có kịp giao không.</p>
<p><a class="btn" href="{NHAN_TIN}" target="_blank" rel="noopener">Nhắn shop chọn thẻ giúp mình</a></p>""",
  faq=[("Làm thiệp chúc mừng năm mới bằng giấy A4 thế nào?", "Cắt đôi tờ A4 thành 2 tờ A5, gấp đôi mỗi tờ thành thiệp khổ A6, vẽ mặt trước rồi viết lời chúc bên trong. Một tờ A4 làm được 2 tấm."),
   ("Thiệp chúc mừng năm mới kích thước bao nhiêu?", "Khổ dễ dùng là A6, tức 10,5 x 14,8 cm khi gấp lại, bỏ vừa bao thư A6. Muốn thiệp to hơn thì gấp đôi cả tờ A4, được khổ A5 là 14,8 x 21 cm."),
   ("Vẽ gì trên thiệp chúc mừng năm mới 2027?", "Vẽ pháo hoa, số 2027 thật to, hoặc con vật đội nón tiệc. Nếu tặng dịp Tết Nguyên đán thì thêm con dê, vì năm 2027 là năm Đinh Mùi."),
   ("Viết gì trong thiệp chúc mừng năm mới?", "Gọi tên người nhận, nhắc một chuyện trong năm cũ, chúc một điều nhỏ cho năm mới, rồi ký tên. Ba đến năm câu là đủ."),
   ("Thiệp chúc mừng năm mới tiếng Anh ghi gì?", "Mặt trước ghi “Happy New Year 2027!”. Bên trong có thể viết “Wishing you a happy and healthy New Year”, nghĩa là chúc bạn một năm mới vui và khỏe."),
   ("Nên tặng thiệp năm mới vào ngày nào?", "Dịp năm mới dương lịch thì tặng từ 31/12/2026 đến vài ngày đầu tháng 1/2027. Dịp Tết Nguyên đán 2027 thì tặng trước mùng 1, tức trước ngày 6/2/2027.")])
BAI_THIEP_NAM_MOI = [bai] if RA(bai["ngay"]) else []
