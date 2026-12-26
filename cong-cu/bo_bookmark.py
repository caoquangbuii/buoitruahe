"""Các bộ sản phẩm shop tự thiết kế, chưa in. Mỗi bộ có trang riêng và mục trên trang chủ. Đang nhận đặt trước: khách chọn mẫu, shop in trong 12 giờ sau khi khách thanh toán (js/dat-truoc.js soạn lời nhắn và mở Messenger fanpage)."""
BO_BM = dict(ab="images/bookmark-trua-he/", nhan="BOOKMARK ĐẶT TRƯỚC", loai="Bookmark", dv="chiếc", goi="bộ bookmark Trưa Hè", sp="51173408055", kt=(480, 1440),
  u="/danh-muc/bookmark-trua-he/", ten="Bookmark Trưa Hè", h1="Bộ bookmark Trưa Hè: 3 mẫu shop tự thiết kế",
  title="Đặt trước bookmark Trưa Hè: 3 mẫu dễ thương",
  desc="Bộ 3 bookmark Buổi Trưa Hè tự thiết kế: trâu nằm võng, ốc sên leo chồng sách, que kem đọc sách. Giá {gia}/chiếc, đặt trước, in trong 12 giờ.",
  lead="Buổi Trưa Hè tự vẽ ba mẫu bookmark lấy cảm hứng từ buổi trưa hè: chiếc võng, tiếng ve, que kem mau chảy. Bộ này bán theo hình thức <b>đặt trước</b>: bạn chọn mẫu, nhắn tin fanpage để đặt, shop in trong vòng 12 giờ kể từ khi bạn chốt đơn và thanh toán, rồi giao cho đơn vị vận chuyển. Giá <b>{gia} mỗi chiếc</b>, bằng giá bookmark đang bán của shop. Hình bên dưới là bản thiết kế, màu in thật có thể hơi khác.",
  mau=[
   ("trau-ngu-trua", "Đọc tới đây thì ngủ trưa", "Chú trâu nằm võng giữa hai cây dừa, úp sách lên mặt ngủ quên, cạnh ly trà đá và đôi dép.", "Hợp với người đọc vài trang là buồn ngủ, hoặc bạn thân mê ngủ trưa."),
   ("oc-sen", "Từ từ rồi cũng tới trang cuối", "Ốc sên cắm cờ “cố!”, bò từ chương 1 lên tới chương 7 của chồng sách.", "Hợp tặng bạn đang ôn thi hoặc đang đọc dở một cuốn sách dày."),
   ("que-kem", "Đọc lẹ kẻo tan", "Que kem dưa hấu vừa chảy vừa cắm cúi đọc, trên que ghi “trúng thêm 1 chương”.", "Hợp với người hay mua sách rồi để đó."),
  ],
  buoc=["<b>Chọn mẫu:</b> bấm dấu cộng dưới mẫu bạn thích, có thể chọn nhiều mẫu.", "<b>Nhắn fanpage:</b> bấm “Nhắn fanpage để đặt mẫu”. Messenger mở ra kèm lời nhắn soạn sẵn. Nếu ô chat trống, bạn dán vào vì lời nhắn đã được chép.", "<b>Shop xác nhận:</b> shop trả lời mẫu, giá, phí giao và cách thanh toán ngay trong tin nhắn.", "<b>Shop in và giao:</b> shop in trong vòng 12 giờ sau khi bạn thanh toán, rồi giao cho đơn vị vận chuyển."],
  faq=[("Đặt trước có phải trả tiền ngay không?", "Không. Chọn mẫu trên trang này chỉ để báo cho shop biết bạn muốn mẫu nào. Bạn chỉ thanh toán sau khi shop xác nhận mẫu, giá, phí giao trong tin nhắn và bạn đồng ý."),
   ("Giá đặt trước là bao nhiêu?", "{gia} mỗi chiếc, bằng giá bookmark nhựa cứng của shop ghi nhận trên Shopee ngày {ngay}. Phí giao hàng shop báo trong tin nhắn."),
   ("Vì sao mẫu này không có nút mua trên Shopee?", "Mẫu do shop tự thiết kế, chưa đăng bán trên Shopee, nên bạn đặt qua tin nhắn fanpage Buổi Trưa Hè."),
   ("Bao lâu thì nhận được bookmark?", "Shop in trong vòng 12 giờ kể từ khi bạn chốt đơn và thanh toán, sau đó giao cho đơn vị vận chuyển. Thời gian giao tới nhà tùy địa chỉ của bạn."),
   ("Chọn rồi có đổi mẫu được không?", "Được, khi bạn chưa thanh toán. Bạn nhắn lại cho shop mẫu và số lượng mới."),
   ("Trang này có lưu thông tin của tôi không?", "Không. Lựa chọn của bạn chỉ nằm trên máy bạn cho tới khi bạn tự gửi tin nhắn cho fanpage. Tin nhắn nằm trên Messenger, theo quy định của Facebook.")])

