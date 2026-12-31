"""Bài "Tết 2027 không có ngày 30" (đăng 31/12/2026, kèm clip). Nối vào BAI_TET trong tao_trang.py.
Bài tet-2027-la-ngay-nao lo từ khóa "Tết 2027 là ngày nào, lịch nghỉ"; bài này lo "có 30 Tết không, vì sao tháng Chạp thiếu, năm nào có lại, giỗ ngày 30".
Bảng các năm: tính bằng thuật toán âm lịch Việt Nam (múi giờ 7), khớp mùng Một đã biết của 2023 đến 2034. Tháng Chạp 29 ngày: Tết 2025 đến 2032; 30 ngày trở lại: Tết 2033.
Clip để thẳng trên web (video/), vì bản YouTube mNekx5HHVTo tới 19:30 ngày 4/1/2027 mới công khai."""
import datetime
from noi_dung_tet import b, ds, THIEP
from khung import NHAN_TIN
THE, BAO = "58023336755", "52423270379"
THU = ["thứ Hai", "thứ Ba", "thứ Tư", "thứ Năm", "thứ Sáu", "thứ Bảy", "Chủ Nhật"]
NAM = [(2024, 2, 10, 30), (2025, 1, 29, 29), (2026, 2, 17, 29), (2027, 2, 6, 29), (2028, 1, 26, 29), (2029, 2, 13, 29), (2030, 2, 2, 29), (2031, 1, 23, 29), (2032, 2, 11, 29), (2033, 1, 31, 30)]
def ngay(d): return f"{THU[d.weekday()]} {d.day}/{d.month}/{d.year}"
def hang(n, t, g, chap):
    m = datetime.date(n, t, g); x = f"<b>Tết {n}</b>" if n in (2027, 2033) else f"Tết {n}"
    return f"<tr><td>{x}</td><td>{chap} ngày</td><td>{ngay(m - datetime.timedelta(1))}</td><td>{ngay(m)}</td><td>{'Có' if chap == 30 else 'Không'}</td></tr>"
