"""5 bài Tết 2027 cho người trẻ và cha mẹ có con sinh từ 2025. Nối vào BAI_TET trong tao_trang.py. Hình: anh-bai-tet/ve_tre.py.
Mốc đã tra: Tết 2026 là 17/2/2026, Tết 2027 là 6/2/2027, nên bé sinh 17/2/2026 đến 5/2/2027 là tuổi Bính Ngọ và đón Tết đầu tiên năm 2027.
Thế hệ Beta: sinh 2025 đến 2039, theo McCrindle. An toàn cho bé: BV Tâm Anh, Vinmec. Lừa đảo lì xì: Nhân Dân, Tuổi Trẻ."""
from noi_dung_tet import b, ds, THIEP
FB = "https://www.facebook.com/buoitruahe.shop"
N = lambda u, t: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def m(t, mo, *c): return f"<h3>{t}</h3><p>{mo}</p>{ds(*c)}"
def khung(*c): return "<blockquote>" + "<br>".join(c) + "</blockquote>"
def bang(dau, *hang): return '<table class="xuong"><thead><tr>' + "".join(f"<th>{x}</th>" for x in dau) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{x}</td>" for x in h) + "</tr>" for h in hang) + "</tbody></table>"

BAI_TET_TRE = [
# ---------- 1 ----------
b("tet-dau-tien-cua-be", "Tết đầu tiên của bé", "Tết đầu tiên của bé 2027: chuẩn bị gì, chúc gì?",
  "Tết đầu tiên của bé 2027: chuẩn bị gì, chúc gì, giữ kỷ niệm thế nào?",
  "Tết đầu tiên của bé năm 2027: bé tuổi gì, mang gì khi về quê, 20 lời chúc và caption, 6 cách giữ kỷ niệm và những điều cần tránh cho bé dưới 1 tuổi.",
  "Tết 2027 là Tết đầu tiên của các bé sinh từ 17/2/2026 đến 5/2/2027, đều là tuổi Bính Ngọ, con Ngựa. Ba mẹ cần lo ba việc: giữ nếp ăn ngủ của bé, tránh món dễ hóc và mật ong, rồi lưu lại một kỷ niệm nhỏ. Bài này có danh sách mang theo, lịch một ngày Tết, 20 lời chúc và caption để dùng ngay.",
  "Em bé cười trong chiếc yếm đỏ, bên cạnh là bao lì xì và hoa mai, minh họa Tết đầu tiên của bé",
  "<h2>Bé nhà mình đón Tết 2027 là tuổi con gì, mấy tuổi?</h2>" +
  bang(("Bé sinh trong khoảng", "Tuổi con giáp", "Tuổi mụ năm 2027"), ("29/1/2025 đến 16/2/2026", "Ất Tỵ, con Rắn", "3 tuổi"), ("17/2/2026 đến 5/2/2027", "Bính Ngọ, con Ngựa", "2 tuổi"), ("Từ 6/2/2027", "Đinh Mùi, con Dê", "1 tuổi")) +
  f"""<p>Tuổi con giáp đổi vào mùng Một Tết, không đổi vào ngày 1 tháng 1. Bé sinh đầu tháng 2 thì nên xem kỹ ngày. Lịch đầy đủ có ở bài <a href="/bai-viet/tet-2027-la-ngay-nao/">Tết 2027 là ngày nào</a>.</p>
<p>Các bé này còn được gọi là <b>thế hệ Beta</b>. Công ty nghiên cứu McCrindle của Úc dùng tên này cho {N("https://mccrindle.com.au/article/topic/generation-beta/generation-beta-defined/", "trẻ sinh từ 2025 đến 2039")}.</p>
<h2>Danh sách mang theo khi đưa bé về quê ăn Tết</h2>
""" + ds("<b>Giấy tờ:</b> giấy khai sinh hoặc bản sao, thẻ bảo hiểm y tế, sổ tiêm.", "<b>Ăn uống:</b> đồ ăn quen của bé, bình, muỗng, yếm. Mang dư một ngày phòng khi kẹt xe.", "<b>Ngủ:</b> chăn hoặc món đồ bé hay ôm, để chỗ lạ vẫn có mùi quen.", "<b>Mặc:</b> áo nhiều lớp mỏng, nón, vớ. Một bộ áo dài hoặc yếm đỏ để chụp ảnh, mặc ít phút rồi thay.", "<b>Sức khỏe:</b> nhiệt kế, thuốc bác sĩ đã kê cho bé, số điện thoại nơi khám gần quê.") +
  "<h2>Một ngày Tết vừa sức với bé</h2>" + bang(("Lúc", "Nên làm", "Nên tránh"), ("Sáng", "Đi chúc Tết một nhà, lúc bé vừa ngủ dậy và ăn no", "Đi liền ba, bốn nhà"), ("Trưa", "Về chỗ yên cho bé ngủ đúng giờ", "Để bé ngủ cạnh loa hát"), ("Chiều", "Chụp ảnh với ông bà, chơi trong nhà", "Truyền tay bé qua nhiều người khi bé đã mệt"), ("Tối", "Tắm, đọc truyện, đi ngủ như ở nhà", "Đánh thức bé để đón giao thừa")) +
  f"""<h2>Tết này bé dưới 1 tuổi cần tránh gì?</h2>
<ul><li><b>Mật ong:</b> không cho bé dưới 1 tuổi ăn, kể cả bánh có mật ong, vì {N("https://www.vinmec.com/vi/tin-tuc/thong-tin-suc-khoe/nhi/co-nen-cho-tre-uong-mat-ong-vao-sang-som/", "nguy cơ ngộ độc")}. Đọc nhãn bánh kẹo trước khi đưa bé.</li>
<li><b>Hạt và kẹo cứng:</b> hạt dưa, đậu phộng, mứt cứng, thạch tròn đều dễ làm bé hóc. Để khay mứt trên cao.</li>
<li><b>Đồng xu, pin tròn, hoa giả rời cánh:</b> cất trước khi thả bé xuống sàn.</li>
<li><b>Tiếng pháo, loa lớn, khói nhang:</b> cho bé ở phòng khác.</li>
<li><b>Hôn bé:</b> nhờ người lớn rửa tay, người đang ho sốt thì đứng chào từ xa.</li></ul>
<p>Nếu bé hóc, đừng lấy tay móc trong miệng vì có thể đẩy vật vào sâu hơn. {N("https://tamanhhospital.vn/tin-tuc/xu-tri-va-phong-ngua-hoc-di-vat-duong-tho-cho-tre-ngay-tet/", "Bệnh viện Tâm Anh có hướng dẫn xử trí")}, ba mẹ nên đọc trước Tết. Bé có bệnh nền hoặc sinh non thì hỏi bác sĩ của bé trước khi đi xa. Bài này không thay lời khuyên của bác sĩ.</p>
<h2>20 lời chúc và caption Tết đầu tiên của bé</h2>""" +
  m("Ba mẹ chúc con", "Viết vào thiệp, để dành con lớn đọc.", "Tết đầu tiên của con, ba mẹ chỉ mong con ăn ngoan, ngủ ngon.", "Chúc con năm mới cười nhiều hơn khóc, và ba mẹ được ngủ nhiều hơn.", "Cảm ơn con đã đến, nhà mình năm nay có thêm một cái chén nhỏ.", "Mong con lớn chậm thôi, để ba mẹ kịp nhớ hết.", "Chúc con mạnh khỏe, hiền lành và luôn có người ôm.") +
  m("Ông bà, cô chú chúc bé", "Ngắn, dễ viết lên bao lì xì.", "Chúc con hay ăn chóng lớn, năm sau tự chạy ra khoanh tay chúc Tết.", "Mừng cháu bà tuổi mới, mau biết gọi bà nha.", "Chúc bé ngoan, ngủ một giấc tới sáng cho ba mẹ nhờ.", "Lì xì này ba mẹ giữ giùm, có ghi sổ đàng hoàng.", "Chúc cả nhà nhỏ năm mới bình an, đủ đầy tiếng cười.") +
  m("Caption đăng ảnh bé", "Muốn kín đáo, bạn chụp từ sau lưng hoặc chỉ chụp bàn tay.", "Tết đầu tiên. Quà lớn nhất nhà năm nay nặng tám ký.", "Áo dài mặc được đúng ba phút, may mà kịp chụp.", "Năm ngoái hai người, năm nay ba người và một núi tã.", "Con chưa biết Tết là gì, nhưng cả nhà vì con mà có Tết.", "Nhận lì xì chuyên nghiệp: nắm chặt, không trả.") +
  m("Bé “tự” chúc ông bà", "Ba mẹ viết giùm bằng giọng của bé.", "Con chưa biết nói, con cười một cái thay lời chúc Tết nha ông bà.", "Con chúc ông bà khỏe để bế con thêm mấy năm nữa.", "Năm nay con nặng hơn rồi, ông tập tay trước nha.", "Con để dành cho bà một cái ôm và một vệt nước miếng.", "Chúc ông bà năm mới vui, có con là khỏi lo buồn.") +
  f"""<h2>6 cách giữ kỷ niệm Tết đầu tiên của bé</h2>
<ol><li><b>Lá thư cho con năm 18 tuổi:</b> viết một trang, bỏ <a href="/san-pham/bao-thu-trang-a6/">bao thư</a>, ghi ngoài bìa “Mở vào Tết 2045”.</li>
<li><b>In dấu tay lên thiệp:</b> dùng màu dành cho trẻ nhỏ, lau tay bé ngay sau đó.</li>
<li><b>Một ảnh, một chỗ ngồi:</b> năm nào cũng chụp ở đúng chiếc ghế đó để thấy con lớn.</li>
<li><b>Hộp Tết:</b> cất bao lì xì đầu tiên, chiếc vớ nhỏ, tờ lịch mùng Một.</li>
<li><b>Ghi âm:</b> tiếng ông bà gọi tên bé. Sau này món này rất quý.</li>
<li><b>Thiệp của bé gửi ông bà:</b> chọn ảnh, ghi tên bé rồi {THIEP}, gửi qua Zalo.</li></ol>""",
  [("Bé sinh năm 2026 là tuổi con gì?", "Bé sinh từ 17/2/2026 đến 5/2/2027 là tuổi Bính Ngọ, con Ngựa. Bé sinh từ 1/1 đến 16/2/2026 vẫn là tuổi Ất Tỵ, con Rắn."),
   ("Tết đầu tiên của bé cần chuẩn bị gì?", "Giấy tờ, thẻ bảo hiểm y tế, đồ ăn quen, đồ ngủ quen, áo nhiều lớp, nhiệt kế và số điện thoại nơi khám gần chỗ về ăn Tết."),
   ("Bé dưới 1 tuổi ăn bánh chưng, mứt Tết được không?", "Mứt, hạt, kẹo cứng dễ gây hóc nên không cho bé dưới 1 tuổi ăn, món có mật ong cũng vậy. Bánh chưng dẻo dính và nhiều gia vị, tốt nhất ba mẹ hỏi bác sĩ của bé trước."),
   ("Lì xì của bé nên làm gì?", "Ba mẹ ghi lại từng khoản và gửi riêng cho bé, hoặc mua sách. Ghi sổ thì sau này con hỏi, ba mẹ có câu trả lời."),
   ("Có nên đăng ảnh bé lên mạng dịp Tết?", "Tùy ba mẹ. Nếu đăng, đừng để lộ tên đầy đủ, ngày sinh, địa chỉ nhà và để chế độ chỉ bạn bè xem.")]),

# ---------- 2 ----------
b("ke-chuyen-tet-cho-be", "Kể chuyện Tết cho bé", "Kể chuyện Tết cho bé: 6 truyện ngắn, dễ kể",
  "Kể chuyện Tết cho bé: 6 truyện ngắn trước giờ ngủ, có câu hỏi trò chuyện",
  "6 truyện Tết ngắn cho bé: bánh chưng bánh giầy, ông Táo, cây nêu, dưa hấu, hoa đào và truyện mới “Dê con đi tìm Tết”. Mỗi truyện kể trong 2 đến 3 phút.",
  "Muốn kể cho bé nghe Tết là gì, bạn chọn một truyện dưới đây: sự tích bánh chưng bánh giầy, ông Táo, cây nêu, dưa hấu, hoa đào, và truyện “Dê con đi tìm Tết” do Buổi Trưa Hè viết cho năm Đinh Mùi 2027. Mỗi truyện kể khoảng 2 đến 3 phút, có câu hỏi để bé trò chuyện và một việc nhỏ để làm cùng nhau.",
  "Cuốn sách mở có bánh chưng, hoa mai và chú dê con, minh họa kể chuyện Tết cho bé",
  "<h2>Chọn truyện theo tuổi của bé</h2>" + bang(("Tuổi", "Truyện hợp", "Cách kể"), ("Dưới 2 tuổi", "Dê con đi tìm Tết", "Kể thật chậm, giả tiếng con vật"), ("2 đến 4 tuổi", "Bánh chưng, dưa hấu", "Chỉ vào đồ thật trong nhà"), ("4 đến 6 tuổi", "Cây nêu, hoa đào", "Cho bé đóng một vai"), ("Từ 6 tuổi", "Ông Táo, cả 6 truyện", "Để bé kể lại cho ông bà")) +
  """<h2>Tết là gì? Câu trả lời ngắn cho bé</h2>
<p>Bạn có thể nói: “Tết là lúc năm cũ về nhà ngủ, năm mới thức dậy. Cả nhà mình dọn dẹp, nấu món ngon, mặc áo đẹp, về thăm ông bà và chúc nhau điều tốt lành.” Với bé dưới 3 tuổi, chỉ cần câu đầu là đủ.</p>
<h2>1. Sự tích bánh chưng, bánh giầy</h2>
<p>Ngày xưa, vua Hùng muốn chọn người nối ngôi. Vua bảo các hoàng tử: “Ai dâng món quý nhất để cúng tổ tiên, ta truyền ngôi cho.” Người lên rừng tìm nấm lạ, người xuống biển tìm ngọc trai.</p>
<p>Lang Liêu nghèo, chỉ quen cấy lúa. Đêm ấy chàng mơ thấy một vị thần nói: “Không gì quý bằng hạt gạo, vì gạo nuôi con người.” Tỉnh dậy, chàng lấy nếp gói thành chiếc bánh vuông có đậu, có thịt, rồi giã xôi làm chiếc bánh tròn trắng mịn.</p>
<p>Vua nếm, gật đầu: bánh vuông như mặt đất, bánh tròn như bầu trời. Lang Liêu được nối ngôi. Từ đó, Tết đến nhà nhà gói bánh.</p>
""" + ds("<b>Hỏi bé:</b> Con thích bánh vuông hay bánh tròn? Vì sao hạt gạo lại quý?", "<b>Làm cùng nhau:</b> gấp một chiếc “bánh chưng” bằng giấy xanh, buộc dây đỏ.") +
  """<h2>2. Sự tích ông Táo về trời</h2>
<p>Trong bếp nhà nào cũng có các vị thần Bếp trông lửa: hai ông và một bà. Cả năm, các vị ngồi yên bên bếp, thấy hết mọi chuyện: ai rửa chén, ai nhường em, ai bỏ mứa cơm.</p>
<p>Đến 23 tháng Chạp, cả nhà thả cá chép. Cá hóa rồng, chở ông Táo bay lên trời. Ông kể cho Ngọc Hoàng nghe chuyện dưới nhà mình. Đêm giao thừa, ông lại về, tiếp tục giữ cho bếp luôn ấm.</p>
<p>Truyện gốc có đoạn ba người chết trong lửa vì thương nhau. Bé nhỏ thì bạn bỏ đoạn này, đợi con lớn hơn hãy kể. Năm nay 23 tháng Chạp là thứ Bảy 30/1/2027.</p>
""" + ds("<b>Hỏi bé:</b> Năm nay ông Táo sẽ kể chuyện gì tốt về con?", "<b>Làm cùng nhau:</b> vẽ con cá chép, cho bé tô vảy.") +
  """<h2>3. Sự tích cây nêu ngày Tết</h2>
<p>Ngày xưa Quỷ chiếm hết đất, bắt người làm ruộng thuê. Năm đầu Quỷ đòi phần ngọn, để phần gốc cho người. Người bèn trồng khoai, được cả đống củ. Năm sau Quỷ đòi phần gốc, người trồng lúa. Lần nào Quỷ cũng chỉ được lá và rạ.</p>
<p>Đức Phật giúp người mua một mảnh đất chỉ rộng bằng bóng chiếc áo. Áo treo lên ngọn tre, tre cao dần, cao dần, bóng áo phủ khắp ruộng đồng. Quỷ phải chạy ra biển.</p>
<p>Mỗi năm Tết đến, Quỷ được phép về thăm đất cũ. Người ta dựng cây nêu, treo chuông leng keng, để Quỷ biết nhà này có chủ mà không vào.</p>
""" + ds("<b>Hỏi bé:</b> Nếu là con, con trồng cây gì để thắng Quỷ?", "<b>Làm cùng nhau:</b> lấy ống hút làm cây nêu, treo chuông nhỏ.") +
  """<h2>4. Sự tích quả dưa hấu</h2>
<p>Mai An Tiêm được vua Hùng yêu quý. Chàng hay nói: “Mọi thứ có được đều nhờ tay mình làm ra.” Có người mách, vua giận, đưa cả nhà chàng ra một hòn đảo vắng.</p>
<p>Một hôm, đàn chim bay qua, nhả xuống mấy hạt đen. An Tiêm gieo thử, hạt mọc dây, ra quả vỏ xanh, ruột đỏ, ngọt và mát. Chàng khắc tên lên vỏ rồi thả quả theo sóng.</p>
<p>Quả trôi vào đất liền, đến tay vua. Vua ăn thử, hiểu ra và đón cả nhà về. Vì vậy ngày Tết, nhiều nhà chưng dưa hấu trên bàn.</p>
""" + ds("<b>Hỏi bé:</b> Con muốn khắc chữ gì lên quả dưa?", "<b>Làm cùng nhau:</b> dán giấy đỏ hình chữ “Tết” lên vỏ dưa.") +
  """<h2>5. Sự tích hoa đào ngày Tết</h2>
<p>Trên núi có một cây đào rất to. Hai vị thần tốt bụng là Trà và Uất Lũy sống trên cây, canh cho dân làng ngủ yên. Bọn quỷ sợ hai vị, nên sợ luôn cả cành đào.</p>
<p>Cuối năm, hai vị phải về trời họp. Dân làng lo quỷ tới, bèn bẻ cành đào cắm trong nhà. Quỷ thấy hoa hồng hồng, tưởng thần vẫn còn ở đó, bỏ chạy hết. Từ đó nhà nhà cắm hoa đào ngày Tết. Trong Nam trời nóng, nhiều nhà chưng hoa mai vàng.</p>
""" + ds("<b>Hỏi bé:</b> Nhà mình chưng hoa màu gì?", "<b>Làm cùng nhau:</b> chấm ngón tay vào màu, in thành năm cánh hoa.") +
  """<h2>6. Dê con đi tìm Tết</h2>
<p><i>Truyện do Buổi Trưa Hè viết cho năm Đinh Mùi 2027.</i></p>
<p>Dê con nghe mẹ nói: “Tết sắp tới rồi.” Dê con chưa thấy Tết bao giờ, bèn đội chiếc nón lá nhỏ, ra ngõ đi tìm.</p>
<p>“Bác Trâu ơi, Tết ở đâu ạ?” Bác Trâu đang chở lá dong: “Ừm… Tết ở trong nồi bánh nhà bác.” Dê con ghé mũi. Thơm quá, nhưng Dê con thấy hình như còn thiếu.</p>
<p>“Cô Mèo ơi, Tết ở đâu ạ?” Cô Mèo đang lau cửa sổ: “Meo… Tết ở trong nắng này nè.” Dê con sờ vào nắng. Ấm quá, mà hình như vẫn thiếu.</p>
<p>“Bà Gà ơi, Tết ở đâu ạ?” Bà Gà đang xếp áo mới cho mười đứa cháu: “Cục tác… Tết ở trong túi áo đó con.” Dê con thò tay vào túi, thấy một hạt bí. Vui quá, mà sao vẫn thiếu.</p>
<p>Trời tối, Dê con về tới ngõ. Mẹ đứng ở cửa, đèn trong nhà vàng ươm. Cả nhà đang chờ, chưa ai ăn miếng nào. Mẹ ôm Dê con: “Con về rồi, giờ mới là Tết.”</p>
<p>À, thì ra Tết ở đây. Dê con cười, be be một tiếng, rồi ngủ khò.</p>
""" + ds("<b>Hỏi bé:</b> Con nghĩ Tết ở đâu trong nhà mình?", "<b>Làm cùng nhau:</b> mỗi người vẽ một thứ “có Tết” rồi dán lên tường.") +
  """<h2>Mẹo kể chuyện để bé chịu nghe</h2>
<ol><li>Tắt ti vi, để một ngọn đèn vàng.</li><li>Kể bằng lời của bạn, quên một đoạn cũng không sao.</li><li>Dừng trước câu hay nhất rồi hỏi: “Con đoán xem?”</li><li>Bé đòi nghe lại truyện cũ thì cứ kể lại, bé đang học đó.</li><li>Nhờ ông bà kể qua điện thoại nếu Tết này không về được.</li></ol>
<p>Kể xong, cho bé chơi <a href="/bai-viet/tro-choi-ngay-tet/">trò chơi ngày Tết</a> hoặc làm <a href="/bai-viet/trang-tri-tet-bang-giay/">đồ trang trí bằng giấy</a>. Các truyện 1 đến 5 là truyện dân gian, mỗi vùng kể hơi khác nhau, ở đây được kể lại ngắn cho bé.</p>""",
  [("Kể cho bé 3 tuổi nghe Tết là gì thế nào?", "Nói ngắn: “Tết là lúc năm mới thức dậy, cả nhà mặc áo đẹp, ăn món ngon và về thăm ông bà.” Sau đó chỉ vào bánh, hoa, bao lì xì thật."),
   ("Truyện Tết nào ngắn nhất để kể trước giờ ngủ?", "“Dê con đi tìm Tết” kể khoảng 2 phút, nhịp chậm, kết thúc bằng cảnh ngủ nên hợp giờ đi ngủ."),
   ("Truyện ông Táo có buồn quá với bé không?", "Truyện gốc có đoạn ba nhân vật mất trong lửa. Với bé nhỏ, bạn chỉ kể phần ông Táo cưỡi cá chép về trời."),
   ("Tết 2027 là năm con gì?", "Năm Đinh Mùi, con Dê, bắt đầu từ thứ Bảy 6/2/2027."),
   ("Có được in truyện này ra cho lớp học không?", "Được, bạn dùng kể cho con hoặc trong lớp mầm non thoải mái. Truyện “Dê con đi tìm Tết” xin ghi kèm tên Buổi Trưa Hè.")]),

# ---------- 3 ----------
b("tra-loi-cau-hoi-ngay-tet", "Trả lời câu hỏi khó ngày Tết", "Bao giờ lấy chồng? 40 câu trả lời khéo ngày Tết",
  "“Bao giờ lấy chồng?”, “Lương bao nhiêu?”: 40 cách trả lời câu hỏi khó ngày Tết",
  "40 câu trả lời khéo cho câu hỏi ngày Tết: bao giờ lấy chồng, lấy vợ, lương bao nhiêu, bao giờ có con, học giỏi không. Chia theo kiểu lễ phép, hài hước, giữ ranh giới.",
  "Khi bị hỏi “Bao giờ lấy chồng?” hay “Lương tháng bao nhiêu?” ngày Tết, cách dễ nhất là ba bước: cảm ơn vì đã quan tâm, trả lời một câu ngắn không có số liệu, rồi hỏi lại người ấy một chuyện vui. Ví dụ: “Dạ con cảm ơn cô, có tin vui con báo cô đầu tiên. Mai nhà cô năm nay nở đẹp không ạ?” Dưới đây là 40 câu cho 8 tình huống.",
  "Hai bong bóng lời thoại “Bao giờ cưới?” và “Dạ, sắp ạ!” cạnh dĩa hạt dưa, minh họa trả lời câu hỏi ngày Tết",
  """<h2>Công thức 3 bước trả lời mọi câu hỏi khó ngày Tết</h2>
<ol><li><b>Đón nhận:</b> “Dạ con cảm ơn bác đã hỏi thăm.” Câu này làm không khí dịu xuống.</li>
<li><b>Trả lời ngắn:</b> một câu, không giải thích dài, không đưa con số.</li>
<li><b>Chuyển chuyện:</b> hỏi lại về vườn cây, món ăn, chuyến đi, con cháu của người ấy.</li></ol>
""" + bang(("Người hỏi", "Kiểu trả lời nên dùng", "Tránh"), ("Ông bà, người lớn tuổi", "Lễ phép, có hẹn", "Nói đùa quá đà"), ("Cô chú, họ hàng xa", "Ngắn rồi chuyển chuyện", "Kể chi tiết đời riêng"), ("Anh chị em, bạn bè", "Hài hước", "Đùa vào nỗi buồn của họ"), ("Người hỏi đi hỏi lại", "Giữ ranh giới, nói nhẹ", "Cãi nhau giữa bàn tiệc")) +
  "<h2>40 câu trả lời theo từng câu hỏi</h2>" +
  m("Bao giờ lấy chồng? Bao giờ lấy vợ?", "Câu này rất hay gặp, nên chuẩn bị sẵn hai câu.", "Dạ có tin vui con báo cô đầu tiên ạ.", "Dạ con đang chọn kỹ, để cưới một lần cho cô đỡ tốn tiền mừng.", "Dạ con cũng đang chờ người ta hỏi con câu đó.", "Con thấy mình đang vui, khi nào gặp đúng người con sẽ dắt về chào bác.", "Dạ năm nay con xin nghỉ câu này, sang năm con trả lời bù.") +
  m("Có người yêu chưa?", "Có mà chưa muốn nói thì trả lời lửng.", "Dạ con có người thương rồi, là mẹ con.", "Dạ đang trong giai đoạn thử nghiệm, chưa công bố ạ.", "Con chưa, cô có ai hiền thì nhớ con nha.", "Dạ chuyện này con xin giữ riêng một chút ạ.", "Con đang yêu công việc, nó cũng hay giận lắm.") +
  m("Lương tháng bao nhiêu? Thưởng Tết nhiều không?", "Không cần nói số. Nói đủ sống là được.", "Dạ đủ ăn, đủ về quê và đủ lì xì cho mấy đứa nhỏ ạ.", "Dạ công ty con dặn giữ kín chuyện lương ạ.", "Con vẫn đang cố gắng, năm nay đỡ hơn năm ngoái rồi chú.", "Lương con như mưa rào, tới nhanh mà đi cũng nhanh.", "Dạ nhiều hay ít con cũng tiêu hết ở chợ Tết rồi.") +
  m("Bao giờ có con? Bao giờ sinh đứa nữa?", "Đây là chuyện riêng, có thể là nỗi buồn. Bạn có quyền không trả lời.", "Dạ tụi con để tự nhiên ạ.", "Dạ khi nào có tin, tụi con báo cả nhà liền.", "Tụi con xin giữ chuyện này cho hai đứa ạ, cảm ơn cô đã thương.", "Đứa này còn chưa chịu ngủ trưa, con chưa dám tính tiếp.", "Dạ chuyện này hơi khó nói, mình nói chuyện khác nha bác.") +
  m("Học có giỏi không? Thi được mấy điểm?", "Dành cho học sinh, sinh viên. Ba mẹ cũng có thể đỡ lời giúp con.", "Dạ con đang cố gắng ạ, môn con thích nhất là …", "Dạ điểm con lên xuống như bậc thang, mà con vẫn đang leo ạ.", "Con học được một món mới là nấu cơm, để con mời bác thử.", "Dạ Tết con cho sách vở nghỉ, ra giêng con học tiếp ạ.", "Con chưa giỏi nhưng con không bỏ cuộc ạ.") +
  m("Sao mập vậy? Sao ốm vậy?", "Lời chê ngoại hình không cần đáp trả, chỉ cần khép lại.", "Dạ con khỏe là con mừng rồi ạ.", "Tại bánh mẹ con gói ngon quá đó cô.", "Dạ Tết mà, ra giêng tính ạ.", "Con thấy vừa vặn với con rồi cô ơi.", "Dạ mình đừng nói chuyện cân nặng nha cô, ăn miếng mứt cho ngọt giọng.") +
  m("Bao giờ mua nhà, mua xe?", "Hợp với câu trả lời đùa nhẹ.", "Dạ con mua được cái chìa khóa rồi, còn thiếu cái nhà.", "Dạ con đang để dành, giờ được cánh cửa ạ.", "Xe buýt đón con mỗi ngày, có tài xế riêng đó chú.", "Khi nào tân gia con mời chú ngồi mâm đầu.", "Dạ con đi từng bước nhỏ, chắc mà vui ạ.") +
  m("Con người ta thì … còn con thì sao?", "So sánh làm ai cũng mệt. Khen người kia rồi thôi.", "Dạ bạn ấy giỏi thật, con mừng cho bạn ạ.", "Mỗi người một đường, con vẫn đang đi đường của con.", "Dạ con cũng là con người ta của nhà khác đó bác.", "Con không bằng bạn, mà con về ăn Tết đủ ngày nè.", "Dạ để con ghi vào mục tiêu năm mới ạ.") +
  """<h2>Khi người hỏi không chịu dừng</h2>
<ul><li>Nói thẳng mà nhẹ: “Con biết bác thương con, mà câu này con không muốn trả lời ạ.”</li>
<li>Đứng dậy làm một việc: rót trà, gọt trái cây, dắt em nhỏ ra sân.</li>
<li>Nhờ đồng minh: dặn trước ba mẹ hoặc anh chị đỡ lời giúp.</li>
<li>Thấy mình buồn thật sự thì ra ngoài một lát. Không ai phải cười cho đủ mâm.</li></ul>
<h2>Nếu bạn là người đi hỏi: hỏi gì cho vui?</h2>
""" + ds("“Năm qua chuyện gì làm con vui nhất?”", "“Dạo này con đang mê món gì, phim gì?”", "“Tết này con muốn ăn món nào, bác nấu?”", "“Có chuyện gì cần bác phụ một tay không?”") +
  f"""<p>Ngại nói trực tiếp thì viết. Một tấm thiệp trao tay cho ông bà nói được nhiều hơn một câu đùa giữa bàn đông người. Bạn xem <a href="/bai-viet/loi-chuc-tet-2027/">40 lời chúc Tết theo người nhận</a>, hoặc {THIEP}.</p>""",
  [("Trả lời câu “Bao giờ lấy chồng?” thế nào cho lễ phép?", "Nói: “Dạ con cảm ơn cô, có tin vui con báo cô đầu tiên ạ”, rồi hỏi lại cô một chuyện khác."),
   ("Bị hỏi lương ngày Tết thì nói sao?", "Không cần nói số. Ví dụ: “Dạ đủ ăn, đủ về quê và đủ lì xì cho mấy đứa nhỏ ạ.”"),
   ("Không trả lời có bị coi là vô lễ không?", "Không, nếu bạn cảm ơn trước và giữ giọng nhẹ. “Chuyện này con xin giữ riêng ạ” là một câu lễ phép."),
   ("Nên tránh hỏi người trẻ điều gì ngày Tết?", "Nên tránh chuyện cưới hỏi, con cái, lương, cân nặng và so sánh với người khác. Hãy hỏi điều làm họ vui trong năm qua."),
   ("Làm sao để ông bà không giận khi mình đùa?", "Với người lớn tuổi, dùng câu lễ phép có hẹn thay vì câu hài hước. Để dành câu đùa cho anh chị em và bạn bè.")]),

# ---------- 4 ----------
b("li-xi-chuyen-khoan", "Lì xì chuyển khoản", "Lời nhắn lì xì chuyển khoản: 40 câu hay, hài hước",
  "Lời nhắn lì xì chuyển khoản Tết 2027: 40 câu ngắn, hài hước và cách lì xì online an toàn",
  "40 lời nhắn lì xì chuyển khoản Tết 2027 ngắn gọn, hài hước cho ba mẹ, em nhỏ, bạn bè, người yêu, nhân viên. Kèm số tiền ý nghĩa và cách tránh lừa đảo.",
  "Lời nhắn lì xì chuyển khoản nên gọn trong khoảng 10 chữ, có tên người nhận và một lời chúc, ví dụ: “Mừng tuổi Na, chúc em ngủ đủ giấc”. Ghi kèm chữ “lì xì” để người nhận biết đây là tiền mừng. Dưới đây là 40 câu ngắn cho Tết 2027, gợi ý số tiền có ý nghĩa và năm điều cần nhớ để không bị lừa.",
  "Điện thoại hiện bao lì xì đỏ và dòng chữ Mừng tuổi, minh họa lì xì chuyển khoản Tết 2027",
  "<h2>Lì xì chuyển khoản hay lì xì bao giấy?</h2>" + bang(("Trường hợp", "Nên chọn", "Lý do"), ("Ông bà, trẻ nhỏ gặp mặt", "Bao giấy", "Có cái cầm trên tay, vui hơn"), ("Ba mẹ, anh em ở xa", "Chuyển khoản và gọi điện", "Nhanh, còn nghe được giọng nhau"), ("Bạn bè, đồng nghiệp", "Chuyển khoản số nhỏ", "Vui là chính"), ("Sếp, khách hàng", "Thiệp hoặc lời chúc", "Chuyển tiền dễ gây khó xử")) +
  "<h2>40 lời nhắn lì xì chuyển khoản</h2><p>Câu nào cũng ngắn để vừa ô nội dung. Một số ứng dụng bỏ dấu hoặc cắt bớt chữ, bạn xem lại màn hình trước khi bấm gửi.</p>" +
  m("Gửi ba mẹ, ông bà", "Ghi rõ ai gửi.", "Con mừng tuổi ba mẹ, chúc nhà mình bình an", "Con biếu mẹ đi chợ Tết", "Mừng tuổi ông bà, chúc ông bà khỏe", "Lì xì ba, ba nhớ mua áo mới", "Tiền này mẹ không được để dành cho con", "Con về trễ, lì xì về trước", "Chúc bà ăn ngon, ngủ ngon", "Con út mừng tuổi cả nhà") +
  m("Gửi em, cháu", "Vui và có chút dặn dò.", "Mừng tuổi Na, chúc em ngủ đủ giấc", "Lì xì cháu, mau ăn chóng lớn", "Nhận lì xì xong nhớ gọi cô", "Tiền mua sách, trà sữa tính sau", "Chúc em thi đâu đậu đó", "Lì xì có điều kiện: ôm bà một cái", "Mẹ con giữ giùm, nhớ ghi sổ", "Chúc bé Bống năm mới hết sún răng") +
  m("Gửi bạn bè", "Số tiền nhỏ, lời nhắn lớn.", "Lì xì bạn già, đừng già thêm", "Đủ một ly trà đá đầu năm", "Chúc mày hết ế, tao đỡ lo", "Lộc đầu năm, cấm trả lại", "Trả nợ năm cũ, trá hình lì xì", "Chúc giàu, giàu rồi nhớ tao", "Tiền tuy ít mà tình không lãi", "Ra giêng nhớ khao lại") +
  m("Gửi người yêu, vợ, chồng", "Ngắn mà vẫn ngọt.", "Lì xì em, còn anh thì tặng luôn", "Mừng tuổi vợ, quỹ đen anh khai rồi đó", "Chúc anh năm mới bớt thức khuya", "Tiền ăn sáng cả tháng Giêng của em", "Năm mới vẫn là hai đứa mình nha", "Lì xì trước, ôm sau", "Chồng nhận xong nhớ rửa chén", "Mừng tuổi người anh thương nhất") +
  m("Gửi nhân viên, đồng nghiệp", "Lịch sự, tránh đùa về lương.", "Lộc đầu năm, cảm ơn em đã cố gắng", "Chúc cả nhóm khai xuân suôn sẻ", "Mừng tuổi anh em, năm mới bình an", "Cảm ơn bạn một năm đồng hành", "Lì xì khai xuân, họp ngắn thôi", "Chúc máy in năm nay không kẹt giấy", "Lộc nhỏ, chúc việc lớn", "Chúc bạn về đúng giờ mỗi ngày") +
  "<h2>Lì xì chuyển khoản bao nhiêu? Số tiền có ý nghĩa</h2>" + bang(("Số tiền", "Hay được hiểu là"), ("6.000₫, 68.000₫, 86.000₫", "Lộc và phát, theo cách đọc số 6, số 8"), ("20.270₫", "Năm 2027, viết liền cho vui"), ("62.027₫", "Mùng Một Tết, ngày 6/2/2027"), ("99.000₫", "Lâu bền"), ("Số tuổi của người nhận × 1.000₫", "Riêng cho người ấy")) +
  f"""<p>Đây là cách chơi con số cho vui, không có quy định nào. Mừng bao nhiêu tùy khả năng của bạn. Chưa biết mừng ai, bạn xem <a href="/bai-viet/li-xi-ngay-tet/">bài về lì xì ngày Tết</a>, có cả câu viết trên bao giấy.</p>
<h2>5 điều để lì xì online không bị lừa</h2>
<p>Dịp Tết hay có tin nhắn giả lì xì. Báo Nhân Dân từng nêu kiểu {N("https://nhandan.vn/ocop/chieu-tro-lua-dao-li-xi-online-dip-tet-nguyen-dan-post943487.html", "giả người quen gửi đường dẫn nhận lì xì hoặc đòi phí kích hoạt")}.</p>
<ol><li><b>Nhận tiền không cần làm gì cả.</b> Ai bắt bấm đường dẫn, nhập mật khẩu hay mã OTP để “nhận lì xì” thì dừng lại.</li>
<li><b>Không đóng phí trước.</b> Lì xì thật không có phí kích hoạt.</li>
<li><b>Không đọc OTP cho ai.</b> {N("https://tuoitre.vn/canh-bao-lua-dao-cong-nghe-cao-gia-tang-tai-tp-hcm-dip-tet-20260211121158897.htm", "Ngân hàng không hỏi mật khẩu, OTP")} qua điện thoại hay tin nhắn.</li>
<li><b>Gọi lại để xác nhận</b> khi người quen bỗng nhắn xin số tài khoản hoặc gửi mã QR lạ.</li>
<li><b>Xem đúng tên người nhận</b> trước khi bấm chuyển. Gửi nhầm thì liên hệ ngân hàng ngay.</li></ol>
<p>Nhớ dặn cả ông bà, vì người lớn tuổi hay được nhắm tới.</p>
<h2>Làm lì xì online bớt khô khan</h2>
<ul><li>Gửi kèm một tấm thiệp có tên người nhận: {THIEP} rồi gửi qua Zalo trước, chuyển tiền sau.</li>
<li>Chuyển đúng lúc giao thừa, hoặc đúng giờ sinh của người ấy.</li>
<li>Quay một đoạn ngắn nói lời chúc. Mười giây là đủ.</li>
<li>Gặp nhau sau Tết thì đưa thêm một <a href="/san-pham/the-loi-chuc-may-man/">thẻ lời chúc nhỏ</a> để có cái giữ lại.</li></ul>""",
  [("Lì xì chuyển khoản ghi nội dung gì?", "Ghi chữ mừng tuổi hoặc lì xì, tên người nhận và một lời chúc ngắn. Ví dụ: “Mừng tuổi Na, chúc em ngủ đủ giấc”."),
   ("Lì xì chuyển khoản có bất lịch sự không?", "Không, nếu người nhận ở xa và bạn gọi điện hoặc nhắn lời chúc kèm theo. Gặp mặt ông bà, trẻ nhỏ thì nên dùng bao giấy."),
   ("Nên chuyển lì xì lúc nào?", "Từ sau giao thừa đến hết mùng Ba là hợp nhất. Tết 2027, giao thừa là đêm thứ Sáu 5/2 và mùng Một là thứ Bảy 6/2."),
   ("Nhận được đường dẫn “nhận lì xì” có nên bấm không?", "Không. Người gửi thật chỉ cần số tài khoản của bạn, bạn không phải bấm gì hay nhập OTP. Hãy gọi hỏi lại người gửi."),
   ("Số tiền lì xì nào có ý nghĩa cho năm 2027?", "Nhiều người chọn 68.000₫, 86.000₫ vì số 6 và số 8, hoặc chơi số 20.270₫ cho năm 2027.")]),

# ---------- 5 ----------
b("dung-ai-viet-loi-chuc-tet", "Dùng AI viết lời chúc Tết", "Dùng AI viết lời chúc Tết: 12 câu lệnh mẫu",
  "Dùng AI viết lời chúc Tết 2027: 12 câu lệnh mẫu để không bị sáo rỗng",
  "Cách dùng AI viết lời chúc Tết 2027 nghe như chính bạn viết: công thức câu lệnh 5 phần, 12 câu lệnh mẫu để chép, ví dụ trước và sau, điều không nên nhập.",
  "Muốn AI viết lời chúc Tết không sáo rỗng, câu lệnh phải có năm phần: gửi ai, một kỷ niệm thật, giọng văn, độ dài và điều cần tránh. AI lo phần câu chữ, còn kỷ niệm thì chỉ bạn có. Dưới đây là 12 câu lệnh mẫu cho Tết Đinh Mùi 2027, chép vào ChatGPT, Gemini, Claude hay công cụ nào bạn đang dùng cũng được.",
  "Khung trò chuyện với AI đang viết lời chúc Tết, bên cạnh là cây bút và hoa mai",
  "<h2>Vì sao lời chúc AI viết hay bị sáo?</h2><p>Vì câu lệnh quá ngắn. Bạn chỉ gõ “viết lời chúc Tết cho mẹ” thì công cụ không biết mẹ bạn là ai, nên trả về câu dùng cho mẹ nào cũng được. Thêm một chi tiết thật là câu chữ đổi hẳn.</p>" +
  bang(("", "Câu lệnh", "Ví dụ câu trả về"), ("Trước", "Viết lời chúc Tết cho mẹ", "Chúc mẹ năm mới an khang thịnh vượng, vạn sự như ý, sức khỏe dồi dào."), ("Sau", "Viết 2 câu chúc Tết cho mẹ. Mẹ hay thức khuya chờ mình về. Giọng con gái út, giản dị, không dùng thành ngữ.", "Năm mới, con mong mẹ ngủ sớm hơn một chút. Con lớn rồi, về trễ con tự mở cửa được, mẹ chỉ cần để đèn thôi.")) +
  """<h2>Công thức câu lệnh 5 phần</h2>
<ol><li><b>Gửi ai:</b> quan hệ, tuổi, cách xưng hô. “Gửi ông nội 80 tuổi, xưng con”.</li>
<li><b>Một kỷ niệm thật:</b> “ông hay chở con đi học bằng xe đạp”.</li>
<li><b>Giọng văn:</b> giản dị, hài hước, trang trọng, giọng miền Nam.</li>
<li><b>Độ dài:</b> “2 câu”, “dưới 30 chữ”.</li>
<li><b>Điều cần tránh:</b> “không dùng an khang thịnh vượng, không vần điệu”.</li></ol>
""" + khung("<b>Khung trống để chép:</b>", "Viết [số câu] câu chúc Tết Đinh Mùi 2027 gửi [ai, bao nhiêu tuổi], xưng [cách xưng hô].", "Kỷ niệm giữa hai người: [một chuyện thật].", "Giọng [giản dị / hài hước / trang trọng]. Tránh: [từ không muốn dùng].", "Cho tôi 3 phương án khác nhau.") +
  "<h2>12 câu lệnh mẫu viết lời chúc Tết</h2><p>Phần trong ngoặc vuông là chỗ bạn thay bằng chuyện của mình.</p>" +
  m("Cho gia đình", "Càng cụ thể càng ấm.", "Viết 2 câu chúc Tết ông nội 80 tuổi, xưng con. Ông hay [chở con đi học bằng xe đạp]. Giọng giản dị, chữ dễ đọc to.", "Viết 3 câu chúc Tết ba mẹ. Năm nay tôi không về được vì [trực ca]. Không than vãn, có hẹn ngày về.", "Viết lời chúc Tết cho con [2 tuổi] để con đọc khi 18 tuổi. Dưới 80 chữ, nhắc chuyện [con sợ tiếng máy sấy].", "Viết lời chúc Tết ba mẹ chồng, năm đầu làm dâu. Lễ phép, không khách sáo, nhắc món [canh khổ qua] mẹ nấu.") +
  m("Cho bạn bè, người yêu", "Cho phép công cụ đùa, nhưng nêu giới hạn.", "Viết 5 câu chúc Tết bạn thân kiểu cà khịa, dưới 15 chữ. Bạn hay [đến trễ]. Không đùa ngoại hình, tiền bạc.", "Viết 2 câu chúc Tết người yêu ở xa. Lần gần nhất gặp nhau ở [ga Nha Trang]. Không dùng từ mãi mãi, trọn đời.", "Viết tin nhắn chúc Tết người bạn [ba năm chưa gặp], mở lại câu chuyện tự nhiên, kết bằng một câu hỏi.", "Viết 5 caption ảnh Tết, chủ đề [mặc áo dài đi xe máy], mỗi câu dưới 12 chữ, không dùng biểu tượng.") +
  m("Cho công việc", "Nhớ dặn không hứa hẹn thay bạn.", "Viết lời chúc Tết gửi khách hàng cũ, 3 câu, trang trọng. Cảm ơn vì [đơn hàng tháng 9]. Không quảng cáo.", "Viết lời chúc Tết cho sếp, 2 câu, không nịnh. Nhắc việc sếp [cho tôi về sớm khi con ốm].", "Viết tin nhắn chúc Tết cả nhóm 8 người, mỗi người một câu dựa trên danh sách: [tên và một điểm vui].", "Dịch lời chúc sau sang tiếng Anh tự nhiên cho đồng nghiệp nước ngoài, giải thích ngắn Tết là gì: [câu của bạn].") +
  """<h2>Sửa lại trong 1 phút để ra giọng của bạn</h2>
<ol><li>Đọc to. Chỗ nào bạn không bao giờ nói ngoài đời thì bỏ.</li>
<li>Xóa một nửa tính từ.</li>
<li>Đổi “bạn” thành tên gọi riêng của hai người.</li>
<li>Thêm một câu tự viết ở cuối, dù vụng. Đó là câu người nhận nhớ.</li>
<li>Kiểm tra ngày: mùng Một Tết 2027 là thứ Bảy 6/2, năm Đinh Mùi, con Dê. AI đôi khi nhầm năm, nhầm con giáp.</li></ol>
<h2>Điều không nên nhập vào AI</h2>
""" + ds("Số điện thoại, địa chỉ, số tài khoản, giấy tờ của người khác.", "Chuyện riêng người ấy chưa cho phép kể, như bệnh tình hay nợ nần.", "Ảnh trẻ nhỏ kèm tên thật.", "Mật khẩu hoặc mã OTP, trong mọi trường hợp.") +
  f"""<h2>Khi nào nên tự viết, đừng nhờ AI?</h2>
<p>Lời chia buồn, lời xin lỗi và lời chúc cho người rất thân thì bạn nên tự viết. Câu ngắn, vụng mà thật vẫn hơn. Bạn có thể nhờ AI gợi ý ba câu hỏi để nhớ lại kỷ niệm, rồi tự trả lời bằng tay.</p>
<p>Có câu ưng ý rồi, bạn chép lên giấy hoặc {THIEP} để gửi qua Zalo. Muốn chọn câu có sẵn thay vì tự viết, bạn xem <a href="/bai-viet/loi-chuc-tet-2027/">40 lời chúc Tết 2027</a> và <a href="/bai-viet/caption-tet/">50 caption Tết</a>.</p>""",
  [("Dùng AI viết lời chúc Tết có ổn không?", "Ổn, nếu bạn thêm kỷ niệm thật và sửa lại theo giọng mình. Gửi nguyên câu mẫu chung chung thì người nhận dễ nhận ra."),
   ("Câu lệnh viết lời chúc Tết ngắn nhất mà vẫn hay là gì?", "“Viết 2 câu chúc Tết cho [ai], nhắc chuyện [kỷ niệm], giọng giản dị, không dùng thành ngữ.”"),
   ("AI nào viết lời chúc Tết tiếng Việt được?", "ChatGPT, Gemini, Claude và nhiều công cụ khác đều viết được tiếng Việt. Câu lệnh rõ quan trọng hơn việc chọn công cụ."),
   ("Làm sao để lời chúc không giống người khác?", "Đưa vào một chi tiết chỉ hai người biết, cấm các từ quen như “an khang thịnh vượng”, và tự viết câu cuối."),
   ("AI có viết sai thông tin Tết 2027 không?", "Có thể. Hãy kiểm lại: Tết 2027 là năm Đinh Mùi, con Dê, mùng Một là thứ Bảy 6/2/2027.")]),
]
TK = {
 "tet-dau-tien-cua-be": ["Tết đầu tiên của bé", "lời chúc Tết đầu tiên của bé", "caption Tết đầu tiên của bé", "bé sinh năm 2026 tuổi con gì", "đưa bé về quê ăn Tết", "thế hệ Beta", "chúc Tết cho bé"],
 "ke-chuyen-tet-cho-be": ["kể chuyện Tết cho bé", "truyện Tết cho bé", "truyện ngắn ngày Tết cho trẻ mầm non", "sự tích bánh chưng bánh giầy", "sự tích cây nêu ngày Tết", "sự tích ông Táo cho bé", "giải thích Tết cho bé"],
 "tra-loi-cau-hoi-ngay-tet": ["trả lời câu hỏi bao giờ lấy chồng", "câu hỏi khó ngày Tết", "bao giờ lấy vợ trả lời sao", "trả lời câu hỏi lương bao nhiêu", "cách trả lời họ hàng ngày Tết", "câu trả lời hài hước ngày Tết"],
 "li-xi-chuyen-khoan": ["lì xì chuyển khoản", "lời nhắn chuyển khoản lì xì", "nội dung chuyển khoản lì xì", "lì xì online Tết 2027", "lời chúc chuyển khoản hài hước", "số tiền lì xì ý nghĩa", "lừa đảo lì xì online"],
 "dung-ai-viet-loi-chuc-tet": ["dùng AI viết lời chúc Tết", "câu lệnh AI viết lời chúc Tết", "prompt lời chúc Tết", "ChatGPT viết lời chúc Tết", "lời chúc Tết không sáo rỗng", "lời chúc Tết 2027"],
}
for k in BAI_TET_TRE: k["tk"] = TK[k["slug"]]; k["ngay"] = "2026-12-27"