BO_THE = dict(ab="images/the-loi-chuc-moi/", nhan="THẺ LỜI CHÚC ĐẶT TRƯỚC", loai="Thẻ lời chúc", dv="thẻ", goi="thẻ lời chúc Trưa Hè", sp="58023336755", kt=(540, 860),
  u="/danh-muc/the-loi-chuc-trua-he/", ten="Thẻ lời chúc Trưa Hè", h1="Thẻ lời chúc Trưa Hè: 6 mẫu shop tự thiết kế",
  title="Đặt trước thẻ lời chúc: 6 mẫu vui, dễ thương",
  desc="6 thẻ lời chúc Buổi Trưa Hè tự thiết kế: ăn no ngủ kỹ, gặp đèn xanh, mưa nào rồi cũng tạnh. Giá {gia}/thẻ, đặt trước, in trong 12 giờ.",
  lead="Buổi Trưa Hè tự vẽ sáu thẻ lời chúc từ những thứ quen thuộc: nồi cơm, đèn xanh, ly cà phê phin, cánh diều. Bộ này bán theo hình thức <b>đặt trước</b>: bạn chọn mẫu, nhắn tin fanpage để đặt, shop in trong vòng 12 giờ kể từ khi bạn chốt đơn và thanh toán, rồi giao cho đơn vị vận chuyển. Giá <b>{gia} mỗi thẻ</b>, bằng giá thẻ lời chúc đang bán của shop. Hình bên dưới là bản thiết kế, màu in thật có thể hơi khác.",
  mau=[
   ("noi-com", "Ăn no, ngủ kỹ, việc khó tự xuôi", "Nồi cơm điện đang giữ ấm, bên cạnh là chén cơm đầy.", "Hợp tặng bạn cùng phòng, đồng nghiệp hay bỏ bữa."),
   ("den-xanh", "Đi đâu cũng gặp đèn xanh", "Hạt đậu đội nón lá chạy xe máy, trụ đèn giao thông bật xanh cả ba bóng.", "Hợp tặng người sắp đi xa, đổi việc hoặc mới mua xe."),
   ("ca-phe-phin", "Tiền vào như nước, tiền ra nhỏ giọt như cà phê phin", "Ly cà phê sữa dưới chiếc phin nhỏ ra từng giọt vàng.", "Hợp tặng dịp đầu năm, khai trương hoặc bạn mê cà phê."),
   ("canh-dieu", "Cứ bay cao, đã có người giữ dây", "Cánh diều bay trên đồng, hạt đậu đứng dưới giữ dây.", "Hợp tặng con, em hoặc bạn sắp tốt nghiệp, đi học xa."),
   ("ech-la-sen", "Mưa nào rồi cũng tạnh", "Ếch con che lá sen giữa cơn mưa, có hạt đậu ngồi cạnh.", "Hợp tặng người đang có chuyện buồn."),
   ("cuc-pin", "Sạc đầy pin, mai chiến tiếp", "Cục pin đắp chăn ngủ, dây sạc cắm vào ổ điện.", "Hợp tặng người làm việc nhiều hoặc đang mùa thi."),
  ],
  buoc=BO_BM["buoc"],
  faq=[BO_BM["faq"][0], ("Giá đặt trước là bao nhiêu?", "{gia} mỗi thẻ, bằng giá thẻ lời chúc may mắn của shop ghi nhận trên Shopee ngày {ngay}. Phí giao hàng shop báo trong tin nhắn."),
   BO_BM["faq"][2], ("Bao lâu thì nhận được thẻ?", BO_BM["faq"][3][1]), *BO_BM["faq"][4:]])

