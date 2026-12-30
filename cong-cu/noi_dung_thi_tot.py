"""Bài "Lời chúc thi tốt", chỉ lên web từ ngày 31/12/2026 (biến `ngay`, xem RA trong noi_dung_hot.py). Xem thử trước: đặt XEM_HET=1.
Hình: ../images/thi-tot/ (dựng từ ../../thiet-ke-the-de-bong/tam/thi-tot-*.html)."""
from noi_dung_hot import UL, OL, RA
THE, BMN = "58023336755", "51173408055"
A = "images/thi-tot/"
NHOM = [
 ("Lời chúc thi tốt ngắn gọn", "Gửi được ngay trước giờ vào phòng thi. Bạn ấy đọc trong ba giây là đủ.", [
  "Bình tĩnh, đọc kỹ, làm hết.",
  "Đề dễ, tay êm, đầu nhẹ nha.",
  "Biết tới đâu làm tới đó, vậy là giỏi.",
  "Học đâu nhớ đó, thi tới đâu đậu tới đó.",
  "Vô phòng cười một cái rồi làm.",
  "Câu nào cũng thấy quen nha!"]),
 ("Lời chúc thi tốt cho bạn", "Nhắc một chuyện hai đứa cùng trải qua, câu chúc sẽ ra giọng của bạn.", [
  "Mày thức tới khuya tao thấy hết. Giờ tới lượt cái đề phải nể mày.",
  "Chúc bạn gặp lại đúng bài tụi mình làm chung hôm bữa.",
  "Làm xong nhớ dò lại số báo danh, còn lại tui tin bạn.",
  "Thi xong đừng dò đáp án liền, đi ăn với tui trước đã.",
  "Bạn ôn đủ rồi. Hôm nay chỉ việc kể lại cho giấy nghe.",
  "Dù điểm mấy thì chiều nay tui vẫn chờ bạn ở cổng."]),
 ("Lời chúc thi tốt hài hước", "Hợp với đứa đang run. Cười một cái là bớt run.", [
  "Chúc mày khoanh bừa cũng trúng, mà trúng rồi thì đừng sửa.",
  "Chúc bạn trúng tủ, tủ to, tủ nhiều ngăn.",
  "Chúc đề thi dễ như câu “ăn gì cũng được”.",
  "Chúc bút không hết mực, bụng không kêu, bạn bàn trên không rung ghế.",
  "Kiến thức vô đầu rồi thì ở yên đó tới hết giờ nha.",
  "Chúc bạn làm bài nhanh tới mức có thời gian ngắm trần nhà."]),
 ("Lời chúc con thi tốt", "Trước giờ thi con cần thấy yên tâm. Nói về bữa cơm, giấc ngủ sẽ nhẹ hơn nói về điểm.", [
  "Con làm hết sức là ba mẹ vui rồi.",
  "Sáng nay con chỉ cần ăn no, làm chậm, đọc kỹ.",
  "Điểm là chuyện của tờ giấy, con là con của mẹ.",
  "Ba thấy con ngồi học mỗi tối. Ba tự hào từ lúc đó rồi.",
  "Gặp câu khó thì bỏ qua, làm câu khác, y như ba lái xe né ổ gà.",
  "Thi xong về nhà, mẹ nấu món con thích."]),
 ("Lời chúc em thi tốt", "Cho em trai, em gái hoặc học trò của bạn.", [
  "Chúc em thi tốt nhé. Anh chị từng run y như em, rồi cũng qua.",
  "Em nhớ ghi tên trước, giỏi tính sau.",
  "Cô tin em. Bài nào em cũng từng làm được trên lớp rồi.",
  "Làm từng câu một thôi, đừng nhìn cả tờ đề.",
  "Em cứ làm bài, chuyện đưa đón để anh lo."]),
 ("Lời chúc người yêu thi tốt", "Một câu dễ thương, một việc cụ thể bạn sẽ làm.", [
  "Em thi xong, anh ở cổng, có trà sữa.",
  "Anh cứ làm bài đi, phần lo lắng để em giữ giùm.",
  "Chúc người giỏi nhất của em gặp cái đề hiền nhất.",
  "Hôm nay nhớ công thức trước, nhớ em sau cũng được.",
  "Dù kết quả sao, tối nay mình vẫn đi ăn món em thích."]),
 ("Lời chúc cho kỳ thi lớn: chuyển cấp, tốt nghiệp, đại học", "Kỳ thi càng lớn, câu chúc càng nên nhẹ.", [
  "Mười hai năm đi học, bạn chuẩn bị lâu hơn bất cứ cái đề nào.",
  "Chúc bạn vô được ngôi trường bạn hay kể.",
  "Con đường này dài, hôm nay chỉ là một buổi sáng thôi.",
  "Chúc bạn bước ra khỏi phòng thi mà thấy nhẹ người.",
  "Thi xong là một mùa hè dài đang chờ bạn."]),
 ("Lời chúc thi tốt bằng tiếng Anh", "Ngắn, đúng ngữ pháp, kèm nghĩa để bạn chọn cho hợp.", [
  "Good luck on your exam! (Chúc bạn thi tốt!)",
  "You’ve got this. (Bạn làm được mà.)",
  "Stay calm and do your best. (Bình tĩnh và làm hết sức nhé.)",
  "I’m proud of you already. (Mình tự hào về bạn từ bây giờ rồi.)",
  "Fingers crossed for you! (Mình cầu may cho bạn nè!)"]),
]
SO = sum(len(x[2]) for x in NHOM)
assert SO == 44 and len({c for x in NHOM for c in x[2]}) == 44
MUC = "".join(f"<h3>{t}</h3><p>{m}</p>{UL(c)}" for t, m, c in NHOM)
bai = dict(slug="loi-chuc-thi-tot", chum="thu-postcard", ngay="2026-12-31", img=THE, nut="Lời chúc thi tốt",
  nho=A+"loi-chuc-thi-tot-nho.jpg", anh=(A+"loi-chuc-thi-tot.jpg", "Lời chúc thi tốt ngắn gọn cho bạn, cho con, cho người yêu, kèm thẻ chúc thi cử do Buổi Trưa Hè vẽ tay", 1200, 630),
  tt=f"{SO} lời chúc thi tốt cho bạn, cho con",
  title=f"{SO} lời chúc thi tốt ngắn gọn, hài hước cho bạn, cho con, người yêu",
  desc=f"{SO} lời chúc thi tốt ngắn gọn, hài hước, ý nghĩa cho bạn bè, con, em, người yêu, có câu tiếng Anh và thơ. Kèm cách viết thẻ chúc và câu nên tránh.",
  lead=f"Lời chúc thi tốt hay là câu làm người ta bớt run: ngắn, nhắc điều họ đã cố gắng và không đòi điểm cao. Ví dụ: “Bạn ôn đủ rồi. Hôm nay chỉ việc kể lại cho giấy nghe.” Dưới đây là {SO} câu chia theo người nhận, cộng 2 bài thơ ngắn, để bạn chép vào tin nhắn hoặc viết lên thẻ.",
  tk=["lời chúc thi tốt", "lời chúc thi tốt ngắn gọn", "lời chúc thi tốt cho bạn", "lời chúc con thi tốt", "lời chúc thi tốt hài hước", "lời chúc thi tốt cho người yêu", "chúc em thi tốt", "lời chúc thi tốt tiếng anh", "lời chúc thi tốt nghiệp", "thơ chúc thi tốt"],
  than=f"""<h2>Chọn nhanh: chúc ai thì nói câu nào?</h2>
<table class="xuong"><thead><tr><th>Người sắp thi</th><th>Câu nên gửi</th><th>Nên tránh</th></tr></thead><tbody>
<tr><td><b>Bạn thân</b></td><td>“Thi xong đừng dò đáp án liền, đi ăn với tui trước đã.”</td><td>“Mày mà rớt thì ai đậu”</td></tr>
<tr><td><b>Con</b></td><td>“Con làm hết sức là ba mẹ vui rồi.”</td><td>So với anh chị, bạn cùng lớp</td></tr>
<tr><td><b>Em, học trò</b></td><td>“Làm từng câu một thôi, đừng nhìn cả tờ đề.”</td><td>Dặn dò quá dài trước giờ thi</td></tr>
<tr><td><b>Người yêu</b></td><td>“Em thi xong, anh ở cổng, có trà sữa.”</td><td>Giận dỗi vì trả lời tin chậm</td></tr>
<tr><td><b>Người đang rất run</b></td><td>“Vô phòng cười một cái rồi làm.”</td><td>“Có gì đâu mà run”</td></tr></tbody></table>
<h2>{SO} lời chúc thi tốt theo người nhận</h2>
<p>Các câu do Buổi Trưa Hè tự viết. Bạn đổi xưng hô cho giống cách mình nói hằng ngày.</p>
{MUC}
<h2>Thơ chúc thi tốt ngắn, dễ nhớ</h2>
<h3>Gửi bạn</h3><blockquote>Đề ra đúng chỗ ôn rồi<br>Bút đi một mạch, xong ngồi vẽ hoa<br>Thi xong mình ghé quán quà<br>Điểm cao hay thấp cũng là bạn tui</blockquote>
<h3>Gửi con</h3><blockquote>Con thi con cứ thong dong<br>Câu nào chưa chắc khoanh vòng để sau<br>Làm xong đừng có vội đâu<br>Về nhà mẹ nấu canh rau con thèm</blockquote>
<h2>Cách viết một lời chúc thi tốt của riêng bạn</h2>
{OL(["<b>Nhắc điều họ đã làm.</b> “Tui thấy bạn học mỗi tối.”", "<b>Chúc một điều nhỏ, cụ thể.</b> “Chúc bạn đọc đề là hiểu liền.”", "<b>Hẹn một việc sau giờ thi.</b> “Trưa mình đi ăn bún.”"])}
<p>Ghép lại thành một tấm thẻ: “Tui thấy bạn học mỗi tối. Chúc bạn đọc đề là hiểu liền. Trưa mình đi ăn bún nha.”</p>
<h2>Nên gửi lời chúc lúc nào?</h2>
{UL(["<b>Tối hôm trước:</b> gửi sớm, để người thi còn ngủ.", "<b>Sáng ngày thi:</b> một câu ngắn, không hỏi “ôn tới đâu rồi”.", "<b>Sau khi thi:</b> hỏi “mệt không, ăn gì chưa” trước khi hỏi làm bài được không."])}
<h2>Viết lời chúc lên thẻ, bỏ vào hộp bút</h2>
<img class="anh-rong" src="/{A}the-chuc-thi-cu.jpg" alt="Thẻ chúc thi cử vẽ tay của Buổi Trưa Hè, mặt trước ghi Thi cử đỗ đạt, mặt sau là tờ bài làm điểm 10 ghi học trúng tủ, thi trúng đề, khoanh bừa cũng trúng" width="1050" height="824" loading="lazy">
<p>Tin nhắn hay bị trôi, còn tấm thẻ nhỏ thì nằm trong hộp bút, ví hay ốp điện thoại. Nhớ dặn người nhận cất thẻ vào cặp trước khi vào phòng thi, vì nhiều phòng thi không cho mang giấy có chữ.</p>
{UL([f"<b>[[sp:{THE}|Thẻ lời chúc may mắn]]:</b> có hình hoạt hình và câu chúc tiếng Việt sẵn, giá <b>[[gia:{THE}]]</b> trên Shopee.", f"<b>[[sp:{BMN}|Bookmark nhựa cứng]]:</b> có mẫu “Học đi đôi với hành”, hợp kẹp vào sách ôn, giá <b>[[gia:{BMN}]]</b>.", "<b><a href=\"/danh-muc/the-chuc-may-man-ve-tay/\">Thẻ “Thi cử đỗ đạt”</a> trong hình:</b> mẫu shop tự vẽ, bán theo hình thức đặt trước qua fanpage."])}
<p>Giá ghi nhận ngày [[ngay]]. Bạn ấy thi chưa tốt? Xem <a href="/bai-viet/loi-dong-vien-ban-be/">lời động viên bạn bè khi thi trượt</a>.</p>
<p><a class="btn" href="/bai-viet/the-loi-chuc-de-thuong/">Xem thêm mẫu thẻ lời chúc</a></p>""",
  faq=[("Lời chúc thi tốt ngắn gọn nhất là gì?", "“Bình tĩnh, đọc kỹ, làm hết.” Sáu chữ, nhắc đúng ba việc cần làm trong phòng thi."),
   ("Chúc con thi tốt thế nào để con không áp lực?", "Nói về sự cố gắng và chuyện sau giờ thi, đừng nói về điểm. Ví dụ: “Con làm hết sức là ba mẹ vui rồi. Thi xong về nhà, mẹ nấu món con thích.”"),
   ("Chúc bạn thi tốt tiếng Anh là gì?", "Câu thường dùng là “Good luck on your exam!”. Thân hơn thì nói “You’ve got this”, nghĩa là bạn làm được mà."),
   ("Lời chúc thi tốt hài hước có làm bạn mất bình tĩnh không?", "Thường thì không, nếu bạn ấy thích đùa và câu đùa nói về cái đề, cây bút hay cái bụng đói. Tránh đùa chuyện rớt."),
   ("Nên gửi lời chúc trước hay sau khi thi?", "Gửi tối hôm trước hoặc sáng ngày thi, một câu là đủ. Sau khi thi thì hỏi thăm sức khoẻ trước, chuyện bài vở để bạn ấy tự kể."),
   ("Tặng gì cho người sắp thi?", "Món nhỏ dùng được khi ôn: bookmark, thẻ lời chúc, bút, đồ ăn nhẹ. Kèm một câu viết tay là thành quà riêng.")])
BAI_THI_TOT = [bai] if RA(bai["ngay"]) else []
