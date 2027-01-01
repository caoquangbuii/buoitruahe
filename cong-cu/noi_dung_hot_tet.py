"""Năm bài theo chủ đề đang được tìm nhiều, đăng 1/1/2027 (kế hoạch: ../../KE-HOACH-5-BAI-WEB-1-1-2027.md). Nối vào BAI_TET trong tao_trang.py, riêng junk journal vào BAI_KHAC.
Hình: ../../anh-bai-5-hot-trend/ (python chay.py "ve.html?b=<đầu tên>"). Clip kéo con dê để thẳng trên web; clip xông đất tới 9/1 mới công khai trên YouTube nên bài xông đất chưa nhắc tới.
Bảng xông đất tính từ quy tắc tam hợp, lục hợp, lục xung; không chấm điểm, không hứa tài lộc."""
from noi_dung_tet import b, ds, THIEP
from khung import NHAN_TIN
THE, BAO, BMN = "58023336755", "52423270379", "51173408055"
ol = lambda *c: "<ol>" + "".join(f"<li>{x}</li>" for x in c) + "</ol>"
H = lambda t, alt, w, h: f'<img class="anh-rong" src="/images/tet/{t}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
def bang(dau, *hang): return '<table class="xuong"><thead><tr>' + "".join(f"<th>{x}</th>" for x in dau) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in hang) + "</tbody></table>"
NHAN = lambda chu: f'<p><a class="btn" href="{NHAN_TIN}" target="_blank" rel="noopener">{chu}</a></p>'
GIA = "Giá ghi nhận ngày [[ngay]]."

# ---------- 1. Thiệp kéo con dê ----------
thiep = b("cach-lam-thiep-tet-con-de", "Làm thiệp Tết con dê", "Cách làm thiệp Tết handmade năm con dê 2027",
  "Cách làm thiệp Tết handmade năm con dê: kéo một cái, 2026 thành 2027",
  "Cách làm thiệp Tết handmade năm con dê 2027: thiệp kéo có số đo từng phần, 3 bước, kèm clip, lỗi hay gặp và 10 lời chúc Tết ngắn để viết.",
  "Cách làm thiệp Tết handmade này chỉ có 3 bước: gấp đôi tờ giấy cứng rồi khoét một ô cửa sổ, vẽ con dê và hai số năm lên một dải giấy, luồn dải giấy vào giữa rồi dán hai mép. Người nhận nắm sừng kéo lên, con dê nhảy ra và số 2026 đổi thành 2027.",
  "Hai tấm thiệp Tết con dê tự làm: lúc chưa kéo hiện số 2026, kéo lên thì con dê ló ra và hiện số 2027",
  f"""[[video]]
<h2>Cần chuẩn bị gì?</h2>
{ds("<b>1 tờ giấy cứng màu đỏ khổ A4:</b> cắt đôi theo chiều dài, mỗi nửa làm được một vỏ thiệp.", "<b>1 tờ giấy trắng hoặc kem hơi dày:</b> làm dải giấy kéo. Giấy mỏng quá thì kéo vài lần là quăn.", "<b>Bút chì, bút màu, thước, kéo, keo dán.</b> Có dao rọc giấy thì khoét ô cửa sổ dễ hơn. Làm với bé thì người lớn cầm dao.")}
<h2>Số đo thiệp kéo con dê</h2>
<p>Thiệp kéo hay hỏng vì hai số năm không rơi đúng ô cửa sổ. Bạn theo số đo này là khớp:</p>
{H("thiep-keo-so-do", "Sơ đồ số đo thiệp kéo con dê: vỏ thiệp 10,5 x 14,8 cm, ô cửa sổ 6 x 2,5 cm cách mép trên 6,5 cm, dải giấy 8,5 x 15,5 cm, tâm số 2026 cách đầu dải 8,75 cm, số 2027 thấp hơn 5 cm", 1200, 700)}
{bang(("Phần", "Số đo", "Ghi chú"), ("<b>Vỏ thiệp</b>", "10,5 x 14,8 cm khi đã gấp", "Nếp gấp nằm ở đáy, mép hở ở trên"), ("<b>Ô cửa sổ</b>", "Ngang 6 cm, cao 2,5 cm", "Cách mép trên 6,5 cm, nằm giữa bề ngang, chỉ khoét mặt trước"), ("<b>Dải giấy kéo</b>", "8,5 x 15,5 cm", "Hẹp hơn vỏ 2 cm để chừa chỗ dán"), ("<b>Con dê</b>", "Nằm trong 6 cm đầu dải", "Cặp sừng sát mép trên để ló ra"), ("<b>Số 2026</b>", "Giữa số cách đầu dải 8,75 cm", "Chữ cao chừng 1,5 đến 2 cm"), ("<b>Số 2027</b>", "Thấp hơn số 2026 đúng 5 cm", "Kéo lên 5 cm là số này vào ô"))}
<h2>Cách làm thiệp kéo trong 3 bước</h2>
{ol("<b>Làm vỏ thiệp.</b> Gấp đôi nửa tờ giấy đỏ, nếp gấp để ở dưới. Kẻ ô cửa sổ ở mặt trước, mở thiệp ra rồi mới khoét để khỏi cắt trúng mặt sau.", "<b>Làm dải giấy kéo.</b> Cắt dải giấy, vẽ con dê ở đầu trên. Viết 2026 và 2027 bằng hai màu khác nhau theo số đo ở trên.", "<b>Luồn và dán.</b> Bỏ dải giấy vào giữa, để cặp sừng ló ra chừng 1 cm. Kéo thử: số phải đổi đúng trong ô. Đúng rồi mới dán hai mép bên, đường keo rộng chừng 0,7 cm thôi.")}
<p>Chưa quen vẽ dê, bạn xem <a href="/bai-viet/ve-tranh-tet-con-de-2027/">cách vẽ con dê 6 bước</a>. Vẽ tới bước 3 là đủ cái đầu để gắn vô thiệp.</p>
<h2>Kéo không được thì sửa sao?</h2>
{bang(("Lỗi", "Vì sao", "Cách sửa"), ("Dải giấy kẹt cứng", "Keo tràn vào trong", "Chờ keo khô, gọt dải giấy hẹp bớt 2 đến 3 mm mỗi bên"), ("Kéo một cái tuột luôn ra ngoài", "Không có gì chặn lại", "Kéo tới lúc số 2027 nằm đúng ô, kẻ một vạch trên dải sát mép thiệp và ghi “dừng ở đây”"), ("Số nằm lệch trong ô", "Viết số trước khi ướm", "Luồn dải vào, chấm bút chì qua ô cửa sổ rồi mới viết số"), ("Giấy bị quăn", "Giấy mỏng", "Dán chồng hai lớp giấy, ép dưới quyển sách một đêm"))}
<h2>Viết lời chúc ở đâu, viết gì?</h2>
<p>Hai mép đã dán nên bạn viết ở <b>mặt sau</b> thiệp, hoặc viết ra một tờ nhỏ rồi bỏ chung vào bao thư. Mười câu ngắn dưới đây do Buổi Trưa Hè tự viết, bạn chép thoải mái:</p>
{ds("Chúc ba mẹ năm mới vui khỏe, con về ăn cơm nhiều hơn.", "Bà ơi, bà kéo cái sừng thử đi, con dê này con vẽ đó.", "Năm Mùi, chúc nhà mình bữa cơm nào cũng đủ mặt.", "Chúc thầy cô một năm nhiều niềm vui và ít bài phải chấm khuya.", "Năm cũ kéo một cái là qua. Năm mới tụi mình chơi tiếp nha.", "Chúc bạn năm mới tiền vô như con dê này: kéo là ra.", "2027 rồi, mình vẫn còn thân, vậy là lời.", "Chúc em năm mới hay ăn chóng lớn, hết mè nheo.", "Chúc anh chị năm mới nhà cửa rộn tiếng cười.", "Cảm ơn bạn vì 2026. Kéo lên để qua 2027 với mình.")}
<p>Muốn chọn câu theo từng người nhận, bạn xem <a href="/bai-viet/loi-chuc-tet-2027/">40 lời chúc Tết 2027</a>. Thích kiểu thiệp gấp đơn giản hơn thì có bài <a href="/bai-viet/cach-lam-thiep-chuc-mung-nam-moi/">làm thiệp năm mới từ tờ giấy A4</a>.</p>
<h2>Không có thời gian tự làm?</h2>
<p>Bạn {THIEP} rồi gửi qua Zalo. Muốn có đồ cầm tay, shop có [[sp:{THE}|thẻ lời chúc may mắn]] giá <b>[[gia:{THE}]]</b> và [[sp:{BAO}|bao thư trắng A6]] khổ 16 x 11 cm, bỏ vừa tấm thiệp trong bài, giá <b>[[gia:{BAO}]]</b>. {GIA}</p>
<p>Chưa biết chọn gì để tặng, bạn nhắn shop một câu: “Shop ơi, mình tặng thiệp Tết cho cô giáo, tư vấn giúp mình nha”.</p>
{NHAN("Nhắn shop chọn thiệp Tết")}""",
  [("Làm thiệp kéo con dê mất bao lâu?", "Tùy bạn vẽ kỹ cỡ nào. Phần cắt, khoét và dán khá nhanh, lâu nhất là chờ keo khô và vẽ con dê."),
   ("Thiệp Tết handmade đơn giản cần giấy gì?", "Giấy cứng màu đỏ cho vỏ thiệp và giấy trắng hơi dày cho dải kéo. Không có giấy cứng thì dán chồng hai tờ giấy A4."),
   ("Bé mấy tuổi làm được thiệp này?", "Bé vẽ và tô màu được thì làm được phần con dê. Khoét ô cửa sổ và dùng dao thì để người lớn làm."),
   ("Thiệp kéo bỏ vừa bao thư nào?", "Thiệp trong bài rộng 10,5 cm, cao 14,8 cm, dải giấy ló ra 1 cm. Bao thư 16 x 11 cm là bỏ vừa."),
   ("Tết 2027 là năm con gì?", "Năm Đinh Mùi, con dê. Mùng Một Tết là thứ Bảy 6/2/2027.")])
