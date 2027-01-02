# Nội dung các trang: danh mục, tất cả sản phẩm, hướng dẫn mua hàng, giới thiệu.
# [[gia:ID]], [[sp:ID|chữ]], [[ngay]] được thay tự động (giá lấy từ js/data.js).
SN, GS, TY, DL, GK, TC, BT, BM = "43437497763", "55223216814", "40137522044", "49973297873", "51923217267", "58023336755", "52423270379", "51173408055"

# Một dòng cho mỗi sản phẩm trong bảng giá: (hợp dịp, điểm đáng chú ý)
BANG = {
 SN: ("Sinh nhật", "2 mẫu trong ảnh: “Háp bi new tuổi” và “Happy Birthday”"),
 GS: ("Giáng sinh", "2 mẫu trong ảnh: “Giáng sinh an lành” và “Merry Xmas”"),
 TY: ("Valentine, kỷ niệm, tỏ tình", "4 mẫu trong ảnh, có giấy chứng nhận tình yêu"),
 DL: ("Động viên, chia tay đồng nghiệp", "4 tranh vẽ kèm lời nhắn tiếng Việt"),
 GK: ("Tốt nghiệp, sinh nhật, khen bạn bè", "4 mẫu trong ảnh, có dòng trống điền tên"),
 TC: ("Trước kỳ thi, năm mới, khai trương", "Thẻ in sẵn câu chúc, không cần viết thêm"),
 BT: ("Gửi thư tay, đựng thiệp", "Bao 16 x 11 cm, đựng vừa giấy A6"),
 BM: ("Mùa học, tặng kèm sách", "Nhựa cứng, 3 mẫu trong ảnh"),
}

DANH_MUC = {
"thiep": dict(ten="Thiệp & postcard", h1="Thiệp viết tay và postcard dễ thương", title="Mua thiệp viết tay ở đâu? 6 loại từ 15.000₫",
  desc="Thiệp viết tay dễ thương cho sinh nhật, người yêu, bạn thân, thầy cô. 6 loại từ 15.000₫ đến 26.000₫. Xem hình, chọn theo người nhận, đặt trên Shopee.",
  lead=f"Buổi Trưa Hè có sáu loại thiệp hình hoạt hình: năm loại để viết tay giá [[gia:{SN}]] và thẻ lời chúc in sẵn giá [[gia:{TC}]]. Chọn nhanh theo dịp: sinh nhật lấy thiệp sinh nhật, lễ tốt nghiệp lấy thiệp giấy khen, trước kỳ thi lấy thẻ lời chúc may mắn.",
  than=f"""<h2>Nên chọn thiệp nào?</h2>
<h3>Theo người nhận</h3><ul>
<li><b>Bạn thân:</b> [[sp:{SN}|thiệp sinh nhật]] mẫu “Háp bi new tuổi”, hoặc [[sp:{GK}|thiệp giấy khen]] mẫu “Bạn giỏi” để điền tên người nhận.</li>
<li><b>Người yêu, crush:</b> [[sp:{TY}|thiệp tình yêu]]. Mẫu “Đưa tay đây nào, mãi bên nhau bạn nhớ” nhẹ nhàng, hợp với người mới quen.</li>
<li><b>Đồng nghiệp, thầy cô:</b> [[sp:{DL}|thiệp động lực]], vì lời nhắn không gắn với tình yêu hay sinh nhật.</li>
<li><b>Bạn sắp đi thi:</b> [[sp:{TC}|thẻ lời chúc may mắn]] có câu “Học đâu nhớ đó, thi tới đâu đậu tới đó”.</li></ul>
<h3>Muốn tự viết hay có sẵn lời chúc?</h3>
<p>Thích tự tay viết thì chọn thiệp postcard hoặc thiệp giấy khen. Không biết viết gì hoặc cần tặng nhiều người, chọn thẻ lời chúc vì mỗi thẻ đã in sẵn một câu. Bạn cũng có thể xem <a href="/bai-viet/viet-gi-trong-thiep/">gợi ý lời chúc theo từng dịp</a>.</p>
<h2>Thiệp giấy hay thiệp online?</h2>
<table class="xuong"><thead><tr><th>So sánh</th><th>Thiệp giấy</th><th>Thiệp online</th></tr></thead><tbody>
<tr><td>Giá</td><td>[[gia:{TC}]] đến [[gia:{SN}]]</td><td>Miễn phí</td></tr>
<tr><td>Cách nhận</td><td>Giao hàng qua Shopee</td><td>Gửi link, ảnh hoặc clip ngay</td></tr>
<tr><td>Hợp nhất khi</td><td>Trao tay, kèm quà, muốn giữ lại</td><td>Người nhận ở xa, cần gửi gấp</td></tr></tbody></table>
<p>Muốn gửi ngay, bạn <a href="/thiet-ke-thiep/">tự thiết kế thiệp online</a> trên trang này.</p>""",
  faq=[("Thiệp của Buổi Trưa Hè giá bao nhiêu?", f"Thiệp sinh nhật, Giáng sinh, tình yêu, động lực và giấy khen giá [[gia:{SN}]]. Thẻ lời chúc may mắn giá [[gia:{TC}]]. Giá ghi nhận ngày [[ngay]], chưa gồm phí giao hàng."),
   ("Mua thiệp có kèm bao thư không?", f"Bạn xem phần mô tả và phân loại trên Shopee để biết mỗi lựa chọn gồm những gì. Shop có bán riêng [[sp:{BT}|bao thư trắng A6]] giá [[gia:{BT}]]."),
   ("Có thiệp điền tên người nhận không?", f"Có. [[sp:{GK}|Thiệp giấy khen]] và mẫu giấy chứng nhận trong bộ [[sp:{TY}|thiệp tình yêu]] đều có dòng trống để điền tên.")]),
}