bai = b("tet-2027-khong-co-ngay-30", "Tết 2027 không có ngày 30", "Tết 2027 không có ngày 30, giao thừa ngày nào?",
  "Tết 2027 không có ngày 30, giao thừa là hôm nào?",
  "Tết 2027 không có ngày 30: tháng Chạp chỉ 29 ngày, giao thừa là tối thứ Sáu 5/2/2027. Xem vì sao, năm nào có lại 30 Tết và việc cần làm sớm.",
  "Tết 2027 không có ngày 30 Tết. Tháng Chạp năm Bính Ngọ chỉ có 29 ngày, nên giao thừa là tối thứ Sáu 5/2/2027 (29 tháng Chạp), hôm sau thứ Bảy 6/2/2027 là mùng Một Tết Đinh Mùi. Lần tới có lại ngày 30 là Tết 2033.",
  "Bảng đỏ ghi giao thừa thứ Sáu 5/2/2027 cạnh dê Bông quàng khăn đỏ, hình trong clip của Buổi Trưa Hè",
  f"""[[video]]
<h2>Giao thừa Tết 2027 là ngày nào?</h2>
<p>Giao thừa Tết Đinh Mùi là đêm <b>thứ Sáu 5/2/2027</b>, rạng sáng <b>thứ Bảy 6/2/2027</b>. Theo lịch âm, đó là đêm 29 tháng Chạp. Xé tờ lịch 29 xong, tờ kế tiếp là mùng Một luôn.</p>
<img class="anh-rong" src="/images/tet/to-lich-29-thang-chap.jpg" alt="Đậu Xanh đội nón lá xé tờ lịch 29 tháng Chạp, ngày cuối cùng trước mùng Một Tết 2027" width="1200" height="562" loading="lazy">
<h2>Vì sao Tết 2027 không có ngày 30?</h2>
<p>Mỗi tháng âm lịch bắt đầu từ ngày trăng non. Từ trăng non này tới trăng non kế tiếp dài khoảng 29,5 ngày. Lịch không ghi được nửa ngày, nên có tháng 29 ngày, gọi là tháng thiếu, và có tháng 30 ngày, gọi là tháng đủ.</p>
<p>Tháng Chạp năm Bính Ngọ rơi vào tháng thiếu. Đây là chuyện tính lịch bình thường, không phải điềm xui.</p>
<h2>Năm nào có lại 30 Tết?</h2>
<p>Từ Tết 2025 đến Tết 2032, tám cái Tết liền tháng Chạp đều thiếu. Ngày 30 Tết trở lại vào <b>Tết 2033</b>.</p>
<table class="xuong"><thead><tr><th>Năm</th><th>Tháng Chạp</th><th>Ngày giao thừa</th><th>Mùng Một</th><th>Có 30 Tết?</th></tr></thead><tbody>
{"".join(hang(*x) for x in NAM)}</tbody></table>
<p>Bảng do Buổi Trưa Hè tính theo âm lịch Việt Nam, giờ Hà Nội.</p>
<h2>Không có ngày 30 thì việc gì phải làm sớm hơn?</h2>
<p>Ai quen dồn việc vào “ba mươi Tết” thì năm nay bớt đi một ngày. Bạn dời theo bảng này:</p>
<table class="xuong"><thead><tr><th>Ngày</th><th>Âm lịch</th><th>Việc nên xong</th></tr></thead><tbody>
<tr><td>Thứ Bảy 30/1</td><td>23 tháng Chạp</td><td>Cúng ông Công, ông Táo. Gửi xong thiệp và quà cho người ở xa</td></tr>
<tr><td>Chủ Nhật 31/1</td><td>24 tháng Chạp</td><td>Dọn nhà, giặt rèm, lau bàn thờ</td></tr>
<tr><td>Thứ Ba 2/2</td><td>26 tháng Chạp</td><td>Mua đồ khô, bánh mứt, bao lì xì</td></tr>
<tr><td>Thứ Tư 3/2</td><td>27 tháng Chạp</td><td>Gói và nấu bánh tét, bánh chưng</td></tr>
<tr><td>Thứ Năm 4/2</td><td>28 tháng Chạp</td><td>Mua bông, trái cây, đồ tươi</td></tr>
<tr><td><b>Thứ Sáu 5/2</b></td><td><b>29 tháng Chạp</b></td><td>Cúng tất niên, nấu mâm giao thừa</td></tr></tbody></table>
<p>Cần danh sách kỹ hơn, bạn xem <a href="/bai-viet/chuan-bi-tet-can-lam-gi/">chuẩn bị Tết cần làm gì theo từng ngày</a>.</p>
<h2>Cúng tất niên, giỗ ngày 30 thì làm hôm nào?</h2>
{ds("<b>Cúng tất niên:</b> làm trong ngày 29 tháng Chạp, tức thứ Sáu 5/2/2027. Nhà bận thì cúng sớm hơn vài ngày cũng được.", '<b>Cúng giao thừa:</b> đêm 5/2/2027. Văn khấn và mâm cúng có ở bài <a href="/bai-viet/bai-cung-giao-thua-2027/">bài cúng giao thừa 2027</a>.', "<b>Giỗ đúng ngày 30 tháng Chạp:</b> năm thiếu, nhiều nhà cúng vào ngày 29. Bạn hỏi thêm người lớn trong nhà để làm theo nếp của gia đình.")}
<h2>Thiệp Tết nên viết từ khi nào?</h2>
<p>Viết từ bây giờ là vừa. Gần Tết ai cũng bận, tấm thiệp hay bị để lại sau cùng rồi quên luôn. Mỗi tối viết một tấm, một tuần là đủ cho cả nhà.</p>
{ds("Bà ơi, năm nay không có ba mươi, nên con về sớm một ngày.", "Tháng Chạp thiếu một ngày, còn thương mẹ thì con không thiếu.", "Gửi đứa hay để nước tới chân mới nhảy: giao thừa là thứ Sáu 5/2 nha!", "Tết này ngắn hơn một ngày, tụi mình gặp nhau sớm hơn một bữa.")}
<p>Bốn câu trên do Buổi Trưa Hè tự viết, bạn chép thoải mái. Cần thêm thì xem <a href="/bai-viet/loi-chuc-tet-2027/">40 lời chúc Tết 2027</a>, hoặc {THIEP} rồi gửi qua Zalo.</p>
<p>Muốn có sẵn đồ để viết, shop có [[sp:{THE}|thẻ lời chúc may mắn]] giá <b>[[gia:{THE}]]</b> và [[sp:{BAO}|bao thư trắng A6]] giá <b>[[gia:{BAO}]]</b> trên Shopee, giá ghi nhận ngày [[ngay]]. Chưa biết chọn mẫu nào, bạn nhắn shop một câu: “Shop ơi, mình tặng bà ngoại, nên viết gì?”. Shop gợi ý mẫu và câu viết cho bạn.</p>
<p><a class="btn" href="{NHAN_TIN}" target="_blank" rel="noopener">Nhắn shop chọn thiệp Tết</a></p>""",
  [("Tết 2027 có ngày 30 không?", "Không. Tháng Chạp năm Bính Ngọ chỉ có 29 ngày, nên hết ngày 29 là tới mùng Một Tết Đinh Mùi."),
   ("Đêm giao thừa 2027 là thứ mấy?", "Là tối thứ Sáu 5/2/2027. Mùng Một Tết là thứ Bảy 6/2/2027."),
   ("Tại sao có năm không có 30 Tết?", "Tháng âm lịch tính theo mặt trăng, dài khoảng 29,5 ngày, nên có tháng 29 ngày và tháng 30 ngày. Năm nào tháng Chạp có 29 ngày thì năm đó không có 30 Tết."),
   ("Bao giờ mới có lại 30 Tết?", "Tết 2033. Khi đó 30 tháng Chạp là Chủ Nhật 30/1/2033, mùng Một là thứ Hai 31/1/2033."),
   ("Không có ngày 30 Tết có phải điềm xấu không?", "Không. Đó là cách chia ngày của âm lịch. Từ 2025 đến 2032 năm nào tháng Chạp cũng 29 ngày."),
   ("Giỗ ngày 30 tháng Chạp thì cúng ngày nào?", "Năm tháng Chạp thiếu, nhiều nhà cúng vào ngày 29 tháng Chạp. Bạn nên theo nếp của gia đình mình.")])
bai.update(ngay="2026-12-31", tk=["Tết 2027 không có ngày 30", "Tết 2027 có 30 Tết không", "giao thừa 2027 là ngày nào", "đêm giao thừa 2027", "vì sao không có 30 Tết", "tháng Chạp thiếu", "năm nào có 30 Tết", "29 Tết 2027 là ngày nào"],
  video=dict(tep="tet-khong-co-ngay-30", ngang=True, dau="Xem clip 29 giây: ngày 30 đi đâu rồi?", ten="Tết 2027 không có ngày 30, giao thừa là hôm nào?", mo="Clip 29 giây: Đậu Xanh xé tờ lịch 29 tháng Chạp, bên dưới là mùng Một luôn. Tháng Chạp thiếu nên giao thừa là tối thứ Sáu 5/2/2027.", ngay="2026-12-31T18:30:00+07:00", dai="PT29S"))
BAI_NGAY_30 = [bai]
