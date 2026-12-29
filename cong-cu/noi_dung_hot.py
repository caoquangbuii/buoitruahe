"""Ba bài theo chủ đề hot đầu năm 2027: vision board, bốc thăm, thư gửi bản thân (kế hoạch: ../../KE-HOACH-3-BAI-HOT-TREND.md).
Bài chỉ lên web khi tới ngày đăng (biến `ngay`); chạy tao_trang.py đúng ngày là bài tự có. Xem thử trước: đặt XEM_HET=1. Hình: ../../anh-bai-hot/ve.py."""
import datetime, json, os
THE, BMN, BT, DL, KH = "58023336755", "51173408055", "52423270379", "49973297873", "51923217267"
A = "images/hot/"
RA = lambda ngay: bool(os.environ.get("XEM_HET")) or datetime.date.today().isoformat() >= ngay
NG = {"vision-board-2027": "2026-12-29", "boc-tham-dau-nam": "2026-12-31", "thu-gui-ban-than-1-nam-sau": "2027-01-01"}
NOI = lambda slug, chu: f'<a href="/bai-viet/{slug}/">{chu}</a>' if RA(NG[slug]) else chu
HINH = lambda t, alt, w, h: f'<img class="anh-rong" src="/{A}{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
UL = lambda ds: "<ul>" + "".join(f"<li>{x}</li>" for x in ds) + "</ul>"
OL = lambda ds: "<ol>" + "".join(f"<li>{x}</li>" for x in ds) + "</ol>"
MUC = lambda ds: "".join(f"<h3>{t}</h3><p>{m}</p>{UL(c)}" for t, m, c in ds)
def anh(slug, alt): return dict(slug=slug, chum="thu-postcard", ngay=NG[slug], nho=f"{A}{slug}-nho.jpg", anh=(f"{A}{slug}.jpg", alt, 1200, 630))