TAT_CA = dict(h1="Tất cả sản phẩm và bảng giá", title="Giá thiệp sinh nhật, tình yêu, bao thư từ 6.000₫",
  desc="Bảng giá thiệp sinh nhật, tình yêu, động lực, giấy khen 26.000₫; thẻ lời chúc, bookmark 15.000₫; bao thư A6 6.000₫. Xem hình từng món rồi đặt trên Shopee.",
  lead=f"Buổi Trưa Hè đang có {len(BANG)} sản phẩm, giá từ [[gia:{BT}]] đến [[gia:{SN}]]: năm loại thiệp viết tay, thẻ lời chúc may mắn, bao thư trắng A6 và bookmark nhựa cứng. Tất cả đặt hàng qua Shopee.",
  faq=[("Giá trên trang có phải giá mới nhất không?", "Giá trên trang được ghi nhận ngày [[ngay]]. Shopee có thể thay đổi giá và khuyến mại, nên giá khi đặt hàng trên Shopee là giá đúng."),
   ("Sản phẩm nào đang giảm giá?", f"Tại ngày ghi nhận [[ngay]], [[sp:{BT}|bao thư trắng A6]] đang giảm 40%, còn [[gia:{BT}]]."),
   ("Sản phẩm nào rẻ nhất?", f"[[sp:{BT}|Bao thư trắng A6]] giá [[gia:{BT}]]. Tiếp theo là thẻ lời chúc may mắn và bookmark, mỗi loại [[gia:{TC}]].")])

