/* Sửa file này khi đổi giá, thêm hoặc bớt sản phẩm.
   Sửa xong chạy: python cong-cu/tao_trang.py để cập nhật trang từng sản phẩm. */
const SHOP = {
  name: "Buổi Trưa Hè",
  shopee: "https://shopee.vn/buoitruahe",
  shopId: "294236542",
  priceDate: "24/12/2026", // ngày chép giá từ Shopee
  phone: "", zalo: "", email: "",
  address: "TP. Hồ Chí Minh",
};

/* Danh mục chưa có sản phẩm tự hiện nhãn "Đang cập nhật".
   Thêm sản phẩm có cat trùng id danh mục là nhãn tự mất. */
const CATEGORIES = [
  { id: "thiep", name: "THIỆP & POSTCARD", banner: ["THIỆP", "& POSTCARD"], art: "card" },
  { id: "phong-bi", name: "BÌA THƯ, PHONG BÌ", banner: ["BÌA THƯ", "PHONG BÌ"], art: "envelope" },
  { id: "bookmark", name: "BOOKMARK", banner: ["BOOKMARK", "ĐÁNH DẤU SÁCH"], art: "bookmark" },
  { id: "so-cong", name: "SỔ CÒNG & PHỤ KIỆN SỔ", banner: ["SỔ CÒNG", "& PHỤ KIỆN"], art: "binder" },
  { id: "but", name: "BÚT", banner: ["BÚT GEL", "BÚT BI"], art: "pencup" },
  { id: "hoa-cu", name: "BÚT HIGHLIGHT & HỌA CỤ", banner: ["HIGHLIGHT", "HỌA CỤ"], art: "palette" },
  { id: "so-tay", name: "SỔ TAY & GIẤY NOTE", banner: ["SỔ TAY", "& GIẤY NOTE"], art: "notebook" },
  { id: "tui-kep", name: "TÚI, KẸP TÀI LIỆU & TÚI BÚT", banner: ["TÚI BÚT", "KẸP TÀI LIỆU"], art: "folder" },
  { id: "decor", name: "DECOR BÀN HỌC", banner: ["DECOR", "BÀN HỌC"], art: "lamp" },
  { id: "hoc-tap", name: "DỤNG CỤ HỌC TẬP", banner: ["DỤNG CỤ", "HỌC TẬP"], art: "ruler" },
  { id: "tiet-kiem", name: "SỔ TIẾT KIỆM", banner: ["SỔ", "TIẾT KIỆM"], art: "wallet" },
  { id: "diy", name: "STICKER & DIY", banner: ["STICKER", "& DIY"], art: "sticker" },
  { id: "handmade", name: "PHỤ KIỆN HANDMADE", banner: ["PHỤ KIỆN", "HANDMADE"], art: "gift" },
  { id: "thoi-trang", name: "PHỤ KIỆN THỜI TRANG", banner: ["PHỤ KIỆN", "THỜI TRANG"], art: "bow" },
  { id: "qua-tang", name: "COMBO QUÀ TẶNG", banner: ["COMBO", "QUÀ TẶNG"], art: "gift" },
];

/* id: số cuối trong đường dẫn sản phẩm Shopee. old: giá trước giảm (nếu có). */
const PRODUCTS = [
  { id: "43437497763", cat: "thiep", slug: "thiep-sinh-nhat", short: "Thiệp sinh nhật", name: "Thiệp sinh nhật viết tay - postcard sinh nhật dễ thương", price: 26000, img: "images/43437497763.jpg" },
  { id: "55223216814", cat: "thiep", slug: "thiep-giang-sinh", short: "Thiệp Giáng sinh", name: "Thiệp Giáng sinh viết tay - postcard tặng bạn bè, để bàn trang trí dễ thương", price: 26000, img: "images/55223216814.jpg" },
  { id: "40137522044", cat: "thiep", slug: "thiep-tinh-yeu", short: "Thiệp tình yêu", name: "Thiệp tình yêu viết tay - postcard tỏ tình, tình yêu, tặng người yêu crush", price: 26000, img: "images/40137522044.jpg" },
  { id: "49973297873", cat: "thiep", slug: "thiep-dong-luc", short: "Thiệp động lực", name: "Thiệp viết tay - postcard động lực dễ thương - quà tặng đồng nghiệp bạn bè", price: 26000, img: "images/49973297873.jpg" },
  { id: "51923217267", cat: "thiep", slug: "thiep-giay-khen", short: "Thiệp giấy khen", name: "Thiệp giấy chứng nhận giấy khen viết tay dễ thương tặng sinh nhật tốt nghiệp tình yêu bạn bè", price: 26000, img: "images/51923217267.jpg" },
  { id: "58023336755", cat: "thiep", slug: "the-loi-chuc-may-man", short: "Thẻ lời chúc may mắn", name: "Bộ thẻ lời chúc may mắn hình hoạt hình tiếng Việt dễ thương", price: 15000, img: "images/58023336755.jpg" },
  { id: "52423270379", cat: "phong-bi", slug: "bao-thu-trang-a6", short: "Bao thư trắng A6", name: "Bao thư trắng nắp xéo A6 16x11cm dày dặn", price: 6000, off: 40, img: "images/52423270379.jpg" },
  { id: "51173408055", cat: "bookmark", slug: "bookmark-nhua", short: "Bookmark nhựa cứng", name: "Bookmark đánh dấu sách nhựa cứng dễ thương", price: 15000, img: "images/51173408055.jpg" },
];

const PAGES = {
  "mua-hang": { title: "Hướng dẫn mua hàng", steps: ["Chọn sản phẩm bạn thích trên trang này.", "Bấm “Mua trên Shopee” để mở đúng sản phẩm đó trong gian hàng Buổi Trưa Hè.", "Chọn mẫu, số lượng rồi đặt hàng và thanh toán trên Shopee."] },
  "van-chuyen": { title: "Chính sách vận chuyển", text: "Đơn hàng được đặt và giao qua Shopee, nên phí và thời gian giao hiển thị khi bạn đặt hàng trên Shopee.", link: ["Xem chính sách vận chuyển của Shopee", "https://help.shopee.vn/portal/article/77250"] },
  "doi-tra": { title: "Đổi trả và hoàn tiền", text: "Yêu cầu trả hàng hoặc hoàn tiền được gửi ngay trong đơn hàng trên Shopee.", link: ["Xem chính sách trả hàng của Shopee", "https://help.shopee.vn/portal/article/77251"] },
};
