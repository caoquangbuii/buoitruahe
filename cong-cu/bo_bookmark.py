"""Các bộ sản phẩm shop tự thiết kế, chưa in. Mỗi bộ có trang riêng và mục trên trang chủ. Đang nhận đặt trước: khách chọn mẫu, shop in trong 12 giờ sau khi khách thanh toán (js/dat-truoc.js soạn lời nhắn)."""
BO_BM = dict(ab="images/bookmark-trua-he/", nhan="BOOKMARK ĐẶT TRƯỚC", loai="Bookmark", dv="chiếc", goi="bộ bookmark Trưa Hè", sp="51173408055", kt=(480, 1440),
  u="/danh-muc/bookmark-trua-he/", ten="Bookmark Trưa Hè", h1="Bộ bookmark Trưa Hè: 3 mẫu shop tự thiết kế",
  title="Đặt trước bookmark Trưa Hè: 3 mẫu dễ thương",
  desc="Bộ 3 bookmark Buổi Trưa Hè tự thiết kế: trâu nằm võng, ốc sên leo chồng sách, que kem đọc sách. Giá {gia}/chiếc, đặt trước, in trong 12 giờ.",
  lead="Buổi Trưa Hè tự vẽ ba mẫu bookmark lấy cảm hứng từ buổi trưa hè: chiếc võng, tiếng ve, que kem mau chảy. Bộ này bán theo hình thức <b>đặt trước</b>: bạn chọn mẫu và số lượng, shop in trong vòng 12 giờ kể từ khi bạn đặt hàng và thanh toán trên Shopee, rồi giao cho đơn vị vận chuyển. Giá <b>{gia} mỗi chiếc</b>, bằng giá bookmark đang bán của shop. Hình bên dưới là bản thiết kế, màu in thật có thể hơi khác.",
  mau=[
   ("trau-ngu-trua", "Đọc tới đây thì ngủ trưa", "Chú trâu nằm võng giữa hai cây dừa, úp sách lên mặt ngủ quên, cạnh ly trà đá và đôi dép.", "Hợp với người đọc vài trang là buồn ngủ, hoặc bạn thân mê ngủ trưa."),
   ("oc-sen", "Từ từ rồi cũng tới trang cuối", "Ốc sên cắm cờ “cố!”, bò từ chương 1 lên tới chương 7 của chồng sách.", "Hợp tặng bạn đang ôn thi hoặc đang đọc dở một cuốn sách dày."),
   ("que-kem", "Đọc lẹ kẻo tan", "Que kem dưa hấu vừa chảy vừa cắm cúi đọc, trên que ghi “trúng thêm 1 chương”.", "Hợp với người hay mua sách rồi để đó."),
  ],
  buoc=["<b>Chọn mẫu:</b> bấm dấu cộng dưới mẫu bạn thích, có thể chọn nhiều mẫu.", "<b>Gửi cho shop:</b> bấm nút chép lời nhắn, mở chat Shopee của shop rồi dán vào.", "<b>Shop xác nhận:</b> shop xác nhận mẫu và giá. Bạn đồng ý thì đặt hàng, thanh toán trên Shopee.", "<b>Shop in và giao:</b> shop in trong vòng 12 giờ sau khi bạn thanh toán, rồi giao cho đơn vị vận chuyển."],
  faq=[("Đặt trước có phải trả tiền ngay không?", "Không. Chọn mẫu trên trang này chỉ để báo cho shop biết bạn muốn mẫu nào. Bạn chỉ thanh toán trên Shopee sau khi shop xác nhận mẫu, giá và bạn đồng ý."),
   ("Giá đặt trước là bao nhiêu?", "{gia} mỗi chiếc, bằng giá bookmark nhựa cứng của shop ghi nhận trên Shopee ngày {ngay}. Phí giao hàng hiện ra khi bạn đặt trên Shopee."),
   ("Bao lâu thì nhận được bookmark?", "Shop in trong vòng 12 giờ kể từ khi bạn đặt hàng và thanh toán trên Shopee, sau đó giao cho đơn vị vận chuyển. Thời gian giao tới nhà tùy địa chỉ và hiện trên Shopee khi bạn đặt."),
   ("Chọn rồi có đổi mẫu được không?", "Được, khi bạn chưa đặt hàng trên Shopee. Bạn nhắn lại cho shop mẫu và số lượng mới."),
   ("Trang này có lưu thông tin của tôi không?", "Không. Lựa chọn của bạn chỉ nằm trên máy bạn cho tới khi bạn tự dán lời nhắn vào chat Shopee.")])