BO_TET = dict(ab="images/bookmark-tet/", nhan="BOOKMARK TẾT VẼ TAY", loai="Bookmark Tết", dv="chiếc", goi="bookmark Tết vẽ tay", sp="51173408055", kt=(480, 1440),
  u="/danh-muc/bookmark-tet/", ten="Bookmark Tết vẽ tay", h1="Bookmark Tết 2027 nét vẽ tay: 4 mẫu shop tự thiết kế",
  title="Bookmark Tết 2027 nét vẽ tay, 4 mẫu",
  desc="4 bookmark Tết nét vẽ tay của Buổi Trưa Hè: canh nồi bánh, dê khai sách, cây nêu, giao thừa. Giá {gia}/chiếc, nhắn fanpage để đặt.",
  lead="Bốn mẫu bookmark Tết Nguyên đán 2027 theo nét vẽ tay, do Buổi Trưa Hè tự thiết kế: nồi bánh chưng đêm cuối năm, chú dê mặc áo dài đọc sách, cây nêu trước sân và bàn cúng đêm giao thừa. Mẫu bán theo hình thức <b>đặt trước</b>: bạn chọn mẫu, nhắn tin fanpage để đặt, shop in trong vòng 12 giờ kể từ khi bạn chốt đơn và thanh toán, rồi giao cho đơn vị vận chuyển. Giá <b>{gia} mỗi chiếc</b>. Hình bên dưới là bản thiết kế, màu in thật có thể hơi khác.",
  tk=["bookmark Tết", "bookmark Tết 2027", "bookmark vẽ tay", "bookmark năm con Dê", "quà Tết nhỏ cho người đọc sách"],
  mau=[
   ("canh-noi-banh", "Canh nồi bánh, đọc thêm vài trang", "Bánh chưng đeo kính ngồi đọc sách bên bếp lửa, hai bạn bánh khác ló đầu dưới nắp nồi, chú mèo ngủ cạnh chiếu.", "Hợp tặng người hay thức khuya đọc sách, hoặc người thân cùng canh nồi bánh năm nay."),
   ("khai-sach", "Khai sách đầu năm", "Chú dê năm Đinh Mùi đội khăn đóng, mặc áo dài đỏ, cầm sách mở, bên cạnh có lời dặn “không được gặm!”.", "Hợp tặng người tuổi Mùi, học sinh hoặc bạn muốn mở đầu năm bằng một cuốn sách mới."),
   ("cay-neu", "Tết này đọc từ từ", "Cây nêu treo cá chép và ba tấm hẹn: mùng Một 1 trang, mùng Hai 2 trang, mùng Ba ngủ bù. Hạt đậu đội nón lá ngồi đọc bên dưới.", "Hợp với người năm nào cũng đặt mục tiêu đọc sách rồi quên."),
   ("giao-thua", "Giao thừa, lật sang trang mới", "Khói hương từ bàn cúng bay lên thành cuốn sách ghi 2027, trên trời có pháo hoa. Hạt đậu đội nón lá chắp tay cạnh chú dê con quàng khăn đỏ.", "Hợp tặng ông bà, ba mẹ, hoặc kẹp vào sổ tay mở đầu năm mới."),
  ],
  buoc=BO_BM["buoc"], faq=[*BO_BM["faq"], ("Bookmark Tết có kịp nhận trước Tết không?", "Mùng Một Tết là thứ Bảy 6/2/2027. Cuối tháng Chạp đơn vị vận chuyển thường chậm hơn, nên bạn nhắn đặt sớm và hỏi shop ngày giao dự kiến. Shop phục vụ xuyên Tết.")])
