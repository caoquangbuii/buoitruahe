"""Bài giới thiệu 6 thẻ lời chúc và 3 bookmark shop tự thiết kế. Được nối vào BAI_KHAC trong tao_trang.py."""
from bo_bookmark import BO_THE, BO_BM
T, B = BO_THE["u"], BO_BM["u"]
THE = [
 ("den-xanh", "Chúc người sắp đi xa, đổi việc: “Đi đâu cũng gặp đèn xanh”", "Hạt đậu đội nón lá chạy xe máy, trụ đèn bật xanh cả ba bóng. Đèn xanh nghĩa là được đi tiếp, nên câu này hợp với người sắp chuyển chỗ làm, đi học xa hoặc mới mua xe.",
  ["Chỗ mới, đường mới, chúc bạn đi đâu cũng thông.", "Đi cẩn thận nha, tới nơi nhớ nhắn mình."]),
 ("noi-com", "Nhắc bạn hay bỏ bữa: “Ăn no, ngủ kỹ, việc khó tự xuôi”", "Nồi cơm điện đang bật nút giữ ấm, bên cạnh là chén cơm đầy. Câu này giống lời người nhà dặn hơn là lời chúc, hợp với bạn cùng phòng, đồng nghiệp hoặc em út mới lên thành phố.",
  ["Việc để đó, ăn trưa đi đã.", "Tối nay ngủ sớm nha, mai tính tiếp."]),
 ("ca-phe-phin", "Chúc khai trương, năm mới: “Tiền vào như nước, tiền ra nhỏ giọt như cà phê phin”", "Chiếc phin nhỏ từng giọt vàng xuống ly cà phê sữa. Đây là cách nói vui của câu chúc “tiền vô như nước”, hợp dịp đầu năm, khai trương hoặc tặng người mê cà phê.",
  ["Chúc quán đông khách từ sáng tới tối.", "Năm nay kiếm nhiều, xài ít, nhớ khao mình một ly."]),
 ("canh-dieu", "Tặng con, em sắp tốt nghiệp: “Cứ bay cao, đã có người giữ dây”", "Cánh diều bay trên đồng, hạt đậu đứng dưới giữ dây. Người nhận hiểu rằng cứ thử điều mới, vẫn có người ở nhà chờ. Thẻ này hợp để cha mẹ, anh chị hoặc thầy cô tặng.",
  ["Con cứ đi, mệt thì về nhà.", "Chúc mừng tốt nghiệp, chị luôn ở đây nha."]),
 ("ech-la-sen", "An ủi người đang buồn: “Mưa nào rồi cũng tạnh”", "Ếch con che lá sen giữa cơn mưa, cạnh bên có hạt đậu ngồi cùng. Khi bạn mình đang buồn, một câu ngắn thường dễ nhận hơn lời khuyên dài.",
  ["Không cần trả lời đâu, mình chỉ muốn bạn biết có mình ở đây.", "Khi nào muốn đi ăn thì gọi mình."]),
 ("cuc-pin", "Tặng người làm việc nhiều, mùa thi: “Sạc đầy pin, mai chiến tiếp”", "Cục pin đắp chăn ngủ, dây sạc cắm vào ổ điện. Câu này vừa khen người ta đã cố gắng, vừa nhắc đi nghỉ. Hợp với bạn đang ôn thi hoặc đồng nghiệp vừa chạy xong việc gấp.",
  ["Hôm nay vậy là giỏi rồi, nghỉ thôi.", "Thi xong mình đi trà sữa nha."]),
]
ten = {m: t for m, t, *_ in BO_THE["mau"]}
def the(m, h, mo, loi):
    return f'''<h2 id="{m}">{h}</h2>
<div class="the-bai"><a href="{T}#{m}"><img src="/{BO_THE["ab"]}{m}.jpg" alt="Thẻ lời chúc {ten[m]}, thiết kế của Buổi Trưa Hè" width="540" height="860" loading="lazy"></a><div><p>{mo}</p><p><b>Lời nhắn viết kèm:</b></p><ul>{"".join(f"<li>{x}</li>" for x in loi)}</ul></div></div>'''
BAI_THE_CHUC = [dict(slug="the-loi-chuc-de-thuong", ngay="2026-12-25", img="58023336755", nut="Thẻ lời chúc dễ thương", nho="images/bai/the-loi-chuc-de-thuong-nho.jpg",
  anh=("images/bai/the-loi-chuc-de-thuong.jpg", "Năm thẻ lời chúc dễ thương của Buổi Trưa Hè: nồi cơm, đèn xanh, ếch che lá sen, cánh diều và cục pin", 1200, 630),
  tt="Thẻ lời chúc dễ thương: 6 câu chúc ngắn, tặng ai",
  title="Thẻ lời chúc dễ thương: 6 câu chúc ngắn và cách chọn theo người nhận",
  desc="6 câu chúc ngắn, dễ thương in trên thẻ do Buổi Trưa Hè tự thiết kế: chúc đi xa, khai trương, mùa thi, an ủi bạn buồn. Kèm lời nhắn viết tay cho từng mẫu.",
  lead="Muốn chọn thẻ lời chúc cho đúng người, bạn nhìn vào chuyện họ đang gặp: sắp đi xa thì chúc “Đi đâu cũng gặp đèn xanh”, đang buồn thì chọn “Mưa nào rồi cũng tạnh”, đang mùa thi thì “Sạc đầy pin, mai chiến tiếp”. Dưới đây là sáu mẫu thẻ do Buổi Trưa Hè tự vẽ, kèm lời nhắn ngắn để bạn viết thêm.",
  than=f"""<h2 id="chon-nhanh">Bảng chọn nhanh: tặng ai, chọn câu nào?</h2>
<table class="xuong"><thead><tr><th>Người nhận</th><th>Câu chúc trên thẻ</th><th>Hình vẽ</th></tr></thead><tbody>
<tr><td>Sắp đi xa, đổi việc, mới mua xe</td><td>{ten["den-xanh"]}</td><td>Đèn giao thông</td></tr>
<tr><td>Hay bỏ bữa, thức khuya</td><td>{ten["noi-com"]}</td><td>Nồi cơm điện</td></tr>
<tr><td>Khai trương, đầu năm</td><td>{ten["ca-phe-phin"]}</td><td>Phin cà phê</td></tr>
<tr><td>Sắp tốt nghiệp, đi học xa</td><td>{ten["canh-dieu"]}</td><td>Cánh diều</td></tr>
<tr><td>Đang có chuyện buồn</td><td>{ten["ech-la-sen"]}</td><td>Ếch che lá sen</td></tr>
<tr><td>Ôn thi, làm việc nhiều</td><td>{ten["cuc-pin"]}</td><td>Cục pin đi ngủ</td></tr>
</tbody></table>
{"".join(the(*x) for x in THE)}
<h2 id="tang-kem-sach">Tặng kèm sách thì chọn bookmark</h2>
<p>Người nhận thích đọc sách thì bookmark dùng được lâu hơn. Shop cũng tự vẽ ba mẫu <a href="{B}">bookmark Trưa Hè</a>:</p>
<ul>{"".join(f'<li><a href="{B}#{m}"><b>{t}</b></a>: {mo[0].lower() + mo[1:]}</li>' for m, t, mo, _ in BO_BM["mau"])}</ul>
<h2 id="cach-tang">Cách tặng thẻ lời chúc cho có tình</h2>
<ol><li><b>Chọn theo chuyện của người nhận</b>, đừng chọn theo hình mình thích.</li><li><b>Viết thêm một câu riêng</b> trên mẩu giấy nhỏ, có tên người nhận và một chi tiết chỉ hai người biết.</li><li><b>Đặt ở chỗ họ dễ thấy:</b> kẹp vào sổ, để trên bàn làm việc hoặc bỏ chung hộp quà.</li></ol>
<p>Cần câu dài hơn để viết tay, bạn xem <a href="/bai-viet/viet-gi-trong-thiep/">gợi ý lời chúc theo từng dịp</a>.</p>
<h2 id="dat-truoc">Đặt trước thẻ như thế nào, giá bao nhiêu?</h2>
<p>Sáu mẫu này bán theo hình thức đặt trước, giá <b>[[gia:58023336755]] một thẻ</b>, chưa gồm phí giao hàng. Bạn chọn mẫu và số lượng ở <a href="{T}">trang thẻ lời chúc Trưa Hè</a>, bấm nút nhắn tin fanpage, rồi chốt đơn khi shop xác nhận. Shop in trong vòng 12 giờ sau khi bạn thanh toán, sau đó giao cho đơn vị vận chuyển.</p>
<p>Hình trong bài là bản thiết kế, màu in thật có thể hơi khác.</p>""",
  faq=[("Câu chúc ngắn nào dễ thương để ghi lên thẻ?", "Bạn có thể dùng: “Đi đâu cũng gặp đèn xanh”, “Ăn no, ngủ kỹ, việc khó tự xuôi”, “Mưa nào rồi cũng tạnh” hoặc “Sạc đầy pin, mai chiến tiếp”. Câu ngắn, nói về chuyện hằng ngày thì dễ nhớ."),
   ("Thẻ lời chúc khác thiệp ở chỗ nào?", "Thẻ lời chúc nhỏ và in sẵn câu chúc, hợp để tặng nhanh hoặc bỏ kèm quà. Thiệp có chỗ trống để bạn tự viết lời dài hơn."),
   ("Nên tặng thẻ lời chúc cho bạn đang buồn không?", "Nên, nếu lời ngắn và không khuyên bảo. Mẫu “Mưa nào rồi cũng tạnh” hợp trường hợp này, kèm một câu như “có mình ở đây”."),
   ("Mua thẻ lời chúc Trưa Hè ở đâu?", f'Bạn chọn mẫu tại <a href="{T}">trang đặt trước</a> của Buổi Trưa Hè, sau đó nhắn tin fanpage để đặt. Shop xác nhận mẫu, giá và cách thanh toán trong tin nhắn.'),
   ("Hình trên thẻ có phải shop tự thiết kế không?", "Có. Sáu mẫu thẻ và ba mẫu bookmark đều là thiết kế riêng của Buổi Trưa Hè. Hạt đậu đội nón lá là nhân vật của shop.")])]