BO_THE = dict(ab="images/the-loi-chuc-moi/", nhan="THẺ LỜI CHÚC ĐẶT TRƯỚC", loai="Thẻ lời chúc", dv="thẻ", goi="thẻ lời chúc Trưa Hè", sp="58023336755", kt=(540, 860),
  u="/danh-muc/the-loi-chuc-trua-he/", ten="Thẻ lời chúc Trưa Hè", h1="Thẻ lời chúc Trưa Hè: 6 mẫu shop tự thiết kế",
  title="Đặt trước thẻ lời chúc: 6 mẫu vui, dễ thương",
  desc="6 thẻ lời chúc Buổi Trưa Hè tự thiết kế: ăn no ngủ kỹ, gặp đèn xanh, mưa nào rồi cũng tạnh. Giá {gia}/thẻ, đặt trước, in trong 12 giờ.",
  lead="Buổi Trưa Hè tự vẽ sáu thẻ lời chúc từ những thứ quen thuộc: nồi cơm, đèn xanh, ly cà phê phin, cánh diều. Bộ này bán theo hình thức <b>đặt trước</b>: bạn chọn mẫu và số lượng, shop in trong vòng 12 giờ kể từ khi bạn đặt hàng và thanh toán trên Shopee, rồi giao cho đơn vị vận chuyển. Giá <b>{gia} mỗi thẻ</b>, bằng giá thẻ lời chúc đang bán của shop. Hình bên dưới là bản thiết kế, màu in thật có thể hơi khác.",
  mau=[
   ("noi-com", "Ăn no, ngủ kỹ, việc khó tự xuôi", "Nồi cơm điện đang giữ ấm, bên cạnh là chén cơm đầy.", "Hợp tặng bạn cùng phòng, đồng nghiệp hay bỏ bữa."),
   ("den-xanh", "Đi đâu cũng gặp đèn xanh", "Hạt đậu đội nón lá chạy xe máy, trụ đèn giao thông bật xanh cả ba bóng.", "Hợp tặng người sắp đi xa, đổi việc hoặc mới mua xe."),
   ("ca-phe-phin", "Tiền vào như nước, tiền ra nhỏ giọt như cà phê phin", "Ly cà phê sữa dưới chiếc phin nhỏ ra từng giọt vàng.", "Hợp tặng dịp đầu năm, khai trương hoặc bạn mê cà phê."),
   ("canh-dieu", "Cứ bay cao, đã có người giữ dây", "Cánh diều bay trên đồng, hạt đậu đứng dưới giữ dây.", "Hợp tặng con, em hoặc bạn sắp tốt nghiệp, đi học xa."),
   ("ech-la-sen", "Mưa nào rồi cũng tạnh", "Ếch con che lá sen giữa cơn mưa, có hạt đậu ngồi cạnh.", "Hợp tặng người đang có chuyện buồn."),
   ("cuc-pin", "Sạc đầy pin, mai chiến tiếp", "Cục pin đắp chăn ngủ, dây sạc cắm vào ổ điện.", "Hợp tặng người làm việc nhiều hoặc đang mùa thi."),
  ],
  buoc=BO_BM["buoc"],
  faq=[BO_BM["faq"][0], ("Giá đặt trước là bao nhiêu?", "{gia} mỗi thẻ, bằng giá thẻ lời chúc may mắn của shop ghi nhận trên Shopee ngày {ngay}. Phí giao hàng hiện ra khi bạn đặt trên Shopee."),
   ("Bao lâu thì nhận được thẻ?", BO_BM["faq"][2][1]), *BO_BM["faq"][3:]])
BO_DS = [BO_BM, BO_THE]