# ---------- 1. Vision board ----------
CAU_VB = [
 ("Học hành", "Viết việc mình làm được, đừng chỉ viết điểm số.", ["Học 30 phút trước khi mở điện thoại.", "Hỏi khi không hiểu, hỏi liền.", "Mỗi tuần xong một chương.", "Đi ngủ trước mười một giờ.", "Thi xong là được đi chơi."]),
 ("Sức khỏe", "Chọn việc nhỏ tới mức không có cớ để bỏ.", ["Đi bộ mỗi chiều.", "Ăn sáng đủ bảy ngày.", "Uống nước trước, trà sữa sau.", "Cuối tuần ngủ bù, không thức bù.", "Tập năm phút cũng tính."]),
 ("Tiền bạc", "Ghi con số thật và ngày thật.", ["Để dành trước, tiêu sau.", "Mỗi ngày bỏ ống mười nghìn.", "Đợi ba ngày rồi mới mua.", "Ghi lại mọi khoản chi.", "Có một quỹ phòng khi hư xe."]),
 ("Người thương", "Mục này hay bị quên nhất.", ["Gọi về nhà mỗi tối Chủ nhật.", "Mỗi tháng một buổi với bạn thân.", "Viết một tấm thiệp, không cần dịp.", "Ăn cơm không cầm điện thoại.", "Nói cảm ơn khi còn kịp."]),
 ("Sở thích", "Để năm mới không chỉ có việc phải làm.", ["Đọc mười hai cuốn sách.", "Vẽ dở cũng vẽ.", "Học một bài hát trọn vẹn.", "Đi một nơi chưa từng đi.", "Trồng một cái cây và nhớ tưới."]),
 ("Bình yên", "Hợp để dán ở giữa bảng.", ["Chậm mà không dừng.", "Không so mình với người trên mạng.", "Được phép nghỉ.", "Bớt một việc, thêm một buổi chiều.", "Đủ là vui."]),
]
assert len({c for x in CAU_VB for c in x[2]}) == 30
bai_vb = dict(**anh("vision-board-2027", "Vision board 2027 làm bằng giấy: bảng dán thiệp, hình cắt và các câu mục tiêu viết tay"), img=DL, nut="Vision board 2027",
  tt="Vision board 2027 là gì? Cách làm bằng giấy tại nhà",
  title="Vision board 2027 là gì? Cách làm bảng tầm nhìn bằng giấy trong một buổi",
  desc="Vision board là bảng dán hình và câu chữ về điều bạn muốn trong năm. Cách làm vision board 2027 bằng giấy trong 6 bước, 30 câu ngắn để dán và lỗi hay gặp.",
  lead="Vision board, hay bảng tầm nhìn, là một tấm bảng dán hình ảnh và câu chữ về những điều bạn muốn làm trong năm, đặt ở chỗ dễ thấy để nhắc mình mỗi ngày. Bạn không cần phần mềm: một tấm bìa, kéo, hồ dán, vài tờ báo cũ và khoảng một buổi chiều là đủ. Dưới đây là 6 bước làm vision board 2027 bằng giấy và 30 câu ngắn để dán.",
  tk=["vision board 2027", "vision board là gì", "cách làm vision board", "bảng tầm nhìn", "vision board bằng giấy", "vision board handmade", "mục tiêu năm mới 2027", "câu nói dán vision board"],
  than=f"""<h2>Vision board dùng để làm gì?</h2>
<p>Tấm bảng không tự biến điều ước thành thật. Nó giúp bạn làm hai việc: <b>chọn điều quan trọng</b> khi ngồi cắt dán, và <b>nhớ lại điều đó</b> mỗi lần đi ngang qua. Phần còn lại vẫn là những việc nhỏ bạn làm hằng ngày.</p>
<p>Vì vậy một tấm vision board hữu ích nên có đủ hai loại hình:</p>
<table class="xuong"><thead><tr><th>Điều bạn muốn</th><th>Hình kết quả</th><th>Hình việc cần làm</th></tr></thead><tbody>
<tr><td><b>Đậu trường mình thích</b></td><td>Cổng trường, áo đồng phục</td><td>Bàn học, đồng hồ báo thức</td></tr>
<tr><td><b>Khỏe hơn</b></td><td>Buổi leo núi với bạn</td><td>Đôi giày cạnh cửa</td></tr>
<tr><td><b>Có tiền đi du lịch</b></td><td>Bãi biển, vé xe</td><td>Con heo đất, sổ chi tiêu</td></tr>
<tr><td><b>Gần gia đình hơn</b></td><td>Bữa cơm đông đủ</td><td>Chiếc điện thoại gọi về nhà</td></tr></tbody></table>
<h2>Cần chuẩn bị gì?</h2>
{UL(["<b>Tấm nền:</b> một mặt thùng giấy, bìa cứng cỡ A3 hoặc A4, hay tấm bảng ghim.", "<b>Hình:</b> báo và tạp chí cũ, tờ rơi, vé xe, vé xem phim, bao bì đẹp, thiệp cũ, ảnh in.", "<b>Dụng cụ:</b> kéo, hồ khô, băng keo giấy, bút lông.", "<b>Chữ:</b> vài mẩu giấy màu để viết câu ngắn."])}
<p>Hỏi người lớn trước khi cắt sách báo, ảnh gia đình. Em nhỏ nên dùng kéo đầu tròn.</p>
<h2>Cách làm vision board 2027 bằng giấy trong 6 bước</h2>
{HINH("bang-vi-du", "Ví dụ vision board bằng giấy: ba mục tiêu ở giữa, xung quanh là thiệp, vé, hình cắt và câu ngắn", 1000, 760)}
{OL(["<b>Chọn đúng ba điều.</b> Viết ra hết những gì bạn muốn, rồi khoanh ba điều quan trọng nhất. Bảng có mười mục tiêu thường không ai nhìn kỹ mục nào.",
"<b>Hỏi “để làm gì?”</b> với từng điều. Câu trả lời giúp bạn tìm đúng hình. “Muốn điểm cao” và “muốn mẹ bớt lo” cần hai tấm hình khác nhau.",
"<b>Cắt hình.</b> Mỗi điều một hình kết quả và một hình việc cần làm, như bảng ở trên.",
"<b>Viết câu ngắn.</b> Dưới mười chữ, viết như đang nói với chính mình.",
"<b>Xếp thử rồi mới dán.</b> Đặt ba điều chính ở giữa, hình nhỏ ở quanh. Chừa một góc trống cho điều bất ngờ trong năm.",
"<b>Treo ở chỗ ngày nào bạn cũng đi qua:</b> cạnh gương, trên bàn học, sau cánh cửa phòng. Ghi ngày làm ở góc bảng."])}
<h2>30 câu ngắn để dán lên vision board</h2>
<p>Các câu do Buổi Trưa Hè tự viết. Chọn vài câu đúng với bạn, sửa lại cho giống cách bạn nói.</p>
{MUC(CAU_VB)}
<h2>Làm vision board cùng bạn thân</h2>
<p>Hẹn hai, ba người, mỗi người mang theo báo cũ và một tấm bìa. Ba trò nhỏ cho buổi làm chung:</p>
{UL(["<b>Đổi hình:</b> mỗi người cắt năm hình rồi trao cho người khác chọn.", "<b>Tặng một câu:</b> viết cho người ngồi bên một câu để dán lên bảng của họ.", f"<b>Mở màn bằng lá thăm:</b> {NOI('boc-tham-dau-nam', 'bốc thăm đầu năm')} để lấy một việc vui làm trước."])}
<p>Bảng có chuyện riêng thì để trong phòng, đừng chụp đăng mạng nếu có địa chỉ, tên trường hoặc số tài khoản.</p>
<h2>Năm lỗi hay gặp</h2>
{UL(["<b>Dán quá nhiều.</b> Rối mắt thì sau một tuần bạn sẽ không nhìn nữa.", "<b>Chỉ có hình kết quả.</b> Thiếu hình việc cần làm nên không biết bắt đầu từ đâu.", "<b>Chép mục tiêu của người khác.</b> Đẹp trên mạng nhưng không phải của bạn.", "<b>Cất vào tủ.</b> Bảng phải ở chỗ dễ thấy.", "<b>Không sửa.</b> Cứ ba tháng xem lại một lần, điều nào hết hợp thì dán đè lên."])}
<h2>Món giấy có sẵn chữ để dán lên bảng</h2>
{UL([f"<b>[[sp:{DL}|Thiệp động lực]]:</b> bốn mẫu in sẵn câu tiếng Việt, hợp làm hình chính giữa bảng, giá <b>[[gia:{DL}]]</b>.", f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]:</b> thẻ nhỏ, dán bằng băng keo giấy để gỡ ra được, giá <b>[[gia:{THE}]]</b>.", '<b>Thiệp cũ của bạn:</b> tấm thiệp ai đó từng viết cho bạn là hình đẹp nhất trên bảng.'])}
<p>Giá trên Shopee ghi nhận ngày [[ngay]].</p>
<p><a class="btn" href="/san-pham/thiep-dong-luc/">Xem thiệp động lực</a></p>
<p>Làm xong bảng, bạn có thể {NOI("thu-gui-ban-than-1-nam-sau", "viết một lá thư gửi bản thân 1 năm sau")} và kẹp vào mặt sau.</p>""",
  faq=[("Vision board là gì?", "Vision board, còn gọi là bảng tầm nhìn, là tấm bảng dán hình ảnh và câu chữ về điều bạn muốn trong một khoảng thời gian, thường là một năm. Bảng đặt ở chỗ dễ thấy để nhắc bạn mỗi ngày."),
   ("Vision board 2027 nên có mấy mục tiêu?", "Khoảng ba. Ít mục tiêu thì dễ nhớ và dễ làm. Mỗi mục tiêu nên có một hình kết quả và một hình việc cần làm."),
   ("Nên làm vision board khi nào?", "Lúc nào cũng được. Nhiều người làm quanh Tết Dương lịch hoặc Tết Nguyên đán, vì đó là lúc hay nghĩ về năm mới. Tết Nguyên đán 2027 rơi vào ngày 6/2/2027."),
   ("Không có tạp chí cũ thì lấy hình ở đâu?", "Bạn dùng tờ rơi, vé xe, bao bì, thiệp cũ, ảnh in hoặc tự vẽ. Hình vẽ nguệch ngoạc vẫn được, miễn bạn hiểu nó là gì."),
   ("Làm vision board bằng giấy hay điện thoại tốt hơn?", "Bản trên điện thoại nhanh và dễ sửa. Bản giấy nằm sẵn trên tường nên không cần mở ra mới thấy. Bạn có thể làm bản giấy rồi chụp lại làm hình nền.")])