thiep.update(ngay="2027-01-01", tk=["cách làm thiệp Tết handmade", "thiệp Tết handmade đơn giản", "làm thiệp kéo", "cách làm thiệp Tết Nguyên đán", "thiệp Tết con dê", "thiệp Tết 2027", "làm thiệp Tết cho bé"],
  video=dict(tep="keo-con-de", dau="Xem clip: kéo một cái, con dê nhảy ra", ten="Thiệp Tết con dê: kéo một cái, 2026 thành 2027", mo="Clip 29 giây chỉ 3 bước làm thiệp kéo con dê, có Đậu Xanh mê kéo quá quên viết lời chúc.", ngay="2027-01-01T08:00:00+07:00", dai="PT29S"))

# ---------- 2. Vẽ tranh Tết con dê ----------
ve = b("ve-tranh-tet-con-de-2027", "Vẽ tranh Tết con dê", "Vẽ con dê Tết 2027 đơn giản cho bé, 6 bước",
  "Vẽ tranh Tết Đinh Mùi 2027: vẽ con dê đơn giản cho bé, 6 bước",
  "Vẽ con dê Tết 2027 đơn giản cho bé trong 6 bước có hình, kèm tranh tô màu in miễn phí, ý tưởng vẽ tranh Tết Đinh Mùi theo độ tuổi.",
  "Vẽ con dê Tết 2027 dễ nhất là đi từ hình tròn: một hình tròn làm đầu, hai sừng cong, hai tai ngang, chòm râu, rồi tới thân bầu dục, bốn chân và cái đuôi ngắn. Dưới đây là 6 bước có hình, tranh tô màu để in và ý tưởng cho cả bức tranh Tết Đinh Mùi.",
  "Bức tranh Tết bé vẽ: con dê trắng quàng khăn đỏ đứng trên đồi cỏ dưới cành mai, bên cạnh là bút màu",
  f"""<h2>Cách vẽ con dê đơn giản trong 6 bước</h2>
<p>Nét đỏ trong hình là nét mới của bước đó. Cho bé vẽ bằng bút chì trước, tô màu sau.</p>
{H("ve-con-de-6-buoc", "Sáu bước vẽ con dê đơn giản cho bé: hình tròn làm đầu, sừng và tai, mắt mũi miệng và râu, thân bầu dục, chân và đuôi, khăn đỏ rồi tô màu", 1200, 920)}
{ol("<b>Đầu:</b> vẽ một hình tròn hơi dài, lệch về bên trái tờ giấy.", "<b>Sừng và tai:</b> hai sừng cong ra ngoài như hai quả chuối, thêm vài vạch ngang. Hai tai nằm ngang dưới sừng.", "<b>Mặt:</b> hai chấm mắt, mũi tam giác nhỏ, miệng cong. Thêm chòm râu dưới cằm.", "<b>Thân:</b> một hình bầu dục nằm ngang, dính vào đầu.", "<b>Chân và đuôi:</b> bốn chân là bốn hình chữ nhật đứng, cuối chân tô đậm làm móng. Đuôi ngắn và vểnh lên.", "<b>Khăn và màu:</b> quàng khăn đỏ cho ra không khí Tết, tô sừng vàng nâu, má hồng.")}
<h2>Làm sao để con dê không thành con cừu, con chó?</h2>
<p>Có ba chỗ giúp người xem nhận ra con dê ngay:</p>
{bang(("Chi tiết", "Con dê", "Hay vẽ nhầm"), ("<b>Sừng</b>", "Cong và nhọn, có vạch ngang", "Vẽ cuộn tròn bên tai thì ra con cừu"), ("<b>Râu</b>", "Một chòm dưới cằm", "Quên râu thì giống con chó"), ("<b>Đuôi</b>", "Ngắn, vểnh lên", "Vẽ dài thì giống con bò"), ("<b>Lông</b>", "Mượt, viền thân trơn", "Viền xoăn như mây thì ra con cừu"))}
<h2>Tranh tô màu con dê Tết 2027 để in</h2>
<p>Bé nhỏ chưa vẽ được thì tô màu trước. Buổi Trưa Hè vẽ sẵn một trang khổ A4, bạn tải về in, dùng ở nhà hay trong lớp đều được.</p>
{H("tranh-to-mau-con-de-2027", "Tranh tô màu con dê Tết Đinh Mùi 2027 khổ A4: con dê quàng khăn, cành mai, bao lì xì, bánh tét, có chỗ ghi tên bé và lớp", 1240, 1754)}
<p><a class="btn" href="/images/tet/tranh-to-mau-con-de-2027.jpg" download>Tải tranh tô màu để in</a></p>
<h2>Vẽ tranh Tết Đinh Mùi 2027 thì vẽ thêm gì?</h2>
<p>Có con dê rồi, bạn đặt nó vào một câu chuyện. Ba ý dễ vẽ:</p>
{H("y-tuong-tranh-tet", "Ba ý tưởng vẽ tranh Tết con dê: dê con xem pháo hoa đêm giao thừa, dê đứng bên nồi bánh tét, dê đi chúc Tết với lồng đèn và bao lì xì", 1200, 470)}
{ds("<b>Dê con đón giao thừa:</b> nền tím đậm, pháo hoa là các nét thẳng tỏa ra từ một điểm.", "<b>Dê bên nồi bánh tét:</b> nồi là hình chữ nhật bo góc, bánh tét là những khúc xanh ló lên, dưới là lửa cam.", "<b>Dê đi chúc Tết:</b> hai lồng đèn treo trên cao, thêm vài bao lì xì đỏ bay bên cạnh.")}
<h2>Vẽ tranh Tết đơn giản theo độ tuổi</h2>
{bang(("Độ tuổi", "Nên vẽ gì", "Mẹo"), ("<b>3 đến 5 tuổi</b>", "Tô màu trang in sẵn, in dấu tay làm hoa mai", "Dùng sáp màu to, giấy dán sẵn xuống bàn"), ("<b>6 đến 8 tuổi</b>", "Con dê 6 bước và một cành mai", "Vẽ con vật trước, nền sau"), ("<b>9 đến 11 tuổi</b>", "Dê trong cảnh gói bánh, chợ hoa", "Vẽ to nhân vật chính, chiếm gần nửa tờ giấy"), ("<b>12 tuổi trở lên</b>", "Cả nhà sum họp, phố ngày Tết", "Chọn 4 màu chính rồi chỉ đậm nhạt quanh 4 màu đó"))}
<p>Đây là gợi ý của shop, bé nào thích vẽ khó hơn thì cứ để bé vẽ.</p>
<h2>Tô màu sao cho tranh Tết tươi?</h2>
{ds("Đỏ và vàng làm màu chính, xanh lá làm màu phụ. Ba màu là đủ ra Tết.", "Con dê màu trắng thì nền phải có màu, không để nền trắng.", "Viền bằng màu nâu đậm thay cho màu đen, tranh nhìn dịu hơn.", "Tô màu nhạt trước, màu đậm sau để khỏi lem.")}
<h2>Vẽ xong rồi dùng làm gì?</h2>
{ds('<b>Làm thiệp:</b> cắt con dê gắn vào <a href="/bai-viet/cach-lam-thiep-tet-con-de/">thiệp kéo 2026 thành 2027</a>.', '<b>Trang trí nhà:</b> treo chung với <a href="/bai-viet/trang-tri-tet-bang-giay/">dây cờ và lồng đèn giấy</a>.', "<b>Gửi ông bà:</b> gấp nhỏ bỏ vào bao thư, kèm một câu bé tự viết.")}
<p>Gửi tranh bé vẽ cho ông bà ở xa, shop có [[sp:{BAO}|bao thư trắng A6]] giá <b>[[gia:{BAO}]]</b> trên Shopee. Muốn kèm một tấm [[sp:{THE}|thẻ lời chúc may mắn]] thì thêm <b>[[gia:{THE}]]</b>. {GIA}</p>
<p>Bé nhà bạn vẽ xong, bạn chụp gửi fanpage cho shop coi với. Cần chọn thẻ hợp để gửi kèm, bạn nhắn luôn: “Shop ơi, bé nhà mình gửi tranh cho bà, chọn giúp mình một tấm thẻ nha”.</p>
{NHAN("Nhắn fanpage Buổi Trưa Hè")}""",
  [("Vẽ con dê Tết 2027 thì vẽ bước nào trước?", "Vẽ đầu trước bằng một hình tròn, rồi sừng, tai, mặt. Thân và chân vẽ sau cùng để con dê cân trên tờ giấy."),
   ("Tết 2027 vẽ con dê hay con cừu?", "Ở Việt Nam, Mùi là con dê. Bạn vẽ dê có sừng cong và chòm râu dưới cằm là đúng năm Đinh Mùi."),
   ("Vẽ tranh Tết đơn giản nhất là vẽ gì?", "Một cành mai và một bao lì xì là đủ thành tranh Tết. Muốn đúng năm 2027 thì thêm cái đầu dê ở góc."),
   ("Tranh tô màu con dê có mất phí không?", "Không. Bạn tải về in cho bé hoặc cho lớp dùng thoải mái. Shop chỉ mong bạn đừng đem bán lại."),
   ("Vẽ tranh Tết bằng màu gì cho bé nhỏ?", "Sáp màu dễ cầm và ít lem nhất. Bé lớn hơn dùng bút lông hoặc màu nước, nhớ lót giấy bên dưới.")])
