# Trang thiệp online theo từng dịp. ma = mã dịp trong thiet-ke-thiep/js/du-lieu.js.
# loi: [(nhóm người nhận, số thứ tự cặp xưng hô trong XUNG, [câu chúc])]. [[so]] = số mẫu của dịp.
DIP_TRANG = [
dict(slug="nam-moi", ma="nm", nut="Thiệp năm mới", h1="Làm thiệp chúc mừng năm mới 2027 online", title="Thiệp chúc mừng năm mới 2027 online miễn phí",
  desc="[[so]] mẫu thiệp năm mới 2027 online miễn phí: pháo hoa, đồng hồ nửa đêm, bình minh. Ghi tên người nhận, chọn lời chúc, gửi link qua Zalo.",
  lead="Chọn một trong [[so]] mẫu thiệp năm mới 2027, ghi tên người nhận và lời chúc, rồi gửi bằng link, ảnh hoặc clip. Miễn phí, làm ngay trên điện thoại, không cần đăng nhập.",
  chon="<p><b>Gửi đúng giao thừa:</b> mẫu Đồng hồ nửa đêm hoặc Pháo hoa thành phố. <b>Gửi sáng 1/1:</b> mẫu Bình minh đầu năm. <b>Gửi đồng nghiệp:</b> mẫu Tờ lịch đầu tiên, gọn và dễ dùng cho mọi người.</p>",
  loi=[("Gửi bạn bè", 0, ["Chúc bạn 365 ngày mới, ngày nào cũng có ít nhất một chuyện để cười.", "Năm cũ mình gặp nhau hơi ít. Năm 2027 bù lại nhé!", "Chúc bạn năm mới ngủ đủ giấc, ăn đúng bữa và tiêu tiền không cần nhìn giá."]),
    ("Gửi bố mẹ", 6, ["Năm mới con chúc bố mẹ khoẻ mạnh. Con sẽ về nhà nhiều hơn năm cũ.", "Bố mẹ giữ sức khoẻ nhé. Năm nay để con lo thêm một chút.", "Con chúc bố mẹ năm mới vui như ngày cả nhà ngồi chung mâm cơm."]),
    ("Gửi đồng nghiệp", 11, ["Chúc mọi người năm 2027 việc trôi, lương tăng, cuối tuần không ai gọi.", "Cảm ơn mọi người đã cùng đi hết năm cũ. Sang năm mình lại chung một đội nhé.", "Chúc cả nhà năm mới nhiều sức khoẻ, ít họp, nhiều tin vui."])],
  faq=[("Nên gửi thiệp năm mới lúc nào?", "Tối 31/12 hoặc sáng 1/1. Bạn có thể làm trước, giữ link trong máy, tới giờ thì dán vào khung chat để gửi."),
    ("Thiệp năm mới và thiệp Tết khác nhau thế nào?", 'Thiệp năm mới dùng cho Tết Dương lịch 1/1. Tết Nguyên đán có <a href="/thiet-ke-thiep/tet/">bộ mẫu thiệp Tết riêng</a> với múa lân, bánh chưng, hoa mai.'),
    ("Một mẫu gửi được cho nhiều người không?", "Được. Bạn đổi tên người nhận rồi bấm Gửi lại, mỗi lần sẽ có một link riêng.")], bai=["loi-chuc-nam-moi-2027", "lam-thiep-online-gui-zalo"]),
dict(slug="tet", ma="tet", nut="Thiệp Tết",
  video=dict(id="wY2fj4UAcuY", dau="Xem video 8 mẫu thiệp Tết", ten="8 mẫu thiệp Tết Đinh Mùi 2027 làm online miễn phí", mo="Video 40 giây xem nhanh 8 mẫu thiệp Tết Đinh Mùi 2027, từ múa lân, bánh chưng tới câu đối, kèm ba bước tự làm.", ngay="2026-12-26T20:20:00+07:00", dai="PT40S"),
  h1="Làm thiệp chúc Tết Đinh Mùi 2027 online", title="Thiệp chúc Tết 2027 online miễn phí, có tên",
  desc="[[so]] mẫu thiệp Tết Đinh Mùi 2027 online miễn phí: múa lân, bánh chưng, hoa mai, câu đối. Ghi tên ông bà, cha mẹ rồi gửi qua Zalo.",
  lead="Trang này có [[so]] mẫu thiệp Tết vẽ theo cảnh quen thuộc: múa lân, nồi bánh chưng, mâm ngũ quả, cành mai. Bạn ghi tên người nhận, chọn cách xưng hô, rồi gửi link hoặc ảnh qua Zalo. Miễn phí.",
  chon="<p><b>Gửi ông bà:</b> mẫu Đêm nấu bánh chưng hoặc Mâm ngũ quả. <b>Gửi khách hàng, đối tác:</b> mẫu Câu đối trước hiên hoặc Cành mai vàng. <b>Gửi các bé:</b> mẫu Dê con đón Tết, vì 2027 là năm Mùi.</p>",
  loi=[("Gửi ông bà", 7, ["Cháu kính chúc ông bà sống lâu, khoẻ mạnh, Tết nào cũng đông con cháu quây quần.", "Cháu ở xa chưa về kịp. Cháu gửi ông bà tấm thiệp này và một cái ôm thật chặt.", "Cháu chúc ông bà năm mới ăn ngon, ngủ yên, vườn nhà lúc nào cũng nở hoa."]),
    ("Gửi bố mẹ", 6, ["Tết này con chúc bố mẹ an khang. Cảm ơn bố mẹ vì nhà mình luôn sáng đèn đợi con.", "Con chúc bố mẹ năm Đinh Mùi khoẻ mạnh, thảnh thơi, không phải lo cho con nữa.", "Bánh chưng ngon nhất vẫn là bánh nhà mình. Con sắp về rồi, bố mẹ đợi con nhé."]),
    ("Gửi thầy cô", 8, ["Em kính chúc thầy cô và gia đình một năm mới bình an, nhiều sức khoẻ.", "Tết đến, em nhớ những lời thầy cô dặn. Em chúc thầy cô luôn vui và khoẻ."]),
    ("Gửi khách hàng", 12, ["Chúng tôi cảm ơn quý khách đã đồng hành suốt năm qua. Kính chúc quý khách năm Đinh Mùi an khang, thịnh vượng.", "Chúng tôi kính chúc quý khách và gia đình một cái Tết sum vầy, năm mới vạn sự hanh thông."])],
  faq=[("Tết 2027 vào ngày nào?", "Mùng Một Tết Đinh Mùi là thứ Bảy, ngày 6/2/2027 dương lịch."),
    ("Ông bà không rành điện thoại thì gửi thiệp kiểu gì?", "Bạn bấm “Tải ảnh PNG” rồi gửi vào Zalo như một tấm ảnh. Ông bà thấy ngay, không phải bấm link."),
    ("Có mẫu thiệp Tết cho công ty không?", "Có thể dùng mẫu Câu đối trước hiên hoặc Cành mai vàng, chọn cách xưng “quý khách – chúng tôi” và ghi tên cửa hàng ở ô tên người gửi. Công cụ chưa chèn được logo.")], bai=["loi-chuc-nam-moi-2027", "lam-thiep-online-gui-zalo"]),
dict(slug="valentine", ma="tn", nut="Thiệp Valentine", h1="Làm thiệp Valentine online tặng người yêu", title="Thiệp Valentine online miễn phí tặng người yêu",
  desc="[[so]] mẫu thiệp Valentine 14/2 online miễn phí: hai mèo ngắm trăng, cây trái tim, hộp sô cô la. Thêm tên, lời chúc, nhạc rồi gửi link.",
  lead="Có [[so]] mẫu thiệp Valentine 14/2 để bạn viết tên người thương, thêm lời nhắn và nhạc. Người nhận mở phong bì ngay trên điện thoại. Miễn phí, không cần đăng nhập.",
  chon="<p><b>Đang yêu:</b> mẫu Hai mèo ngắm trăng hoặc Đôi chim trên dây. <b>Đang thích thầm:</b> mẫu Chùm bóng trái tim, lời nhẹ nhàng, dễ mở lời. <b>Yêu xa:</b> mẫu Thư tình, chọn thêm nhạc hộp để người kia nghe khi mở thiệp.</p>",
  loi=[("Gửi người yêu", 0, ["Có bạn ở bên, ngày nào của mình cũng giống ngày 14/2.", "Cảm ơn vì đã chọn mình, cả những ngày mình khó ở.", "Mình không giỏi nói lời hay. Mình chỉ biết là mình thương bạn nhiều lắm."]),
    ("Gửi crush", 0, ["Mình gửi bạn tấm thiệp này, và một câu hỏi: tối nay bạn rảnh không?", "Mình để dành câu này lâu rồi: ở cạnh bạn, mình vui lắm.", "Bạn không cần trả lời liền đâu. Mình chỉ muốn bạn biết là có người đang nhớ bạn."]),
    ("Gửi vợ, chồng", 0, ["Bao nhiêu mùa Valentine rồi, mình vẫn muốn hẹn hò với bạn thêm lần nữa.", "Cảm ơn bạn vì bữa cơm, ngọn đèn và mọi điều nhỏ xíu làm nên nhà mình.", "Hôm nay để mình rửa chén. Còn bạn chỉ việc cười thôi."])],
  faq=[("Làm sao để crush không biết ai gửi?", "Bạn để trống ô tên người gửi. Trên thiệp sẽ hiện chữ “mình” thay cho tên bạn."),
    ("Thiệp Valentine có nhạc không?", "Có. Mở ngăn Nhạc và chọn hộp nhạc, đàn tranh, sáo trúc hoặc ghi-ta. Giai điệu được tạo từ chính lời chúc bạn viết."),
    ("Muốn tặng thiệp giấy dịp Valentine thì mua ở đâu?", "Shop có [[sp:40137522044|thiệp tình yêu để viết tay]] giá [[gia:40137522044]], đặt trên Shopee.")], bai=["thiep-valentine-viet-gi", "lam-thiep-online-gui-zalo"]),
dict(slug="8-3", ma="pn", nut="Thiệp 8/3", h1="Làm thiệp 8/3 online tặng mẹ, cô giáo, bạn gái", title="Thiệp 8/3 online miễn phí tặng mẹ, cô giáo",
  desc="[[so]] mẫu thiệp Quốc tế Phụ nữ 8/3 online miễn phí: áo dài, xe hoa, cửa sổ nắng. Ghi tên mẹ, cô giáo, đồng nghiệp nữ rồi gửi qua Zalo.",
  lead="Chọn một trong [[so]] mẫu thiệp 8/3 có hoa, áo dài và nắng, ghi tên người nhận và lời chúc của bạn. Gửi bằng link, ảnh hoặc clip, miễn phí và không cần đăng nhập.",
  chon="<p><b>Gửi mẹ, bà:</b> mẫu Cửa sổ nắng. <b>Gửi cô giáo:</b> mẫu Áo dài tháng Ba. <b>Gửi bạn gái, vợ:</b> mẫu Xe hoa đầu phố hoặc Bó hoa tháng Ba.</p>",
  loi=[("Gửi mẹ", 6, ["Con cảm ơn mẹ vì mọi bữa cơm mẹ nấu và mọi lần mẹ đợi cửa. Con thương mẹ.", "Ngày 8/3, con chúc mẹ khoẻ, vui và được nghỉ ngơi thật nhiều.", "Mẹ đẹp nhất là lúc mẹ cười. Hôm nay mẹ cười nhiều lên nhé."]),
    ("Gửi cô giáo", 8, ["Em chúc cô ngày 8/3 thật vui. Cảm ơn cô đã kiên nhẫn với tụi em.", "Em kính chúc cô luôn khoẻ mạnh, tươi trẻ và yêu nghề."]),
    ("Gửi đồng nghiệp nữ", 11, ["Chúc các chị em ngày 8/3 nhiều hoa, ít việc, về sớm.", "Cảm ơn các chị em vì luôn làm nơi này ấm hơn. Chúc mọi người một ngày thật vui."]),
    ("Gửi bạn gái, vợ", 0, ["Hoa thì vài ngày sẽ tàn, còn mình thì ở đây hoài.", "8/3 vui vẻ nhé người mình thương. Hôm nay bạn muốn đi đâu mình chở."])],
  faq=[("Gửi một thiệp 8/3 cho cả nhóm được không?", "Được. Chọn cách xưng “mọi người – mình”, rồi gửi ảnh hoặc link vào nhóm Zalo."),
    ("Mẫu này dùng cho 20/10 được không?", "Được. Tranh vẽ hoa và áo dài hợp cả hai dịp. Bạn sửa lời chúc và chọn “Ngày hôm nay” ở ngăn Ký tên. Dòng chữ nhỏ phía trên vẫn ghi “Ngày 8/3”, nên khi tặng 20/10 hãy chọn mẫu Bó hoa của dịp Cảm ơn."),
    ("Shop có thiệp giấy 8/3 không?", "Shop chưa có thiệp in riêng cho 8/3. [[sp:49973297873|Thiệp động lực]] có tranh hoa và chỗ để bạn tự viết lời chúc, giá [[gia:49973297873]].")], bai=["viet-gi-trong-thiep", "qua-tang-duoi-30k"]),
dict(slug="sinh-nhat", ma="sn", nut="Thiệp sinh nhật", h1="Làm thiệp chúc mừng sinh nhật online", title="Thiệp sinh nhật online miễn phí, có tên người nhận",
  desc="[[so]] mẫu thiệp sinh nhật online miễn phí: bánh kem, mèo và bóng bay, tên lửa. Ghi tên người nhận, thêm nhạc, gửi link hoặc ảnh ngay.",
  lead="Quên mua thiệp vẫn kịp chúc: chọn một trong [[so]] mẫu thiệp sinh nhật, ghi tên người nhận, thêm lời chúc và nhạc rồi gửi ngay. Miễn phí, không cần đăng nhập.",
  chon="<p><b>Gửi bé:</b> mẫu Tên lửa mừng tuổi hoặc Tiệc của các bạn nhỏ. <b>Gửi bạn thân:</b> mẫu Mèo và bóng bay. <b>Gửi người lớn:</b> mẫu Tiệc vườn đom đóm, màu trầm và ấm.</p>",
  loi=[("Gửi bạn thân", 0, ["Chúc mừng bạn chính thức già thêm một tuổi, mà vẫn chưa thấy lớn.", "Sinh nhật vui vẻ! Bánh bạn ăn, còn lời chúc mình lo.", "Cảm ơn vì đã sinh ra đời, để mình có người mà kể chuyện."]),
    ("Gửi người yêu", 0, ["Chúc mừng sinh nhật người mình thương. Tuổi mới vẫn để mình đi cùng nhé.", "Điều ước năm nay của bạn là gì? Để mình phụ một tay."]),
    ("Gửi bố mẹ", 6, ["Con chúc mừng sinh nhật bố mẹ. Con mong mỗi năm đều được thổi nến cùng cả nhà.", "Con chúc bố mẹ tuổi mới khoẻ mạnh, an yên. Con thương bố mẹ nhiều."]),
    ("Gửi em nhỏ", 4, ["Chúc em tuổi mới hay ăn chóng lớn, học giỏi và cười thật nhiều.", "Em thổi nến thật mạnh nhé, điều ước sẽ bay cao như tên lửa."])],
  faq=[("Có thiệp sinh nhật ghi tên người nhận không?", "Có. Bấm nút “Gửi bạn” phía trên thiệp, nhập tên tối đa 24 ký tự. Tên hiện trên phong bì và trên thiệp."),
    ("Có ghép ảnh người nhận vào thiệp được không?", "Hiện chưa. Bạn có thể thêm sticker bánh kem, bóng bay, hộp quà và đổi màu thiệp."),
    ("Có thiệp sinh nhật giấy để viết tay không?", "Có. [[sp:43437497763|Thiệp sinh nhật dễ thương]] của shop giá [[gia:43437497763]], đặt trên Shopee.")], bai=["thiep-sinh-nhat-de-thuong", "qua-tang-duoi-30k"]),
dict(slug="giang-sinh", ma="gs", nut="Thiệp Giáng sinh", h1="Làm thiệp Giáng sinh online", title="Thiệp Giáng sinh online miễn phí, [[so]] mẫu Noel",
  desc="[[so]] mẫu thiệp Giáng sinh, Noel online miễn phí: nhà thờ Sài Gòn, Hà Nội, Đà Lạt, phố tuyết. Thêm tên, tuyết rơi, nhạc rồi gửi link.",
  lead="Đây là bộ thiệp nhiều mẫu nhất của trang: [[so]] mẫu Giáng sinh, có cả Noel Sài Gòn, Hà Nội và Đà Lạt. Chọn mẫu, viết tên và lời chúc, bật tuyết rơi rồi gửi link. Miễn phí.",
  chon="<p><b>Gửi người ở xa quê:</b> mẫu Noel Sài Gòn, Noel Hà Nội hoặc Đà Lạt rừng thông. <b>Gửi gia đình:</b> mẫu Bên lò sưởi. <b>Gửi các bé:</b> mẫu Người tuyết và các bạn, Bánh quy gừng.</p>",
  loi=[("Gửi bạn bè", 0, ["Giáng sinh vui vẻ! Chúc bạn được ông già Noel nhớ địa chỉ.", "Trời lạnh rồi, chúc bạn có người để cùng uống ly ca cao nóng.", "Noel này chúc bạn quà thì to, mà lo thì nhỏ."]),
    ("Gửi người yêu", 0, ["Đêm Noel đông người lắm, bạn nắm tay mình cho chặt nhé.", "Quà của mình năm nay là có bạn. Giáng sinh an lành nhé."]),
    ("Gửi gia đình", 6, ["Con chúc bố mẹ Giáng sinh ấm áp. Cuối năm rồi, bố mẹ nhớ giữ ấm.", "Con chúc cả nhà mình một mùa Noel bình an, tiếng cười đầy nhà."])],
  faq=[("Gửi thiệp Giáng sinh ngày nào thì hợp?", "Từ khoảng 20/12 tới tối 24/12. Gửi vào ngày 25/12 vẫn đúng dịp."),
    ("Làm sao để thiệp có tuyết rơi?", "Các mẫu Giáng sinh bật sẵn tuyết rơi. Muốn đổi, mở ngăn Hiệu ứng và chọn tối đa 2 kiểu. Hiệu ứng thấy được khi gửi link hoặc clip, không có trong ảnh."),
    ("Có thiệp Giáng sinh giấy không?", "Có. [[sp:55223216814|Thiệp Giáng sinh hình mèo để viết tay]] giá [[gia:55223216814]], đặt trên Shopee.")], bai=["viet-gi-trong-thiep", "lam-thiep-online-gui-zalo"]),
]