# ---------- 2. Bốc thăm đầu năm ----------
THAM = [
 ("Lá thăm đi học", "Hợp với lớp học, nhóm bạn cùng bàn.", ["Hôm nay được khen bạn cùng bàn một câu thật lòng.", "Năm nay bút của bạn sẽ không bị mượn mất.", "Hỏi thầy cô một câu bạn thắc mắc từ lâu.", "Bạn sẽ thuộc bài đúng phần được hỏi. Với điều kiện có học.", "Dọn cặp ngay hôm nay, sẽ tìm thấy món tưởng đã mất.", "Chỉ cho một bạn cách làm bài bạn giỏi nhất.", "Năm nay bớt nói “lát nữa làm”.", "Tối nay ngủ sớm ba mươi phút."]),
 ("Lá thăm bạn bè", "Bốc lúc tụ tập, trà sữa, họp lớp.", ["Gửi một tấm hình cũ cho người trong hình.", "Người ngồi bên phải nợ bạn một cái ôm.", "Kể một chuyện xấu hổ, cả nhóm hứa không nhắc lại.", "Hôm nay bạn được chọn quán.", "Nói một điều bạn quý ở từng người ngồi đây.", "Rủ một người lâu rồi không gặp đi ăn.", "Bạn được miễn trả lời tin nhắn trễ một lần.", "Hát một câu, chỉ một câu thôi."]),
 ("Lá thăm gia đình", "Bốc sau bữa cơm, ông bà và em nhỏ chơi chung được.", ["Hôm nay bạn được miễn rửa chén.", "Rót nước mời ông bà, ba mẹ.", "Kể một chuyện hồi nhỏ của ba hoặc mẹ. Không biết thì hỏi.", "Cả nhà chụp một tấm hình, bạn đứng giữa.", "Bạn chọn món cho bữa cơm ngày mai.", "Gọi điện cho một người thân ở xa.", "Tặng mỗi người trong nhà một lời khen.", "Tưới cây giùm nhà một tuần."]),
 ("Lá thăm lời chúc", "Nhẹ nhàng, ai bốc cũng vui.", ["Năm nay bạn đi đâu cũng gặp đèn xanh.", "Tiền đi đâu rồi cũng nhớ đường về với bạn.", "Bạn sẽ có một buổi trưa ngủ thật ngon.", "Điều bạn lo nhất sẽ nhỏ hơn bạn nghĩ.", "Sắp có người nhắc tới bạn với giọng rất thương.", "Năm nay bạn cười nhiều hơn năm ngoái.", "Một việc bỏ dở sẽ được làm xong.", "Bạn vẫn ổn, và sẽ ổn hơn."]),
 ("Lá thăm thử thách nhỏ", "Dành cho người thích có việc để làm.", ["Bảy ngày tới, mỗi ngày đi bộ mười phút.", "Viết một tấm thiệp và trao tận tay.", "Một ngày không than vãn. Lỡ than thì làm lại.", "Đọc mười trang sách trước khi ngủ.", "Bỏ ống heo số tiền của một ly trà sữa.", "Học nấu một món và nấu cho cả nhà.", "Xóa một trăm tấm hình không dùng trong điện thoại.", "Viết ba điều vui của ngày hôm nay."]),
]
HET = [c for x in THAM for c in x[2]]
assert len(HET) == 40 == len(set(HET))
BOC = f"""<div style="background:#fff3d6;border:3px dashed #e8572a;border-radius:24px;padding:28px 20px;text-align:center;margin:18px 0">
<p id="la-tham" aria-live="polite" style="font-size:1.4em;font-weight:700;line-height:1.35;min-height:4.1em;display:flex;align-items:center;justify-content:center;margin:0 0 14px">Nghĩ tới năm mới, rồi bấm nút.</p>
<button class="btn" type="button" id="boc">Bốc một lá thăm</button></div>
<script>(()=>{{const D={json.dumps(HET, ensure_ascii=False)},p=document.getElementById("la-tham"),b=document.getElementById("boc");let T=[];b.onclick=()=>{{if(!T.length)T=D.map((_,i)=>i).sort(()=>Math.random()-.5);p.textContent=D[T.pop()];b.textContent="Bốc lá khác"}}}})()</script>
<noscript><p>Máy của bạn đang tắt JavaScript. Bạn nhắm mắt chỉ một câu trong danh sách bên dưới cũng được.</p></noscript>"""
bai_bo = dict(**anh("boc-tham-dau-nam", "Lọ thủy tinh đựng các lá thăm giấy cuộn tròn cho trò bốc thăm may mắn đầu năm"), img=THE, nut="Bốc thăm đầu năm",
  tt="Bốc thăm may mắn đầu năm: 40 câu vui, bốc thử",
  title="Bốc thăm may mắn đầu năm: 40 câu vui cho lớp học, bạn bè, gia đình",
  desc="Bốc thăm may mắn đầu năm 2027 ngay trên web, kèm 40 câu vui cho lớp học, bạn bè, gia đình. Có cách làm lọ thăm bằng giấy, luật chơi và bốc thăm lì xì.",
  lead="Bốc thăm đầu năm là trò viết sẵn lời chúc hoặc việc vui lên các mẩu giấy, cuộn lại, bỏ vào lọ rồi mỗi người bốc một lá. Bạn bấm nút bên dưới để bốc thử ngay, hoặc chép 40 câu có sẵn để làm lọ thăm cho lớp, cho nhà. Đây là trò chơi cho vui, không phải bói toán.",
  tk=["bốc thăm đầu năm", "bốc thăm may mắn đầu năm", "bốc thăm lì xì đầu năm", "bốc thăm vui", "câu bốc thăm vui cho lớp", "trò chơi bốc thăm ngày Tết", "bốc thăm 2027", "làm lọ bốc thăm"],
  than=f"""<h2>Bốc thử một lá thăm cho năm 2027</h2>
{BOC}
<p>Mỗi lá chỉ hiện một lần cho tới khi hết 40 lá. Trúng lá nào thì chụp lại, gửi cho bạn mình bốc tiếp.</p>
<h2>40 câu bốc thăm vui để chép</h2>
<p>Các câu do Buổi Trưa Hè tự viết. Bạn đổi cho hợp nhóm của mình, nhất là khi có em nhỏ và người lớn tuổi.</p>
{MUC(THAM)}
<h2>Cách làm lọ bốc thăm bằng giấy</h2>
{HINH("cach-lam-lo-tham", "Bốn bước làm lọ bốc thăm: cắt giấy, viết câu, cuộn lại, bỏ vào lọ", 1000, 560)}
{OL(["<b>Cắt giấy</b> thành dải khoảng 3 x 12 cm. Giấy mỏng dễ cuộn hơn giấy bìa.", "<b>Viết mỗi dải một câu.</b> Dùng cùng một màu bút để không ai nhận ra lá của mình.", "<b>Cuộn tròn</b> quanh thân bút chì, cột chỉ hoặc dán một chấm băng keo giấy.", "<b>Bỏ vào lọ,</b> hộp bánh hoặc bao thư. Lắc đều trước khi bốc."])}
<p>Làm dư vài lá. Nhóm mười người thì chuẩn bị khoảng mười lăm lá để người bốc cuối vẫn được chọn.</p>
<h2>Luật chơi đơn giản</h2>
{UL(["Mỗi người bốc một lần, đọc to cho cả nhóm nghe.", "Không thích lá của mình thì được đổi đúng một lần.", "Lá có việc cần làm thì làm trong ngày hôm đó.", "Không ép ai kể chuyện riêng hoặc làm điều họ ngại.", "Chơi cho vui, không ăn tiền."])}
<h2>Bốc thăm lì xì đầu năm chơi thế nào?</h2>
<p>Thay lá thăm bằng bao lì xì, mỗi bao có một món nhỏ như nhau về giá trị: một tờ tiền lẻ mới, một viên kẹo, một câu chúc hoặc một phiếu “miễn rửa chén”. Người lớn chuẩn bị, em nhỏ bốc. Không thu tiền để được bốc, và nên để mọi bao đều có quà cho không ai buồn.</p>
<p>Muốn thêm trò cho cả nhà, xem <a href="/bai-viet/tro-choi-ngay-tet/">các trò chơi ngày Tết</a> và <a href="/bai-viet/li-xi-ngay-tet/">cách lì xì ngày Tết</a>.</p>
<h2>Dùng thẻ lời chúc thay lá thăm</h2>
{UL([f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]:</b> úp mặt thẻ xuống cho mọi người bốc, ai bốc được thì giữ luôn làm quà, giá <b>[[gia:{THE}]]</b> trên Shopee.", '<b><a href="/bai-viet/the-loi-chuc-de-thuong/">Cách dùng thẻ lời chúc</a>:</b> kẹp vào ví, sách hoặc bao lì xì.', f"<b>{NOI('vision-board-2027', 'Vision board 2027')}:</b> trúng lá nào hợp ý thì dán luôn lên bảng."])}
<p>Giá ghi nhận ngày [[ngay]].</p>
<p><a class="btn" href="/san-pham/the-loi-chuc-may-man/">Xem thẻ lời chúc</a></p>""",
  faq=[("Bốc thăm đầu năm có phải bói toán không?", "Không. Các câu ở đây là lời chúc và việc vui do shop viết, bốc trúng câu nào là ngẫu nhiên. Bạn đừng dùng để quyết định chuyện quan trọng."),
   ("Bốc thăm đầu năm cho lớp học nên viết gì?", "Viết lời khen, lời chúc và việc nhỏ dễ làm, ví dụ “khen bạn cùng bàn một câu thật lòng”. Tránh câu chê ngoại hình, điểm số hoặc hoàn cảnh của bạn khác."),
   ("Cần bao nhiêu lá thăm?", "Bằng số người cộng thêm một nửa. Nhóm mười người thì khoảng mười lăm lá."),
   ("Bốc thăm lì xì nên bỏ gì vào bao?", "Món nhỏ, giá trị ngang nhau: tiền lẻ mới, kẹo, lời chúc viết tay hoặc phiếu miễn một việc nhà."),
   ("Bốc thăm online ở trang này có mất tiền không?", "Không. Bạn bấm bao nhiêu lần cũng được, không cần đăng ký hay nhập thông tin gì.")])

