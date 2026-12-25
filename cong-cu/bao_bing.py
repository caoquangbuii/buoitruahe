# Báo các trang mới hoặc vừa sửa cho Bing (IndexNow). Bing cung cấp kết quả cho Copilot và một số công cụ AI khác.
# Chạy sau khi trang đã cập nhật trên mạng. Thêm chữ "het" để báo toàn bộ trang.
import re, json, sys, datetime, urllib.request, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
khoa = next(f.stem for f in R.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", f.stem))
nay = datetime.date.today().isoformat()
ds = [u for u, d in re.findall(r"<url><loc>([^<]+)</loc><lastmod>([^<]+)", (R/"sitemap.xml").read_text("utf-8")) if d == nay or "het" in sys.argv]
if not ds: sys.exit("Hôm nay không có trang nào đổi.")
goi = json.dumps({"host": "buoitruahe.shop", "key": khoa, "keyLocation": f"https://buoitruahe.shop/{khoa}.txt", "urlList": ds}).encode()
tl = urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", goi, {"Content-Type": "application/json; charset=utf-8"}), timeout=20)
print("Đã báo", len(ds), "trang, mã trả lời", tl.status)