ve.update(ngay="2027-01-01", tk=["vẽ con dê Tết 2027", "vẽ tranh Tết Đinh Mùi 2027", "vẽ tranh Tết đơn giản cho bé", "vẽ tranh Tết đơn giản nhất", "vẽ con dê đơn giản", "tranh tô màu con dê", "tranh tô màu Tết 2027"])

# ---------- 3. Tuổi xông đất ----------
CHI = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"]
LUC = {0: 1, 2: 11, 3: 10, 4: 9, 5: 8, 6: 7}; LUC.update({v: k for k, v in list(LUC.items())})
assert all((a - 4) % 12 == c for a, c in ((1990, 6), (1993, 9), (1985, 1), (2027, 7), (2000, 4)))
def hang_xd(i):
    nam = ", ".join(str(y) for y in range(1950, 2008) if (y - 4) % 12 == i)
    hop = [j for j in ((i + 4) % 12, (i + 8) % 12, LUC[i])]
    return (f"<b>{CHI[i]}</b>", nam, ", ".join(CHI[j] + ("*" if j == 1 else "") for j in hop), CHI[(i + 6) % 12])
JS = '''<form id="tra-xong-dat" class="tra"><p><label for="nam-gia-chu"><b>Năm sinh gia chủ (âm lịch):</b></label> <input id="nam-gia-chu" type="number" inputmode="numeric" min="1930" max="2012" placeholder="1990" style="font:inherit;padding:8px 10px;width:7em;border:1px solid #b98;border-radius:8px"> <button class="btn" type="submit">Xem tuổi hợp</button></p><p id="kq-xong-dat" aria-live="polite"></p></form>
<script>(()=>{const C="Tý,Sửu,Dần,Mão,Thìn,Tỵ,Ngọ,Mùi,Thân,Dậu,Tuất,Hợi".split(","),L=[1,0,11,10,9,8,7,6,5,4,3,2];document.getElementById("tra-xong-dat").addEventListener("submit",e=>{e.preventDefault();const y=+document.getElementById("nam-gia-chu").value,k=document.getElementById("kq-xong-dat");if(!(y>=1930&&y<=2012)){k.textContent="Bạn nhập năm sinh từ 1930 tới 2012 nha.";return}const i=(y-4)%12,h=[(i+4)%12,(i+8)%12,L[i]].filter(j=>j!==1),n=j=>{const a=[];for(let t=1950;t<2010;t++)if((t-4)%12===j)a.push(t);return C[j]+" ("+a.join(", ")+")"};k.textContent="Gia chủ "+y+" tuổi "+C[i]+". Theo quan niệm dân gian, hợp tuổi: "+h.map(n).join("; ")+". Thường tránh: "+C[(i+6)%12]+(i===7?"":" và Sửu")+"."})})()</script>'''
xong = b("tuoi-xong-dat-2027", "Tuổi xông đất 2027", "Tuổi xông đất 2027: tra theo năm sinh gia chủ",
  "Tuổi xông đất 2027: tra nhanh theo năm sinh gia chủ",
  "Tuổi xông đất 2027 theo năm sinh gia chủ: bảng 12 con giáp tam hợp, lục hợp, tuổi thường tránh, giờ xông đất mùng Một 6/2/2027 và cách mời.",
  "Theo quan niệm dân gian, tuổi xông đất 2027 được nhắc nhiều nhất là tuổi Ngọ, vì Ngọ lục hợp với năm Mùi. Hợi và Mão tam hợp với Mùi. Tuổi Sửu thường được tránh vì xung với Mùi. Sau đó mới xét tuổi gia chủ, bạn tra ở bảng dưới. Đây là phong tục để vui và yên lòng, không quyết định may rủi cả năm.",
  "Cánh cửa nhà hé mở đêm giao thừa, bao lì xì và hoa mai bay quanh, chữ Xông đất, hình Buổi Trưa Hè vẽ",
  f"""<h2>Tra tuổi xông đất 2027 theo năm sinh gia chủ</h2>
{JS}
<p>Ai sinh vào tháng 1, tháng 2 dương lịch mà trước mùng Một Tết năm đó thì tính theo năm liền trước. Ví dụ sinh ngày 10/1/1990 là tuổi Kỷ Tỵ 1989.</p>
<h2>Bảng tuổi hợp xông đất cho 12 con giáp</h2>
{bang(("Gia chủ tuổi", "Năm sinh", "Tuổi hợp", "Thường tránh"), *[hang_xd(i) for i in range(12)])}
<p>Ba tuổi ở cột “Tuổi hợp” gồm hai tuổi tam hợp và một tuổi lục hợp với gia chủ. Dấu * là tuổi Sửu: hợp với gia chủ nhưng lại xung với năm Mùi, nên nhiều nhà chọn người khác.</p>
<h2>Tam hợp, lục hợp, xung là gì?</h2>
{H("vong-12-con-giap-tam-hop", "Vòng 12 con giáp, bốn tam giác màu chỉ bốn nhóm tam hợp: Thân Tý Thìn, Tỵ Dậu Sửu, Dần Ngọ Tuất, Hợi Mão Mùi; hai con giáp đối diện qua tâm là xung nhau", 1000, 1000)}
{ds("<b>Tam hợp:</b> ba con giáp cách đều nhau trên vòng tròn. Có bốn nhóm: Thân Tý Thìn, Tỵ Dậu Sửu, Dần Ngọ Tuất, Hợi Mão Mùi.", "<b>Lục hợp:</b> sáu cặp đi với nhau: Tý Sửu, Dần Hợi, Mão Tuất, Thìn Dậu, Tỵ Thân, Ngọ Mùi.", "<b>Xung:</b> hai con giáp đối diện qua tâm, như Sửu với Mùi, Tý với Ngọ.")}
<h2>Gia chủ 1985, 1990, 1993, 1995 chọn tuổi nào xông đất?</h2>
{bang(("Gia chủ", "Tuổi hợp theo bảng", "Ghi chú"), ("<b>1985</b> Ất Sửu", "Tỵ, Dậu, Tý", "Tránh Mùi. Người sinh 1989, 1993, 1984 là ví dụ"), ("<b>1990</b> Canh Ngọ", "Dần, Tuất, Mùi", "Tránh Tý. Người sinh 1986, 1994, 1998 là ví dụ"), ("<b>1993</b> Quý Dậu", "Tỵ, Thìn, Sửu*", "Tránh Mão. Người sinh 1988, 1989, 2000 là ví dụ"), ("<b>1995</b> Ất Hợi", "Mão, Mùi, Dần", "Tránh Tỵ. Người sinh 1986, 1987, 1991 là ví dụ"))}
<h2>Vì sao mỗi trang khuyên một kiểu?</h2>
<p>Vì mỗi nơi xét thêm một lớp khác: có nơi tính mệnh, có nơi tính tam tai. Năm 2027, ba tuổi Hợi, Mão, Mùi được xem là đang trong năm tam tai cuối, nên có trang bảo nên mời, có trang bảo nên cân nhắc. Bạn không cần chiều hết các bảng. Chọn theo một quy tắc rồi thôi là được.</p>
<h2>Không có ai hợp tuổi thì sao?</h2>
<p>Thì mời người vui vẻ, thương nhà mình. <a href="https://tuoitre.vn/tuoi-nao-xong-dat-nam-binh-ngo-2026-de-ruoc-loc-vao-nha-20260214091718552.htm" target="_blank" rel="noopener">Tuổi Trẻ</a> dẫn lời PGS.TS Phan Anh Tú, Trưởng khoa Văn hóa học, Trường ĐH Khoa học xã hội và Nhân văn TP.HCM: xông đất ban đầu là chuyện ngẫu nhiên, về sau người ta mới sắp xếp người hợp tuổi. Ngày nay nhiều nhà coi trọng người đem không khí vui hơn là hợp hay khắc.</p>
{ds("<b>Tự xông nhà mình:</b> một người trong nhà ra ngoài trước giao thừa, qua 0 giờ thì bước vào.", "<b>Nhờ trẻ con:</b> nhiều nhà thích em bé lon ton chạy vô trước.", "<b>Nhà có tang:</b> người đang có tang thường tự kiêng đi xông đất, mình cũng đừng mời để họ khỏi khó xử.")}
<h2>Xông đất mùng Một 2027 lúc mấy giờ, làm gì?</h2>
{ol("<b>Hẹn trước.</b> Mùng Một là thứ Bảy 6/2/2027. Xông đất tính từ sau 0 giờ đêm giao thừa, phổ biến nhất là sáng mùng Một.", "<b>Mang chút quà nhỏ.</b> Trái cây, hộp bánh, hay một tấm thiệp viết tay là vui rồi.", "<b>Bước vào, chúc một câu.</b> Chúc người lớn tuổi nhất trước, rồi tới cả nhà.", "<b>Lì xì.</b> Chủ nhà và khách mừng tuổi nhau, nhất là trẻ nhỏ.", "<b>Ngồi một lát.</b> Uống chén trà, ăn miếng mứt rồi về, không cần ở lâu.")}
<h2>Câu chúc khi đi xông đất</h2>
{ds("Năm mới con chúc ông bà khỏe, con cháu về đủ.", "Chúc nhà mình năm nay vui từ ngoài ngõ vui vô.", "Em mở hàng tiếng cười cho anh chị nha, cả năm cười tiếp.", "Chúc cô chú buôn bán thuận tay, tối ngủ ngon.", "Con xông đất nhẹ vía lắm, bà lì xì con đi bà.")}
<p>Năm câu này do Buổi Trưa Hè tự viết. Cần thêm thì có <a href="/bai-viet/loi-chuc-tet-2027/">40 lời chúc Tết 2027</a> và bài <a href="/bai-viet/li-xi-ngay-tet/">lì xì ngày Tết</a>.</p>
<h2>Cảm ơn người xông đất bằng gì?</h2>
<p>Bao lì xì kèm một tấm thẻ ghi tên họ, người nhận sẽ nhớ lâu. Shop có [[sp:{THE}|thẻ lời chúc may mắn]] giá <b>[[gia:{THE}]]</b> trên Shopee, {GIA[0].lower() + GIA[1:]} Chưa biết viết gì, bạn nhắn shop: “Shop ơi, chú mình qua xông đất, viết sao cho hay?”.</p>
{NHAN("Nhờ shop gợi ý câu viết")}
<p>Muốn biết thêm tục lệ ngày đầu năm, bạn đọc <a href="/bai-viet/phong-tuc-ngay-tet-viet-nam/">12 phong tục ngày Tết Việt Nam</a>.</p>""",
  [("Tuổi nào xông đất đẹp nhất năm 2027?", "Theo quan niệm dân gian, tuổi Ngọ được nhắc nhiều nhất vì lục hợp với năm Mùi. Riêng gia chủ tuổi Tý thì tránh Ngọ, vì Tý và Ngọ xung nhau."),
   ("Xông đất 2027 kỵ tuổi nào?", "Tuổi Sửu thường được tránh vì xung với năm Mùi. Ngoài ra tránh tuổi xung với gia chủ, xem cột cuối trong bảng."),
   ("Gia chủ 1990 xông đất 2027 chọn tuổi nào?", "Gia chủ 1990 tuổi Canh Ngọ. Tam hợp là Dần và Tuất, lục hợp là Mùi, thường tránh tuổi Tý."),
   ("Xông đất tính từ mấy giờ?", "Từ sau 0 giờ đêm giao thừa, tức rạng sáng thứ Bảy 6/2/2027. Người đầu tiên bước vào nhà sau giờ đó là người xông đất."),
   ("Con gái xông đất được không?", "Được. Đây là tập tục, mỗi nhà một nếp. Nhà nào kỹ thì hỏi trước cho yên lòng cả hai bên."),
   ("Người không hợp tuổi lỡ vào nhà trước thì sao?", "Cứ đón khách vui vẻ. Xông đất là tục để cầu may, chưa có gì cho thấy nó quyết định chuyện may rủi cả năm.")])
