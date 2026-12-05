# Sổ tay chứng khoán – Hệ thống đánh sóng 3

Sổ tay tra cứu 481 mục về phương pháp đánh sóng 3, gói gọn trong **một file HTML** (`index.html`). Mở bằng trình duyệt là dùng được, kể cả trên điện thoại.

Dự án cá nhân, tổng hợp từ tài liệu tự học: Tinh hoa chứng khoán, Bài sóng 3 mạnh nhất, Hệ thống đánh sóng 3 mạnh nhất, Sóng Elliott, ghi chép Minervini.

## Cấu trúc

Mỗi mục đi theo: **vấn đề – bản chất – cách xử lý**, kèm vì sao đúng, sai lầm hay gặp, hình chart thật và liên kết về mục gốc.

| Nhóm | Nội dung |
|---|---|
| ★ Bắt đầu | Checklist 1 trang, chuỗi cốt lõi, xếp hạng bài, 12 bài hạng 2 |
| ★ Bản đồ | Bản đồ phương pháp, quy trình |
| Bước 0 | Tư duy, vì sao chỉ đánh sóng 3, đọc sóng, Minervini |
| Bước 1 | Thị trường chung, tương quan VN-Index |
| Bước 2 | Chọn cổ: siêu cổ, dòng tiền, cơ bản, RS, ngành mạnh |
| Bước 3 | Điểm mua: sóng 2, vol panic, breakout, nền giá, 4 bài mạnh nhất |
| Bước 4 | Rủi ro, bán |
| Bước 5 | Elliott (chỉ để dự đoán), điều chỉnh, các bẫy |
| Học qua mã thật | Ca thực chiến |

## Cách dùng

1. Tải `index.html` về và mở bằng trình duyệt; hoặc
2. Bật **GitHub Pages** (Settings → Pages → Deploy from branch → `main` / root) để có link xem trực tiếp.

## Bản tải về (offline)

Thư mục `dist/` (bấm vào file → nút **Download raw file**):

| File | Nội dung |
|---|---|
| `dist/So-tay-chung-khoan-song-3-offline.html` | **1 file HTML duy nhất** (~100 MB), nhúng sẵn 920 ảnh — tải về mở bằng trình duyệt, không cần mạng, không cần thư mục `img/`. Ảnh được nén nhẹ (WebP q75) để file vừa giới hạn 100 MB của GitHub. |
| `dist/So-tay-chung-khoan-song-3-day-du.zip` | **Bộ đầy đủ** (~87 MB): `index.html`, `img/` (ảnh gốc), `sw.js`, `manifest.json`, `README.md`, icon. Giải nén rồi mở `index.html`. |

Tạo lại bản offline sau khi sửa sổ tay:

```bash
python3 tools/build_offline.py          # ra dist/So-tay-chung-khoan-song-3-offline.html
```

Bản tạo từ ảnh gốc nặng ~119 MB (vượt 100 MB nên không đưa lên GitHub được, chỉ dùng để lưu trên máy). Muốn đẩy lên thì nén ảnh trước (ví dụ WebP chất lượng 75) vào một thư mục tạm rồi chạy với `-s <thư mục tạm>`.

## Lưu ý

Nội dung chỉ để tham khảo, trao đổi kiến thức; không phải khuyến nghị đầu tư.