MUA_HANG = dict(h1="Hướng dẫn mua hàng, vận chuyển và đổi trả", title="Cách mua hàng, vận chuyển, đổi trả",
  desc="Cách đặt thiệp và văn phòng phẩm của Buổi Trưa Hè qua Shopee trong 3 bước, cách xem phí giao hàng và gửi yêu cầu đổi trả, hoàn tiền.",
  lead="Buổi Trưa Hè bán hàng qua gian hàng Shopee shopee.vn/buoitruahe. Bạn chọn sản phẩm trên trang này, bấm “Mua trên Shopee”, rồi đặt hàng và thanh toán trên Shopee. Mẫu shop tự thiết kế chưa đăng trên Shopee thì bạn đặt bằng cách nhắn tin fanpage. Trang web không nhận tiền trực tiếp.",
  than="""<h2>Đặt hàng trong 3 bước</h2><ol>
<li><b>Chọn sản phẩm:</b> xem <a href="/san-pham/">tất cả sản phẩm và bảng giá</a>, bấm vào món bạn thích.</li>
<li><b>Mở Shopee:</b> bấm “Mua trên Shopee” để tới đúng sản phẩm đó trong gian hàng Buổi Trưa Hè.</li>
<li><b>Đặt hàng:</b> chọn mẫu, số lượng, địa chỉ rồi thanh toán trên Shopee.</li></ol>
<h2 id="dat-qua-fanpage">Mẫu chưa có trên Shopee thì đặt thế nào?</h2><p>Các mẫu <a href="/danh-muc/phieu-qua/">phiếu quà</a>, <a href="/danh-muc/the-chuc-may-man-ve-tay/">thẻ chúc may mắn vẽ tay</a>, <a href="/danh-muc/thiep-giay-to-vui/">thiệp giấy tờ vui</a>, <a href="/danh-muc/thiep-valentine/">thiệp Valentine</a>, <a href="/danh-muc/bookmark-tet/">bookmark Tết</a>, <a href="/danh-muc/bookmark-trua-he/">bookmark Trưa Hè</a> và <a href="/danh-muc/the-loi-chuc-trua-he/">thẻ lời chúc Trưa Hè</a> do shop tự thiết kế, in theo đơn. Bạn chọn mẫu, số lượng trên trang rồi bấm “Nhắn fanpage để đặt mẫu”. Lời nhắn được soạn sẵn, bạn gửi đi là shop trả lời giá, phí giao và cách thanh toán. Riêng <a href="https://shopee.vn/product/294236542/47224078471" target="_blank" rel="noopener">bộ 8 phiếu quà</a> và <a href="https://shopee.vn/product/294236542/53974090697" target="_blank" rel="noopener">thiệp giấy tờ vui</a> đã có trên Shopee, bạn mua ở đâu cũng được.</p>
<h2 id="van-chuyen">Vận chuyển</h2><p>Đơn hàng được giao qua Shopee. Phí và ngày giao dự kiến hiện ra khi bạn nhập địa chỉ lúc đặt hàng. Nếu mua cho một dịp cụ thể, bạn xem ngày giao dự kiến trước khi thanh toán.</p>
<p><a href="https://help.shopee.vn/portal/article/77250" target="_blank" rel="noopener">Xem chính sách vận chuyển của Shopee</a></p>
<h2 id="tet">Mua hàng dịp Tết 2027</h2><p>Buổi Trưa Hè <b>phục vụ xuyên Tết</b> Đinh Mùi: bạn vẫn đặt trên Shopee và nhắn tin fanpage như thường. Riêng thời gian giao tới nhà là do đơn vị vận chuyển, dịp Tết có thể chậm hơn ngày thường. Cần thiệp đúng ngày thì bạn đặt sớm vài hôm.</p>
<h2 id="doi-tra">Đổi trả và hoàn tiền</h2><p>Yêu cầu trả hàng hoặc hoàn tiền được gửi ngay trong đơn hàng trên Shopee, theo điều kiện và thời hạn của Shopee. Bạn nên chụp ảnh sản phẩm khi mở gói hàng để tiện đối chiếu.</p>
<p><a href="https://help.shopee.vn/portal/article/77251" target="_blank" rel="noopener">Xem chính sách trả hàng của Shopee</a></p>
<h2 id="lien-he">Liên hệ shop</h2><p>Cần hỏi mẫu, hỏi đơn hoặc cần giúp, bạn gọi <a href="tel:+84867259148">0867 259 148</a>, hoặc <a href="https://m.me/buoitruahe.shop" target="_blank" rel="noopener">nhắn tin fanpage</a>.</p><p>Địa chỉ shop: Số 6 Bế Văn Đàn, phường Tân Bình, TP. Hồ Chí Minh. Muốn ghé tận nơi, bạn gọi hỏi trước giúp shop.</p>""",
  faq=[("Tết 2027 shop có nghỉ không?", "Không, Buổi Trưa Hè phục vụ xuyên Tết Đinh Mùi 2027. Bạn vẫn đặt hàng trên Shopee và nhắn tin fanpage như thường. Riêng thời gian giao tới nhà là do đơn vị vận chuyển, dịp Tết có thể chậm hơn ngày thường."),
   ("Mua trực tiếp trên trang này được không?", "Không. Trang này giới thiệu sản phẩm, còn không thu tiền. Hàng có sẵn đặt trên Shopee, mẫu shop tự thiết kế thì nhắn tin fanpage Buổi Trưa Hè."),
   ("Có giao hàng toàn quốc không?", "Đơn hàng giao qua Shopee. Bạn nhập địa chỉ khi đặt hàng để biết Shopee có giao tới nơi và phí bao nhiêu."),
   ("Địa chỉ shop Buổi Trưa Hè ở đâu?", "Shop ở số 6 Bế Văn Đàn, phường Tân Bình, TP. Hồ Chí Minh."),
   ("Số điện thoại của shop Buổi Trưa Hè là gì?", "Số liên hệ của shop là <a href=\"tel:+84867259148\">0867 259 148</a>."),
   ("Muốn hỏi shop về mẫu còn hàng thì nhắn ở đâu?", "Bạn nhắn trong mục Chat ngay tại <a href=\"https://shopee.vn/buoitruahe\" target=\"_blank\" rel=\"noopener\">gian hàng Buổi Trưa Hè trên Shopee</a>, hoặc <a href=\"https://m.me/buoitruahe.shop\" target=\"_blank\" rel=\"noopener\">nhắn tin fanpage</a>.")])