xong.update(ngay="2027-01-01", tk=["tuổi xông đất 2027", "xông đất 2027", "xông đất 2027 gia chủ 1990", "xông đất 2027 gia chủ 1993", "con giáp xông đất 2027", "xem tuổi xông đất Tết Đinh Mùi", "tuổi hợp xông nhà 2027"])

# ---------- 4. Chụp ảnh Tết ----------
anh = b("chup-anh-tet-2027", "Chụp ảnh Tết 2027", "Concept chụp ảnh Tết 2027 tại nhà, ít tốn tiền",
  "Chụp ảnh Tết 2027: 6 concept tại nhà, ít tốn tiền",
  "Concept chụp ảnh Tết 2027 tại nhà bằng điện thoại: 6 ý tưởng có đạo cụ giấy, mặc gì cho hợp, cách đặt máy gần cửa sổ và lịch chụp trước Tết.",
  "Chụp ảnh Tết 2027 tại nhà chỉ cần một góc gần cửa sổ, một tấm nền màu đỏ hoặc kem, vài món đạo cụ bằng giấy và chiếc điện thoại. Dưới đây là 6 concept dễ làm, cách đặt máy, gợi ý mặc gì và ngày nên chụp để kịp in ảnh trước mùng Một 6/2/2027.",
  "Đậu Xanh đội nón lá và Đậu Đỏ cài nơ đứng trước tấm nền đỏ có số 2027, điện thoại đặt trên chân máy chụp ảnh Tết tại nhà",
  f"""<h2>6 concept chụp ảnh Tết 2027 tại nhà</h2>
{H("6-concept-chup-anh-tet", "Sáu concept chụp ảnh Tết 2027 tại nhà: nền đỏ số 2027 cắt giấy, cửa sổ và cành mai, gói bánh tét, viết thiệp đầu năm, mở bao lì xì, chụp lại ảnh cũ", 1200, 860)}
{bang(("Concept", "Cần gì", "Chụp khoảnh khắc nào"), ("<b>1. Nền đỏ, số 2027</b>", "Khăn trải bàn hoặc giấy đỏ, số cắt từ giấy vàng", "Cả nhà đứng sát, người giữa cầm số"), ("<b>2. Cửa sổ và cành mai</b>", "Một cành mai hoặc đào, thật hay giấy đều được", "Nghiêng mặt về phía cửa sổ, tay chạm cành"), ("<b>3. Gói bánh tét</b>", "Lá chuối, dây lạt, cái mâm", "Chụp lúc đang làm, đừng nhìn máy"), ("<b>4. Viết thiệp đầu năm</b>", "Bàn sạch, thiệp, bút, bao thư", "Chụp bàn tay đang viết, rồi tới gương mặt"), ("<b>5. Mở bao lì xì</b>", "Vài bao lì xì đỏ", "Bấm liên tục để bắt được lúc cười"), ("<b>6. Chụp lại ảnh cũ</b>", "Một tấm hình Tết hồi nhỏ", "Đứng đúng chỗ, đúng dáng, ghép hai tấm cạnh nhau"))}
<p>Nếu chỉ chọn một, shop chọn số 6. Tấm đó không nhà nào giống nhà nào, và ông bà coi là cười liền.</p>
<h2>Chụp ảnh Tết bằng điện thoại sao cho đẹp?</h2>
{H("so-do-chup-anh-tai-nha", "Sơ đồ chụp ảnh tại nhà nhìn từ trên xuống: ánh sáng vào từ cửa sổ bên hông, người đứng cách nền 1 mét, điện thoại cách người khoảng 2 mét, bìa trắng hắt sáng bên đối diện", 1200, 640)}
{ol("<b>Tắt đèn trần, kéo rèm.</b> Để ánh sáng cửa sổ chiếu từ bên hông. Đèn vàng trộn với nắng làm da bị ngả màu.", "<b>Đứng cách nền chừng 1 m.</b> Bóng người không đổ lên nền, nhìn gọn hơn.", "<b>Đặt máy ngang ngực, cách khoảng 2 m.</b> Zoom 2x thì mặt ít bị méo hơn là đưa máy lại gần.", "<b>Để tấm bìa trắng phía đối diện cửa sổ.</b> Nửa mặt bên tối sẽ sáng lên.", "<b>Hẹn giờ 10 giây, chụp liên tiếp.</b> Người cầm máy cũng được có mặt trong hình.")}
<p>Nắng gắt giữa trưa thì che một lớp rèm mỏng. Trời âm u lại dễ chụp vì ánh sáng êm.</p>
<h2>Trend Tết 2027 mặc gì để chụp ảnh?</h2>
<p>Theo <a href="https://studiovietnam.vn/xu-huong-chup-hinh-gia-dinh-tet/" target="_blank" rel="noopener">một studio chụp ảnh gia đình</a>, mùa này khách chuộng áo dài cách tân, tông vàng, kem, be, nâu đất và kiểu nền tối giản. Đó là nhận định của riêng nơi làm dịch vụ. Ở nhà, bạn phối theo nền là dễ nhất:</p>
{bang(("Màu nền", "Mặc màu", "Tránh"), ("<b>Đỏ</b>", "Trắng, kem, vàng nhạt", "Đỏ cùng tông, người chìm vào nền"), ("<b>Kem, trắng</b>", "Đỏ, xanh lá đậm, hồng đào", "Trắng từ đầu tới chân"), ("<b>Tường xanh</b>", "Vàng, cam, kem", "Xanh gần giống tường"), ("<b>Ngoài sân, nhiều cây</b>", "Đỏ, vàng, trắng", "Rằn ri, sọc nhỏ"))}
<p>Cả nhà không cần mặc giống hệt nhau. Chọn 2 màu chính, mỗi người mặc một màu là ảnh đã ăn nhau.</p>
<h2>Đạo cụ chụp ảnh Tết tự làm bằng giấy</h2>
{ds("<b>Số 2027:</b> vẽ bốn số to cỡ tờ A4 lên giấy vàng, cắt ra, dán que phía sau để cầm.", '<b>Con dê giấy:</b> vẽ theo <a href="/bai-viet/ve-tranh-tet-con-de-2027/">6 bước vẽ con dê</a>, cắt viền, dán lên nền.', '<b>Thiệp kéo:</b> tấm <a href="/bai-viet/cach-lam-thiep-tet-con-de/">2026 đổi thành 2027</a> cầm trên tay, chụp hai tấm trước và sau khi kéo.', '<b>Dây cờ, lồng đèn:</b> cách làm có ở bài <a href="/bai-viet/trang-tri-tet-bang-giay/">trang trí Tết bằng giấy</a>.', "<b>Bảng chữ:</b> viết một câu của nhà mình, ví dụ “Nhà mình đủ mặt”, thay cho câu in sẵn.")}
<h2>Nên chụp ảnh Tết ngày nào?</h2>
{bang(("Thời gian", "Việc"), ("<b>Trước 17/1/2027</b>", "Chụp nếu muốn in ảnh, làm thiệp gửi người ở xa"), ("<b>18 đến 31/1</b>", "Cuối tuần là lúc cả nhà dễ tụ họp. Mai đào bắt đầu có nhiều"), ("<b>1 đến 5/2</b>", "Chụp cảnh gói bánh, dọn nhà, mâm tất niên"), ("<b>Thứ Bảy 6/2, mùng Một</b>", "Chụp áo mới, lúc chúc Tết và lì xì"))}
<p>Bảng này là gợi ý của shop. Bạn định ra tiệm in ảnh thì hỏi tiệm ngày nghỉ Tết trước.</p>
<h2>Ảnh chụp xong làm gì cho khỏi nằm trong máy?</h2>
{ds("In một tấm, viết ngày ở mặt sau, kẹp vào thiệp gửi ông bà.", f'Gửi qua Zalo kèm lời chúc: bạn {THIEP}.', 'Đăng mạng thì mượn câu ở bài <a href="/bai-viet/caption-tet/">caption Tết</a>.')}
<p>Concept viết thiệp cần thiệp và bao thư thật để lên hình. Shop có [[sp:{THE}|thẻ lời chúc may mắn]] giá <b>[[gia:{THE}]]</b>, [[sp:{BAO}|bao thư trắng A6]] giá <b>[[gia:{BAO}]]</b> trên Shopee. {GIA} Chụp xong, tấm thiệp đó đem tặng luôn.</p>
<p>Chưa biết chọn mẫu nào lên hình hợp với màu áo, bạn nhắn: “Shop ơi, nhà mình mặc màu kem, chọn thẻ nào chụp cho nổi?”.</p>
{NHAN("Nhắn shop chọn thẻ làm đạo cụ")}""",
  [("Concept chụp ảnh Tết 2027 nào đơn giản nhất?", "Nền đỏ với số 2027 cắt giấy. Bạn treo khăn trải bàn đỏ, đứng gần cửa sổ, cầm số và hẹn giờ điện thoại."),
   ("Chụp ảnh Tết tại nhà cần máy ảnh không?", "Không cần. Điện thoại là đủ nếu bạn đứng gần cửa sổ và đặt máy cố định."),
   ("Chụp ảnh Tết 2027 có nên dùng con dê không?", "Nên có một chi tiết nhỏ, như con dê giấy dán trên nền hoặc thiệp vẽ dê. Nhìn lại là nhớ ngay năm Đinh Mùi."),
   ("Phòng trọ nhỏ chụp ảnh Tết được không?", "Được. Chọn một mảng tường rộng hơn 1 m gần cửa, dọn sạch trong khung hình là đủ."),
   ("Chụp ảnh Tết cho bé cần lưu ý gì?", "Chọn lúc bé no và ngủ đủ, chụp nhanh, cho bé cầm món thật như bao lì xì. Không cho bé nhỏ ngậm đạo cụ giấy.")])