BO_TY = dict(ab="images/thiep-valentine/", nhan="THIỆP VALENTINE ĐẶT TRƯỚC", loai="Thiệp Valentine", dv="thiệp", goi="thiệp Valentine shop tự thiết kế", sp="40137522044", kt=(1000, 709), ngang=True,
  u="/danh-muc/thiep-valentine/", ten="Thiệp Valentine tự thiết kế", h1="Thiệp Valentine 2027: 8 mẫu dễ thương shop tự thiết kế",
  title="Thiệp Valentine 2027 dễ thương, 8 mẫu",
  desc="8 thiệp Valentine 2027 Buổi Trưa Hè tự thiết kế: cơm với cá kho, đôi dép, chung áo mưa, đang soạn tin. Giá {gia}/thiệp, nhắn fanpage để đặt.",
  lead="Buổi Trưa Hè tự vẽ tám mẫu thiệp Valentine từ những chuyện yêu nhau rất đời thường: ly trà sữa hai ống hút, chiếc áo mưa hai đầu, tin nhắn gõ rồi lại xoá. Mẫu bán theo hình thức <b>đặt trước</b>: bạn chọn mẫu, nhắn tin fanpage để đặt, shop in trong vòng 12 giờ kể từ khi bạn chốt đơn và thanh toán, rồi giao cho đơn vị vận chuyển. Giá <b>{gia} mỗi thiệp</b>, bằng giá thiệp tình yêu đang bán của shop. Hình bên dưới là bản thiết kế, màu in thật có thể hơi khác.",
  tk=["thiệp Valentine 2027", "thiệp Valentine dễ thương", "thiệp tặng người yêu", "thiệp tỏ tình crush", "thiệp tình yêu", "thiệp Valentine cho vợ chồng", "thiệp yêu xa"],
  xem=("/bai-viet/thiep-valentine-viet-gi/", "40 lời chúc Valentine ngắn gọn theo người nhận", "để chép vào thiệp"),
  mau=[
   ("soan-tin", "Mình thích bạn", "Màn hình điện thoại có ba tin nhắn bị gạch bỏ, rồi một tin được gửi thật. Hạt đậu đội nón lá đứng chỉ vào.", "Hợp để tỏ tình với crush, nhất là người hay gõ rồi xoá."),
   ("tra-sua", "Một ly thôi, hai ống hút", "Ly trà sữa cắm hai ống hút, dưới đáy có hai viên trân châu nép vào nhau.", "Hợp với cặp đôi mới quen, hay hẹn nhau đi trà sữa."),
   ("com-ca-kho", "Mình hợp nhau như cơm với cá kho", "Chén cơm trắng nắm tay nồi cá kho còn bốc khói.", "Hợp với người yêu mê ăn cơm nhà."),
   ("chung-ao-mua", "Chật một chút, mà ấm", "Hai hạt đậu ngồi chung xe máy, trùm chung chiếc áo mưa hai đầu.", "Hợp tặng người vẫn chở bạn đi dưới mưa."),
   ("doi-dep", "Thiếu một chiếc là hết đi", "Đôi dép kẹp vàng và hồng đứng sát nhau trên nền gạch bông.", "Hợp với cặp đôi yêu lâu, đi đâu cũng có nhau."),
   ("quat-may", "Quay qua quay lại, vẫn về phía bạn", "Chiếc quạt máy thổi ra những trái tim, hạt đậu đứng hứng gió bay cả tóc.", "Hợp làm hoà sau khi giận, hoặc thả thính nhẹ."),
   ("chung-mot-trang", "Xa mấy cũng chung một trăng", "Hai căn nhà cách xa nhau, hai hạt đậu bên cửa sổ cùng nhìn một vầng trăng.", "Hợp gửi người yêu ở xa."),
   ("hai-con-rua", "Đi chậm thôi, mình còn cả đời", "Ông rùa đội nón và bà rùa đeo kính thong thả đi dạo trên đồi hoa.", "Hợp tặng vợ, chồng, hoặc ba mẹ nhân ngày kỷ niệm."),
  ],
  buoc=BO_BM["buoc"],
  faq=[BO_BM["faq"][0], ("Giá đặt trước là bao nhiêu?", "{gia} mỗi thiệp, bằng giá thiệp tình yêu của shop ghi nhận trên Shopee ngày {ngay}. Phí giao hàng shop báo trong tin nhắn."),
   ("Thiệp có kịp nhận trước Valentine không?", "Valentine 2027 là Chủ nhật 14/2, sau mùng Một Tết 8 ngày. Quanh Tết đơn vị vận chuyển thường chậm hơn, nên bạn nhắn đặt sớm và hỏi shop ngày giao dự kiến. Shop phục vụ xuyên Tết, bạn đặt trong những ngày Tết vẫn được."),
   ("Mẫu nào hợp để tỏ tình với crush?", "“Mình thích bạn” nói thẳng nhưng vẫn vui. Muốn nhẹ hơn thì chọn “Quay qua quay lại, vẫn về phía bạn”."),
   BO_BM["faq"][2], ("Bao lâu thì nhận được thiệp?", BO_BM["faq"][3][1]), *BO_BM["faq"][4:]])
HOI_TET = ("Tết 2027 shop có nghỉ không?", "Không, Buổi Trưa Hè phục vụ xuyên Tết Đinh Mùi 2027. Bạn vẫn đặt hàng trên Shopee và nhắn tin fanpage như thường. Riêng thời gian giao tới nhà là do đơn vị vận chuyển, dịp Tết có thể chậm hơn ngày thường.")
for b in (BO_TET, BO_TY, BO_BM, BO_THE): b["faq"] = [*b["faq"], HOI_TET]
BO_DS = [BO_TET, BO_TY, BO_BM, BO_THE]