GIOI_THIEU_TRANG = dict(h1="Giới thiệu shop Buổi Trưa Hè", title="Giới thiệu shop thiệp và văn phòng phẩm",
  desc="Buổi Trưa Hè (buoitruahe) là shop thiệp và văn phòng phẩm ở TP. Hồ Chí Minh, bán qua Shopee. Shop bán gì, mua ở đâu, trang web có gì.",
  than=f"""<h2>Thông tin nhanh</h2><table><tbody>
<tr><th>Tên shop</th><td>Buổi Trưa Hè (Buổi Trưa Hè shop), viết liền là buoitruahe</td></tr>
<tr><th>Lĩnh vực</th><td>Thiệp viết tay, thẻ lời chúc, bao thư, bookmark</td></tr>
<tr><th>Địa chỉ</th><td>Số 6 Bế Văn Đàn, phường Tân Bình, TP. Hồ Chí Minh</td></tr>
<tr><th>Điện thoại</th><td><a href="tel:+84867259148">0867 259 148</a></td></tr>
<tr><th>Nơi bán</th><td><a href="https://shopee.vn/buoitruahe" target="_blank" rel="noopener">shopee.vn/buoitruahe</a></td></tr>
<tr><th>YouTube</th><td><a href="https://www.youtube.com/@buoitruahe" target="_blank" rel="noopener">youtube.com/@buoitruahe</a></td></tr>
<tr><th>TikTok</th><td><a href="https://www.tiktok.com/@buoitruahe_" target="_blank" rel="noopener">tiktok.com/@buoitruahe_</a></td></tr>
<tr><th>Fanpage</th><td><a href="https://www.facebook.com/buoitruahe.shop" target="_blank" rel="noopener">facebook.com/buoitruahe.shop</a></td></tr>
<tr><th>Khoảng giá</th><td>[[gia:{BT}]] đến [[gia:{SN}]] (ngày [[ngay]])</td></tr>
<tr><th>Đánh giá</th><td>4,9/5 từ 21 lượt trên Shopee (ngày [[ngay]])</td></tr>
<tr><th>Trang web</th><td>buoitruahe.shop</td></tr></tbody></table>
<h2>Shop bán gì</h2><ul>
<li><a href="/danh-muc/thiep/">Thiệp và postcard</a>: sinh nhật, Giáng sinh, tình yêu, động lực, giấy khen và thẻ lời chúc may mắn.</li>
<li>[[sp:{BT}|Bao thư trắng A6]]: nắp xéo, kích thước 16 x 11 cm.</li>
<li>[[sp:{BM}|Bookmark nhựa cứng]]: hình hoạt hình, câu cổ vũ việc học.</li></ul>
<h2>Trang web này có gì</h2><ul>
<li><a href="/san-pham/">Bảng giá</a> và thông tin từng sản phẩm.</li>
<li><a href="/thiet-ke-thiep/">Công cụ tự thiết kế thiệp online</a>, miễn phí, gửi được bằng link, ảnh hoặc clip.</li>
<li><a href="/bai-viet/">Bài hướng dẫn</a> về lời chúc, quà tặng nhỏ và thư tay.</li></ul>
<h2>Thông tin trên trang lấy từ đâu</h2><p>Tên, giá và mẫu sản phẩm lấy từ gian hàng Shopee và ảnh sản phẩm của shop. Giá có ghi ngày ghi nhận. Khi trang và Shopee khác nhau, bạn theo thông tin trên Shopee.</p>""",
  faq=[("Buổi Trưa Hè ở trang này là gì?", "Là tên một shop thiệp và văn phòng phẩm tại TP. Hồ Chí Minh. Shop trùng tên với bài thơ “Buổi trưa hè”, trang này không nói về bài thơ."),
   ("Shop có cửa hàng để tới mua trực tiếp không?", "Shop ở số 6 Bế Văn Đàn, phường Tân Bình, TP. Hồ Chí Minh. Shop bán qua Shopee và nhận đặt mẫu tự thiết kế qua fanpage. Muốn ghé tận nơi, bạn gọi <a href=\"tel:+84867259148\">0867 259 148</a> hỏi trước."),
   ("Trang web chính thức của shop là gì?", "Là buoitruahe.shop. Gian hàng để đặt mua là shopee.vn/buoitruahe, fanpage là facebook.com/buoitruahe.shop, kênh YouTube là youtube.com/@buoitruahe, TikTok là tiktok.com/@buoitruahe_.")])