anh.update(ngay="2027-01-01", tk=["concept chụp ảnh Tết 2027", "chụp ảnh Tết 2027", "chụp ảnh Tết tại nhà", "trend Tết 2027", "trend Tết 2027 mặc gì", "chụp ảnh Tết bằng điện thoại", "đạo cụ chụp ảnh Tết"])
BAI_HOT_TET = [thiep, ve, xong, anh]

# ---------- 5. Junk journal ----------
HJ = lambda t, alt, w, h: H(t, alt, w, h).replace("/images/tet/", "/images/hot/")
junk = b("junk-journal-la-gi", "Junk journal là gì", "Junk journal là gì? Cách làm trang đầu tiên",
  "Junk journal là gì? Cách làm sổ từ vé xe, vỏ kẹo, thiệp cũ",
  "Junk journal là gì, khác scrapbook và bullet journal ra sao, cần gì để bắt đầu. Hướng dẫn làm trang đầu tiên từ vé xe, vỏ kẹo, thiệp cũ.",
  "Junk journal là cuốn sổ dán từ những món giấy tưởng bỏ đi: vé xe, hóa đơn, vỏ kẹo, tem, thiệp cũ, kèm vài dòng bạn tự viết. Không cần vẽ đẹp, không cần mua đồ mới. Chỉ cần một cuốn sổ, keo dán và những mẩu giấy trong túi áo là làm được trang đầu tiên trong một buổi tối.",
  "Cuốn junk journal mở hai trang, dán vé xe, hóa đơn quán nước, vỏ kẹo, tem con dê, ảnh Đậu Xanh và Đậu Đỏ, có dòng chữ viết tay",
  f"""<h2>Junk journal là gì?</h2>
<p>“Junk” là đồ bỏ đi, “journal” là sổ ghi chép. Theo <a href="https://en.wikipedia.org/wiki/Junk_journal" target="_blank" rel="noopener">Wikipedia</a>, đây là loại sổ làm thủ công từ nhiều vật liệu khác nhau được dùng lại. Người ta viết, vẽ, cắt dán trong đó.</p>
<p>Kiểu làm sổ này đang được nhắc nhiều ở nước ngoài. <a href="https://webiano.digital/junk-journals-move-journaling-from-private-habit-to-visual-culture/" target="_blank" rel="noopener">Webiano</a> dẫn báo cáo năm 2026 của chuỗi cửa hàng Mỹ Michaels: lượt tìm junk journaling trên trang của họ tăng 63% so với năm trước.</p>
<h2>Junk journal khác scrapbook và bullet journal chỗ nào?</h2>
{bang(("Loại sổ", "Dán, viết gì", "Hợp với ai"), ("<b>Junk journal</b>", "Vé, hóa đơn, bao bì, giấy vụn. Lộn xộn cũng đẹp", "Người thích giữ kỷ niệm mà ngại trang trí cầu kỳ"), ("<b>Scrapbook</b>", "Chủ yếu là ảnh, theo chủ đề, bố cục gọn", "Người làm album chuyến đi, đám cưới, em bé"), ("<b>Bullet journal</b>", "Lịch, việc cần làm, theo dõi thói quen", "Người cần sắp xếp công việc"))}
<h2>Cần gì để bắt đầu?</h2>
{ds("<b>Một cuốn sổ:</b> sổ cũ còn vài trang trắng là được. Dán nhiều thì sổ phồng, nên chọn cuốn gáy lò xo hoặc dán cách trang.", "<b>Keo khô:</b> ít làm nhăn giấy hơn keo nước.", "<b>Băng keo giấy:</b> giữ món nào bạn còn muốn gỡ ra.", "<b>Bút và kéo.</b> Vậy thôi.", "<b>Một cái hộp hoặc bao thư:</b> bỏ giấy vụn vào đó cả tuần, cuối tuần lấy ra dán.")}
<h2>Giữ lại mẩu giấy nào?</h2>
{bang(("Ở đâu có", "Món nên giữ"), ("<b>Đi đường</b>", "Vé xe, vé tàu, vé gửi xe, bản đồ gấp"), ("<b>Đi ăn</b>", "Hóa đơn, túi giấy, lót ly, vỏ đũa"), ("<b>Đi chơi</b>", "Vé phim, vé bảo tàng, tờ rơi"), ("<b>Ở nhà</b>", "Vỏ kẹo, tem, nhãn trái cây, giấy gói quà, tờ lịch"), ("<b>Từ người thân</b>", "Thiệp, mẩu giấy nhắn, bao lì xì cũ"))}
<p>Hóa đơn in nhiệt để lâu sẽ bay chữ, bạn viết lại điều cần nhớ bên cạnh. Giấy có số tài khoản, số điện thoại, mã vé chưa dùng thì che hoặc cắt bỏ trước khi chụp đăng mạng.</p>
<h2>Cách làm trang junk journal đầu tiên</h2>
{HJ("junk-journal-4-buoc", "Bốn bước làm một trang junk journal: lót giấy to, đặt món chính là vé xe, dán món nhỏ chen vào, viết ngày và một câu", 1200, 470)}
{ol("<b>Chọn một ngày, không chọn cả tháng.</b> Ví dụ bữa về quê, bữa đi cà phê với bạn.", "<b>Lót một mảnh giấy to.</b> Xé bằng tay cho mép lởm chởm. Trang hết trắng là hết sợ.", "<b>Đặt món chính trước.</b> Vé xe hay tấm thiệp, lệch lên trên một chút. Chưa dán vội.", "<b>Chen món nhỏ vào.</b> Cho mép chồng lên nhau, ưng rồi mới bôi keo.", "<b>Viết ngày và một câu.</b> Câu thật, như “mẹ nấu canh chua”, hay hơn câu chép trên mạng.")}
<h2>3 kiểu bố cục dễ làm theo</h2>
{HJ("junk-journal-3-bo-cuc", "Ba bố cục junk journal: kiểu chữ Z, kiểu một món to ở giữa và món nhỏ quây quanh, kiểu chia bốn ô mỗi ô một chuyện", 1200, 560)}
{ds("<b>Chữ Z:</b> hợp khi có 4 đến 5 món cỡ gần bằng nhau.", "<b>Một món to ở giữa:</b> hợp khi có một tấm hình hoặc hóa đơn dài.", "<b>Chia ô:</b> hợp khi bạn muốn gom cả tuần vào một trang.")}
<h2>Ý tưởng junk journal cho dịp Tết</h2>
{ds("Một trang chỉ dán bao lì xì, ghi ai cho và họ chúc gì.", "Trang “về nhà”: vé xe, nhãn bánh mứt, một cánh mai ép khô.", "Trang tờ lịch: dán tờ lịch ngày 29 tháng Chạp, viết chuyện đêm giao thừa.", 'Trang “gửi mình năm sau”, làm chung với bài <a href="/bai-viet/thu-gui-ban-than-1-nam-sau/">viết thư gửi bản thân 1 năm sau</a>.', 'Trang mong muốn cho 2027, xem thêm <a href="/bai-viet/vision-board-2027/">cách làm vision board</a>.')}
<h2>Câu mở đầu khi bí chữ</h2>
{ds("Hôm nay mình giữ lại mẩu giấy này vì...", "Bữa đó trời..., mình đi với...", "Món này chắc không ai giữ, trừ mình.", "Nếu chỉ nhớ một chuyện trong ngày, mình chọn...")}
<h2>Shop có món nào dán vô sổ được?</h2>
<p>[[sp:{BAO}|Bao thư trắng A6]] giá <b>[[gia:{BAO}]]</b>, dán mặt sau vào trang là có ngay cái túi bí mật đựng vé. [[sp:{THE}|Thẻ lời chúc may mắn]] giá <b>[[gia:{THE}]]</b> làm món chính cho trang. [[sp:{BMN}|Bookmark nhựa cứng]] giá <b>[[gia:{BMN}]]</b> để đánh dấu trang đang làm dở. {GIA}</p>
<p>Có mớ vé cũ mà chưa biết bắt đầu từ đâu, bạn chụp gửi shop: “Shop ơi, mình có mấy món này, dán sao cho đẹp?”. Shop góp ý bố cục cho bạn.</p>
{NHAN("Gửi hình cho shop góp ý")}""",
  [("Junk journaling là gì?", "Là việc làm junk journal: gom giấy vụn trong ngày như vé, hóa đơn, bao bì, dán vào sổ và viết thêm vài dòng kỷ niệm."),
   ("Không biết vẽ có làm junk journal được không?", "Được. Bạn chỉ xé, dán và viết. Lệch hay nhăn một chút lại ra chất riêng."),
   ("Làm junk journal tốn bao nhiêu tiền?", "Gần như không tốn nếu bạn có sẵn sổ và keo. Phần chính là giấy bạn đã có trong nhà."),
   ("Junk journal stickers lấy ở đâu?", "Cắt hình từ bao bì, thiệp cũ, tem trái cây là có sticker miễn phí. Muốn đẹp hơn thì mua thêm băng keo giấy."),
   ("Sổ dán nhiều bị phồng phải làm sao?", "Dán cách một trang, cắt bớt vài trang trắng ở giữa, hoặc dùng sổ gáy lò xo rồi buộc dây bên ngoài.")])
junk.update(ngay="2027-01-01", img=BMN, chum="thu-postcard", nho="images/hot/junk-journal-la-gi-nho.jpg", anh=("images/hot/junk-journal-la-gi.jpg",) + junk["anh"][1:],
  tk=["junk journal là gì", "junk journaling là gì", "junk journal ideas", "junk journal stickers", "cách làm junk journal", "junk journal cho người mới"])
BAI_JUNK = [junk]
