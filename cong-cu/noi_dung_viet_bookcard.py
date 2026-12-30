"""Bài "Cách viết thiệp bookcard chuẩn". Chủ shop gửi ảnh Google 30/12/2026: web chưa hiện ở câu này. Bài bookcard-vui lo "câu vui, thẻ kẹp sách", bài này lo "cách viết, bố cục từng mặt".
Hình: ../images/bookcard/ (vẽ từ ../../anh-bai-bookcard/)."""
from noi_dung_hot import UL, OL
from khung import NHAN_TIN
BAO, THE, DL, SN, TY = "52423270379", "58023336755", "49973297873", "43437497763", "40137522044"
A = "images/bookcard/"
def mau(ten, bia, trai, phai, sau): return f"<h4>{ten}</h4><blockquote><b>Bìa:</b> {bia}<br><b>Trang trái:</b> {trai}<br><b>Trang phải:</b> {phai}<br><b>Bìa sau:</b> {sau}</blockquote>"
MAU = [
 ("Sinh nhật", [
  ("Mẫu 1: bạn thân", "Thêm một tuổi rồi nha", "Gửi Linh, mình vẫn nhớ sinh nhật năm ngoái, bánh kem bị úp mà ai cũng cười.", "Chúc bạn tuổi mới có nhiều chuyện để cười như vậy, và bánh thì còn nguyên.", "Bạn của bạn, Minh"),
  ("Mẫu 2: anh chị em", "Mừng tuổi mới", "Gửi chị Hai, hồi nhỏ chị nhường em miếng gà ngon nhất.", "Giờ em lớn rồi, năm nay em đãi. Chúc chị khỏe và bớt lo cho em.", "Em út của chị")]),
 ("Cảm ơn", [
  ("Mẫu 3: thầy cô", "Con cảm ơn cô", "Kính gửi cô Hạnh, con còn nhớ buổi cô ở lại giảng bài cho con sau giờ học.", "Nhờ buổi đó con hết sợ môn Toán. Con chúc cô nhiều sức khỏe.", "Học trò của cô, Nam, lớp 9A"),
  ("Mẫu 4: đồng nghiệp", "Cảm ơn bạn đã giúp", "Gửi Thảo, tuần trước không có bạn thì mình không kịp nộp báo cáo.", "Cảm ơn bạn nhiều. Lần tới bạn cần, cứ gọi mình.", "Quân, phòng kế toán")]),
 ("Tình yêu", [
  ("Mẫu 5: đang quen", "Chuyện của hai đứa", "Gửi em, trang này anh để dành cho buổi đầu mình đi ăn, em gọi món mà quên mang ví.", "Anh vui vì bữa đó em quên. Mình viết tiếp mấy trang sau nha.", "Thương em, và ngày tặng"),
  ("Mẫu 6: tỏ tình nhẹ nhàng", "Có chuyện này muốn nói", "Gửi bạn, mình nói chuyện với bạn dễ hơn với bất kỳ ai.", "Mình thích bạn. Bạn không cần trả lời liền, đọc xong cười một cái là được.", "Người ngồi bàn sau")]),
 ("Gia đình", [
  ("Mẫu 7: gửi mẹ", "Mẹ ơi", "Con gửi mẹ, con nhớ mấy bữa về trễ mà cơm vẫn còn nóng.", "Con cảm ơn mẹ. Cuối tuần này con về, mẹ để con nấu.", "Con của mẹ"),
  ("Mẫu 8: gửi ông bà", "Kính tặng ông bà", "Con kính gửi ông bà, con thích nhất những buổi chiều nghe ông kể chuyện.", "Con kính chúc ông bà mạnh khỏe, ăn ngon, ngủ yên giấc.", "Cháu của ông bà")]),
 ("Động viên, chia tay", [
  ("Mẫu 9: bạn sắp thi", "Từ từ rồi cũng tới", "Gửi An, mình thấy bạn học tới khuya cả tháng nay.", "Thi xong mình đi ăn, kết quả sao cũng đi. Chúc bạn bình tĩnh làm bài.", "Đứa sẽ trả tiền bữa đó"),
  ("Mẫu 10: đồng nghiệp nghỉ việc", "Hẹn gặp lại", "Gửi chị Vy, ngày đầu em vào làm, chị là người rủ em đi ăn trưa.", "Chúc chị chỗ mới nhiều người dễ thương. Bữa trưa nào rảnh thì gọi em nha.", "Em Tú")]),
 ("Tặng kèm sách, kèm quà của tiệm", [
  ("Mẫu 11: tặng sách", "Tặng bạn cuốn này", "Gửi Hà, đọc tới trang đầu là mình nghĩ tới bạn.", "Mong bạn gặp được một trang viết đúng cho mình. Đọc xong kể mình nghe.", "Tên bạn và ngày tặng"),
  ("Mẫu 12: tiệm nhỏ cảm ơn khách", "Cảm ơn bạn đã ghé", "Chào bạn, món này được tụi mình gói tay sáng nay.", "Mong bạn mở ra thấy vui. Có gì chưa ổn, bạn nhắn để tụi mình sửa.", "Tên tiệm và cách liên hệ")]),
]
SO = sum(len(x[1]) for x in MAU); assert SO == 12
bai = dict(slug="cach-viet-thiep-bookcard", chum="thu-postcard", ngay="2026-12-30", img=DL, nut="Cách viết thiệp bookcard",
  nho=A+"cach-viet-thiep-bookcard-nho.jpg", anh=(A+"cach-viet-thiep-bookcard.jpg", "Cách viết thiệp bookcard: mẫu bìa Cảm ơn vì đã ở đây, có mèo Cam và chó Mực do Buổi Trưa Hè vẽ", 1200, 630),
  tt="Cách viết thiệp bookcard: bố cục 4 mặt, 12 mẫu",
  title="Cách viết thiệp bookcard chuẩn: bố cục 4 mặt và 12 mẫu lời viết sẵn",
  desc="Cách viết thiệp bookcard chuẩn theo 4 mặt: bìa trước, trang trái, trang phải, bìa sau. Có 12 mẫu lời viết sẵn, cỡ thiệp, số câu nên viết và lỗi hay gặp.",
  lead="Thiệp bookcard là thiệp gấp mở ra như cuốn sách nhỏ, có 4 mặt. Cách viết dễ nhớ nhất: bìa trước ghi 3 đến 7 chữ, trang trái gọi tên và nhắc một kỷ niệm, trang phải viết lời cảm ơn hoặc lời chúc, bìa sau ký tên và ghi ngày. Cả tấm chỉ cần 4 đến 6 câu.",
  tk=["cách viết thiệp bookcard chuẩn", "cách viết thiệp bookcard", "thiệp bookcard", "bookcard là gì", "bố cục thiệp bookcard", "viết gì trong bookcard", "mẫu viết bookcard", "cách viết bookcard tặng bạn", "kích thước thiệp bookcard", "thiệp gấp đôi viết mặt nào"],
  than=f"""<h2>Bố cục thiệp bookcard: mỗi mặt viết gì?</h2>
<img class="anh-rong" src="/{A}bo-cuc-4-mat-thiep-bookcard.jpg" alt="Bố cục 4 mặt thiệp bookcard: bìa trước ghi tiêu đề ngắn, trang trái gọi tên và kỷ niệm, trang phải lời cảm ơn và lời chúc, bìa sau ký tên và ngày viết" width="1240" height="600" loading="lazy">
<table class="xuong"><thead><tr><th>Mặt thiệp</th><th>Viết gì</th><th>Dài bao nhiêu</th></tr></thead><tbody>
<tr><td><b>1. Bìa trước</b></td><td>Tiêu đề ngắn hoặc tên người nhận, kèm một hình</td><td>3 đến 7 chữ</td></tr>
<tr><td><b>2. Trang trái</b></td><td>Gọi tên, nhắc một kỷ niệm hoặc lý do tặng</td><td>1 đến 2 câu</td></tr>
<tr><td><b>3. Trang phải</b></td><td>Lời cảm ơn, lời chúc hoặc điều muốn nói nhất</td><td>2 đến 3 câu</td></tr>
<tr><td><b>4. Bìa sau</b></td><td>Lời kết ngắn, tên bạn, ngày viết</td><td>1 dòng</td></tr></tbody></table>
<p>Không có quy định bắt buộc nào cho bookcard. Đây là cách chia mà Buổi Trưa Hè gợi ý, vì người nhận mở thiệp sẽ đọc từ trái sang phải. Ít chữ thì bạn để trống trang trái, hoặc vẽ một hình nhỏ.</p>
<h2>Bookcard là gì, khác thiệp thường chỗ nào?</h2>
<p>Từ “bookcard” chưa có định nghĩa cố định. Ở bài này, bookcard là thiệp gấp mở như cuốn sách. Cũng có người gọi tấm thẻ kẹp trong sách là bookcard. Nếu bạn tìm loại đó, xem <a href="/bai-viet/bookcard-vui/">45 câu vui ghi lên thẻ kẹp sách</a>.</p>
<table class="xuong"><thead><tr><th>Loại</th><th>Chỗ viết</th><th>Hợp với</th></tr></thead><tbody>
<tr><td><b>Bookcard, thiệp gấp</b></td><td>2 trang trong và bìa sau</td><td>Có chuyện để kể, muốn người nhận mở ra đọc</td></tr>
<tr><td><b>Postcard</b></td><td>1 mặt sau</td><td>Lời ngắn, <a href="/bai-viet/postcard-viet-gi/">gửi bưu điện hoặc trao tay</a></td></tr>
<tr><td><b>Thẻ nhỏ</b></td><td>1 đến 2 câu</td><td>Kẹp vào quà, vào sách</td></tr></tbody></table>
<h2>Cách viết thiệp bookcard trong 6 bước</h2>
{OL(["<b>Chọn một điều muốn nói.</b> Cảm ơn, chúc mừng, xin lỗi hay thương. Một tấm chỉ nên một ý chính.", "<b>Viết nháp ra giấy khác.</b> Đủ ba phần: gọi tên, một kỷ niệm, một lời chúc.", "<b>Cắt bớt.</b> Bỏ những câu ai cũng viết được, giữ câu chỉ hai người hiểu.", "<b>Chia vào từng mặt.</b> Kỷ niệm sang trang trái, lời chúc sang trang phải.", "<b>Kẻ dòng mờ bằng bút chì rồi viết.</b> Chừa lề khoảng 1 cm, đừng viết sát nếp gấp.", "<b>Chờ mực khô rồi mới gấp.</b> Gấp sớm, chữ trang phải dễ in ngược sang trang trái."])}
<h2>12 mẫu viết thiệp bookcard theo từng dịp</h2>
<p>Các mẫu do Buổi Trưa Hè tự viết. Bạn chép về rồi đổi tên, đổi kỷ niệm cho đúng chuyện của mình.</p>
{"".join(f"<h3>{t}</h3>" + "".join(mau(*m) for m in ds) for t, ds in MAU)}
<p>Muốn thêm lời chúc theo dịp, bạn xem <a href="/bai-viet/viet-gi-trong-thiep/">viết gì trong thiệp</a>, <a href="/bai-viet/thiep-sinh-nhat-de-thuong/">40 lời chúc sinh nhật</a> và <a href="/bai-viet/thiep-valentine-viet-gi/">lời viết thiệp Valentine</a>.</p>
<h2>Bí chữ? Dùng công thức một câu</h2>
<p><b>“Cảm ơn (tên) vì (một việc cụ thể). Chúc (tên) (một điều nhỏ, có thật).”</b></p>
<p>Ví dụ: “Cảm ơn Linh vì đã chờ mình dưới mưa. Chúc Linh tuần này ngủ sớm được một bữa.” Chỉ hai câu mà người nhận biết bạn viết cho riêng họ.</p>
<h2>Kích thước thiệp bookcard và chọn bút</h2>
{UL(["<b>Gấp tờ A5:</b> được thiệp A6, 10,5 x 14,8 cm. Đủ chỗ cho 4 đến 6 câu, dễ tìm bao thư.", "<b>Gấp tờ A4:</b> được thiệp A5, 14,8 x 21 cm. Hợp khi nhiều người cùng ký.", "<b>Bút:</b> thử ở mép giấy thừa trước, xem mực có lem hoặc hằn sang mặt sau không.", "<b>Số kiểu chữ:</b> một kiểu cho bìa, một kiểu cho bên trong là đủ gọn."])}
<p>Chưa biết giấy của mình có vừa bao không, bạn xem <a href="/bai-viet/bao-thu-a6-dung-giay-gi/">bao thư A6 đựng vừa giấy gì</a>.</p>
<h2>5 lỗi hay gặp khi viết bookcard</h2>
{UL(["<b>Viết kín cả hai trang.</b> Người nhận ngại đọc. Chừa trống khoảng một phần ba trang.", "<b>Chỉ có lời chúc chung chung.</b> Thêm một chuyện có thật của hai người.", "<b>Quên ghi ngày.</b> Vài năm sau đọc lại sẽ tiếc.", "<b>Viết thẳng, không nháp.</b> Sai một chữ là phải bỏ cả tấm.", "<b>Xưng hô lẫn lộn.</b> Chọn một cách xưng từ đầu đến cuối."])}
<h2>Không kịp tự làm thì dùng thiệp có sẵn</h2>
<p>Buổi Trưa Hè chưa bán thiệp gấp dạng bookcard. Shop có thiệp phẳng để viết tay, bạn dùng cùng cách trên: kỷ niệm viết trước, lời chúc viết sau, ký tên ở góc.</p>
{UL([f"<b>[[sp:{SN}|Thiệp sinh nhật]]:</b> giá <b>[[gia:{SN}]]</b>.", f"<b>[[sp:{TY}|Thiệp tình yêu]]:</b> giá <b>[[gia:{TY}]]</b>.", f"<b>[[sp:{DL}|Thiệp động lực]]:</b> giá <b>[[gia:{DL}]]</b>.", f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]:</b> giá <b>[[gia:{THE}]]</b>, có sẵn câu chúc.", f"<b>[[sp:{BAO}|Bao thư trắng A6]]:</b> giá <b>[[gia:{BAO}]]</b>, vừa thiệp A6."])}
<p>Giá trên Shopee ghi nhận ngày [[ngay]].</p>
<p>Biết muốn tặng ai mà chưa biết viết gì? Bạn chép một câu này gửi shop:</p>
{UL(["“Shop ơi, mình muốn cảm ơn cô giáo, viết câu gì cho tự nhiên ạ?”", "“Shop ơi, mình tặng bạn thân, chọn giúp mình một mẫu thiệp nha.”"])}
<p><a class="btn" href="{NHAN_TIN}" target="_blank" rel="noopener">Nhắn shop gợi ý câu viết</a></p>""",
  faq=[("Cách viết thiệp bookcard chuẩn là gì?", "Chia lời viết theo 4 mặt: bìa trước ghi tiêu đề 3 đến 7 chữ, trang trái gọi tên và nhắc một kỷ niệm, trang phải viết lời cảm ơn hoặc lời chúc, bìa sau ký tên và ghi ngày."),
   ("Thiệp bookcard nên viết mấy câu?", "Khoảng 4 đến 6 câu cho cả tấm: 1 đến 2 câu ở trang trái, 2 đến 3 câu ở trang phải, 1 dòng kết ở bìa sau."),
   ("Thiệp gấp đôi thì viết ở mặt nào?", "Viết phần chính ở trang trong bên phải, vì người nhận thường nhìn vào đó khi mở thiệp. Trang trái để kỷ niệm, hình vẽ hoặc để trống."),
   ("Kích thước thiệp bookcard bao nhiêu?", "Không có cỡ bắt buộc. Dễ làm nhất là gấp đôi tờ A5 thành thiệp A6, 10,5 x 14,8 cm, bỏ vừa bao thư A6."),
   ("Mở đầu thiệp bookcard thế nào?", "Gọi tên người nhận theo cách bạn vẫn gọi, rồi vào thẳng một chuyện có thật. Ví dụ: “Gửi Linh, mình vẫn nhớ sinh nhật năm ngoái”."),
   ("Bookcard khác postcard thế nào?", "Bookcard ở đây là thiệp gấp, mở ra có hai trang trong. Postcard là tấm phẳng, một mặt hình, một mặt viết.")])
BAI_VIET_BOOKCARD = [bai]