RIENG_TU = dict(h1="Quyền riêng tư", title="Quyền riêng tư trên buoitruahe.shop", desc="Trang buoitruahe.shop không yêu cầu tài khoản, không thu thập lời chúc trong thiệp, chỉ đếm lượt xem và không dùng cookie để đếm.",
  lead="Trang buoitruahe.shop không có tài khoản, không nhận thanh toán. Shop có đếm lượt xem trang bằng một công cụ không dùng cookie, để biết trang nào được nhiều người đọc. Dưới đây là những gì xảy ra khi bạn dùng trang.",
  than="""<h2>Khi bạn làm thiệp online</h2><ul>
<li>Tên và lời chúc nằm trong chính đường link, ở phần sau dấu #. Trình duyệt không gửi phần này tới máy chủ, nên shop không đọc được.</li>
<li>Ai có link thì đọc được thiệp. Bạn đừng ghi mật khẩu, số tài khoản hay thông tin nhạy cảm vào lời chúc.</li>
<li>Bản đang làm dở được lưu trong trình duyệt trên máy bạn. Xoá dữ liệu trang trong trình duyệt là bản này mất.</li></ul>
<h2>Khi bạn mua hàng</h2><p>Món có sẵn thì đặt hàng, thanh toán và địa chỉ giao hàng nằm trên Shopee, theo chính sách riêng của Shopee. Mẫu đặt trước thì bạn trao đổi với shop qua tin nhắn fanpage trên Messenger. Trang này không nhận các thông tin đó.</p>
<h2>Khi shop đếm lượt xem</h2><p>Từ ngày 26/12/2026, trang dùng Cloudflare Web Analytics để đếm lượt xem.</p><ul>
<li>Shop xem được số liệu gộp: số lượt xem, trang được xem, trang giới thiệu khách tới, quốc gia, loại thiết bị, trình duyệt và tốc độ tải trang.</li>
<li>Công cụ này không đặt cookie. Shop không biết bạn là ai.</li>
<li>Trang mở thiệp không gắn công cụ đếm. Tên và lời chúc trong thiệp không được gửi đi.</li></ul>
<h2>Dịch vụ bên ngoài mà trang dùng</h2><table><thead><tr><th>Dịch vụ</th><th>Dùng để làm gì</th></tr></thead><tbody>
<tr><td>GitHub Pages</td><td>Nơi đặt trang web. GitHub có thể ghi lại địa chỉ IP của người truy cập vì lý do an ninh.</td></tr>
<tr><td>Cloudflare Web Analytics</td><td>Đếm lượt xem trang, không dùng cookie. Cloudflare nhận địa chỉ IP khi trình duyệt tải công cụ và gửi số liệu.</td></tr>
<tr><td>Google Fonts</td><td>Tải kiểu chữ cho các trang làm thiệp và mở thiệp. Google nhận địa chỉ IP khi tải.</td></tr>
<tr><td>YouTube</td><td>Phát video, dùng địa chỉ youtube-nocookie.com. Ở trang chủ, video chỉ tải khi bạn bấm xem.</td></tr></tbody></table>
<h2>Liên hệ</h2><p>Có câu hỏi về quyền riêng tư, bạn nhắn shop trong mục Chat tại <a href="https://shopee.vn/buoitruahe" target="_blank" rel="noopener">gian hàng Shopee</a>.</p>""")