# ---------- 3. Thư gửi bản thân ----------
MAU = lambda t, m, dong: f"<h3>{t}</h3><p>{m}</p><blockquote>{'<br>'.join(dong)}</blockquote>"
HOI = [
 ("Về hôm nay", "Phần này sau một năm đọc lại sẽ vui nhất, vì toàn chi tiết nhỏ bạn đã quên.", ["Hôm nay trời thế nào, bạn đang ngồi ở đâu?", "Bạn nghe đi nghe lại bài hát nào?", "Món bạn ăn nhiều nhất tháng này là gì?", "Ai là người bạn nhắn tin nhiều nhất?", "Một ngày bình thường của bạn diễn ra ra sao?"]),
 ("Về năm vừa qua", "Viết thật, không cần viết hay.", ["Chuyện vui nhất năm qua là gì?", "Bạn đã vượt qua chuyện khó nào?", "Ai đã giúp bạn mà bạn chưa kịp cảm ơn?", "Bạn đổi ý về điều gì?", "Điều gì bạn muốn để lại, không mang theo nữa?"]),
 ("Về điều đang lo", "Viết ra giấy thường thấy nhẹ hơn.", ["Bạn đang lo nhất chuyện gì?", "Nếu chuyện đó không như ý, bạn sẽ làm gì tiếp?", "Bạn mong ai đó nói với mình câu gì?", "Điều gì bạn đang giấu và mệt vì giấu?", "Một năm sau, bạn đoán chuyện này còn lớn không?"]),
 ("Hỏi mình của năm sau", "Để lại vài câu hỏi cho người mở thư trả lời.", ["Bạn còn chơi với những người này không?", "Bạn đã làm điều mình cứ hẹn hoài chưa?", "Bạn có đang ngủ đủ không?", "Bây giờ điều gì làm bạn cười?", "Bạn có tha thứ cho mình chuyện cũ chưa?"]),
]
assert len({c for x in HOI for c in x[2]}) == 20
bai_th = dict(**anh("thu-gui-ban-than-1-nam-sau", "Bao thư trắng A6 của Buổi Trưa Hè đựng lá thư gửi bản thân 1 năm sau"), img=BT, nut="Thư gửi bản thân",
  tt="Viết thư gửi bản thân 1 năm sau: 20 câu hỏi, 3 mẫu",
  title="Viết thư gửi bản thân 1 năm sau: 20 câu hỏi gợi ý và 3 mẫu thư",
  desc="Cách viết thư gửi bản thân 1 năm sau: 20 câu hỏi gợi ý, 3 mẫu thư cho học sinh, sinh viên, người mới đi làm, cách gấp thư, ghi ngày mở và cất giữ.",
  lead="Để viết thư gửi bản thân 1 năm sau, bạn làm bốn việc: kể mình của hôm nay đang thế nào, nói điều đang lo, để lại vài câu hỏi, rồi ghi ngày mở lên bao thư. Viết tay một trang là đủ, không cần văn hay. Dưới đây là 20 câu hỏi để bạn không bí ý và 3 mẫu thư để tham khảo.",
  tk=["thư gửi bản thân 1 năm sau", "viết thư gửi bản thân trong tương lai", "thư gửi bản thân", "viết thư cho tương lai", "mẫu thư gửi bản thân", "thư gửi bản thân 10 năm sau", "viết thư đầu năm mới", "bao thư A6"],
  than=f"""<h2>Bố cục một lá thư gửi bản thân</h2>
<table class="xuong"><thead><tr><th>Phần</th><th>Viết gì</th><th>Ví dụ</th></tr></thead><tbody>
<tr><td><b>1. Ngày viết</b></td><td>Ngày hôm nay và ngày sẽ mở</td><td>Viết 1/1/2027, mở 1/1/2028</td></tr>
<tr><td><b>2. Lời chào</b></td><td>Gọi mình bằng tên thân mật</td><td>Chào Bi của năm sau,</td></tr>
<tr><td><b>3. Hôm nay</b></td><td>Hai, ba chi tiết nhỏ</td><td>Mình đang ngồi ở ban công, muỗi nhiều lắm.</td></tr>
<tr><td><b>4. Điều đang nghĩ</b></td><td>Chuyện vui, chuyện lo</td><td>Mình sợ kỳ thi tháng sáu.</td></tr>
<tr><td><b>5. Câu hỏi</b></td><td>Một tới ba câu cho năm sau</td><td>Cậu còn vẽ không?</td></tr>
<tr><td><b>6. Lời kết</b></td><td>Một câu tử tế với chính mình</td><td>Dù sao thì mình vẫn thương cậu.</td></tr></tbody></table>
<h2>20 câu hỏi gợi ý để viết</h2>
<p>Không cần trả lời hết. Chọn năm câu, mỗi câu viết hai dòng là đầy một trang.</p>
{MUC(HOI)}
<h2>3 mẫu thư gửi bản thân 1 năm sau</h2>
<p>Thư mẫu do shop viết, nhân vật không có thật. Bạn lấy bố cục, còn chi tiết hãy dùng chuyện của mình.</p>
{MAU("Mẫu cho học sinh", "Giọng vui, nhiều chi tiết ở lớp.", ["Chào Bi của lớp 10,", "Lúc viết thư này mình đang học lớp 9, ngồi bàn ba, cạnh cửa sổ có con chim hay đậu.", "Mình sợ thi tuyển sinh. Tối nào cũng nói học tới mười giờ mà chín rưỡi là gục.", "Cậu đậu trường nào rồi? Nếu không phải trường mình thích thì ở đó có gì vui không?", "Nhớ nhắn tin cho Na nha, hai đứa hứa rồi.", "Mình đã cố, cậu đừng trách mình.", "Bi, 1/1/2027"])}
{MAU("Mẫu cho sinh viên xa nhà", "Chậm hơn, nhắc tới gia đình.", ["Gửi mình của năm sau,", "Phòng trọ hôm nay có mùi mì gói. Tháng này mình ăn hơi nhiều.", "Năm qua mình học được cách tự khám bệnh, tự sửa vòi nước, và cách nói “con ổn” cho mẹ yên tâm.", "Năm sau cậu về nhà mấy lần? Nếu ít hơn ba lần thì đặt vé đi.", "Mong là lúc mở thư này cậu ngủ đủ giấc.", "Thương, mình của năm cũ"])}
{MAU("Mẫu cho người mới đi làm", "Ngắn, thẳng.", ["Chào Mít,", "Mình đi làm được bốn tháng, vẫn run mỗi lần gửi email cho cả phòng.", "Mình tính để dành được một khoản nhỏ. Cậu còn giữ không, hay mua gì rồi?", "Nếu công việc này không hợp, cậu được phép đi.", "Còn nếu cậu vẫn ở đó và thấy vui, chúc mừng tụi mình.", "Mít, ngày đầu năm"])}
<h2>Gấp thư, ghi ngày mở và cất ở đâu?</h2>
{HINH("gap-thu-bao-a6", "Tờ A4 gấp đôi hai lần thành cỡ A6 rồi cho vào bao thư A6, ngoài bao ghi Mở ngày 1/1/2028", 1000, 560)}
{OL(["<b>Gấp tờ A4 làm đôi hai lần.</b> Tờ giấy còn cỡ A6, khoảng 10,5 x 14,8 cm, bỏ vừa bao thư 16 x 11 cm.", "<b>Ghi ngoài bao:</b> tên bạn và ngày mở, ví dụ “Bi, mở ngày 1/1/2028”.", "<b>Dán kín</b> để khỏi mở sớm.", "<b>Cất ở chỗ bạn chắc chắn gặp lại:</b> hộp giấy tờ, trong cuốn sách yêu thích, sau tấm vision board.", "<b>Đặt lịch nhắc</b> trên điện thoại vào ngày mở thư, ghi luôn chỗ cất."])}
<p>Xem kỹ hơn cách gấp ở bài <a href="/bai-viet/bao-thu-a6-dung-giay-gi/">bao thư A6 đựng vừa giấy gì</a>. Thư có chuyện riêng thì cất chỗ kín, đừng ghi mật khẩu hay số tài khoản trong thư.</p>
<h2>Thêm ba kiểu thư hẹn ngày</h2>
{UL(["<b>Thư chung của nhóm bạn:</b> mỗi người viết vài dòng, bỏ chung một bao, hẹn ngày cùng mở.", "<b>Thư cha mẹ gửi con:</b> viết mỗi dịp sinh nhật, để dành tới khi con lớn.", "<b>Thư gửi bản thân 10 năm sau:</b> viết ít chuyện vặt hơn, thêm điều bạn tin và điều bạn không muốn đánh mất."])}
<p>Muốn viết cho người khác, xem <a href="/bai-viet/viet-thu-tay-cho-ban-than/">7 mẫu thư tay cho bạn thân</a>. Muốn đặt mục tiêu trước khi viết, xem {NOI("vision-board-2027", "cách làm vision board 2027 bằng giấy")}.</p>
<h2>Bao thư và giấy để viết</h2>
{UL([f"<b>[[sp:{BT}|Bao thư trắng A6 nắp xéo]]:</b> 16 x 11 cm, giấy 180gsm, giá <b>[[gia:{BT}]]</b> một cái trên Shopee.", f"<b>[[sp:{DL}|Thiệp động lực]]:</b> mặt sau có dòng kẻ, hợp khi bạn chỉ muốn viết vài dòng, giá <b>[[gia:{DL}]]</b>."])}
<p>Giá ghi nhận ngày [[ngay]].</p>
<p><a class="btn" href="/san-pham/bao-thu-trang-a6/">Xem bao thư A6</a></p>""",
  faq=[("Thư gửi bản thân 1 năm sau nên viết dài bao nhiêu?", "Một trang giấy là đủ. Nếu bí ý, chọn năm câu hỏi gợi ý và viết mỗi câu hai dòng."),
   ("Bắt đầu thư gửi bản thân thế nào?", "Gọi tên mình rồi tả ngay lúc đang viết: trời thế nào, bạn ngồi ở đâu, đang nghe gì. Chi tiết nhỏ giúp bạn viết tiếp dễ hơn."),
   ("Nên viết vào ngày nào?", "Ngày nào cũng được. Ngày đầu năm, sinh nhật, ngày khai giảng hoặc ngày nhận việc đều dễ nhớ để mở đúng hẹn."),
   ("Viết tay hay gõ máy?", "Cả hai đều được. Viết tay giữ lại nét chữ của bạn lúc này. Gõ máy dễ sửa, nhưng cần chắc rằng một năm sau bạn vẫn tìm ra tệp đó."),
   ("Lỡ mở thư sớm thì sao?", "Không sao. Đọc xong, viết thêm vài dòng bên dưới rồi hẹn lại ngày mở mới.")])
BAI_HOT = [b for b in (bai_vb, bai_bo, bai_th) if RA(b["ngay"])]
