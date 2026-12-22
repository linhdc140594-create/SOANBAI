---
name: xu_ly_anh_online
description: Quy trình chuẩn hóa và gom ảnh bài thi học sinh online (chụp từ điện thoại, Zalo, Messenger), tự động xoay đứng EXIF, căn chỉnh khổ A4 và ghép thành file PDF scan chuẩn 2 trang/học sinh cho hệ thống CHAMTHI.
---

# QUY TRÌNH XỬ LÝ ẢNH HỌC SINH ONLINE (PHONE PHOTO TO SCAN PDF)

Khi học sinh học online nộp bài bằng ảnh chụp điện thoại (JPG, PNG, WebP qua Zalo, Messenger, Drive), áp dụng quy trình chuẩn sau để chuyển đổi thành file PDF scan chuẩn sẵn sàng cho hệ thống chấm thi tự động.

---

## 1. NGUYÊN TẮC TỔ CHỨC THƯ MỤC & ĐẶT TÊN ẢNH

Gom tất cả ảnh bài làm vào một thư mục (ví dụ: `anh_online/` hoặc trong thư mục buổi thi `QuanLyChamThi/.../anh_online/`).

### Quy tắc đặt tên file:
Để hệ thống tự động ghép đúng thứ tự từng học sinh (Trang 1: Mặt trước, Trang 2: Mặt sau), đặt tên file có tiền tố số thứ tự:
```text
anh_online/
├── 01_NguyenVanA_p1.jpg   (Mặt trước học sinh 1)
├── 01_NguyenVanA_p2.jpg   (Mặt sau học sinh 1)
├── 02_TranThiB_p1.jpg     (Mặt trước học sinh 2)
├── 02_TranThiB_p2.jpg     (Mặt sau học sinh 2)
├── 03_LeVanC_p1.jpg       (Mặt trước học sinh 3)
└── 03_LeVanC_p2.jpg       (Mặt sau học sinh 3)
```
*Lưu ý:* Hệ thống sử dụng thuật toán sắp xếp tự nhiên (*Natural Sort*), nên các định dạng `1_`, `01_`, `_p1`, `_p2` đều được nhận diện chính xác.

---

## 2. CHẠY LỆNH GHÉP ẢNH TỰ ĐỘNG THÀNH PDF SCAN

Sử dụng công cụ có sẵn `ghep_anh_online.py`:

```powershell
# Cú pháp cơ bản:
python cham_thi/ghep_anh_online.py --input "<thu_muc_anh>" --output "<duong_dan_file_pdf>"

# Ví dụ thực tế:
python cham_thi/ghep_anh_online.py --input "cham_thi/QuanLyChamThi/LOP_9/Tuan_03/Buoi_02/anh_online" --output "cham_thi/QuanLyChamThi/LOP_9/Tuan_03/Buoi_02/scan_online.pdf"
```

### Các tính năng tự động tích hợp:
1. **Khử xoay ngang EXIF (Fix EXIF Orientation):** Điện thoại thông minh thường lưu cờ xoay EXIF khiến ảnh bị nằm ngang khi mở trên máy tính; công cụ tự động xoay ảnh về đúng chiều thực tế.
2. **Ép chuẩn khổ dọc A4 (Portrait):** Nếu học sinh chụp ngang, công cụ tự động xoay 270° để trang luôn ở dạng đứng A4.
3. **Giữ nguyên tỷ lệ (Aspect Ratio) & Căn giữa:** Không kéo giãn méo chữ, chèn lề an toàn 10pt giúp Gemini nhận diện tọa độ không bị mất góc.
4. **Nén tối ưu:** Tự động nén JPEG 85% để file PDF nhẹ, không làm chậm quá trình quét của Gemini.

---

## 3. TIẾP NỐI VÀO QUY TRÌNH CHẤM THI CHUẨN

Sau khi đã tạo file `scan_online.pdf`, thực hiện chấm thi như một file scan máy thông thường:

```powershell
# Bước 2: Quét bài, chấm điểm và xuất cache JSON
python cham_thi/cham_thi_offline.py --buoi "cham_thi/QuanLyChamThi/LOP_9/Tuan_03/Buoi_02" --scan "scan_online.pdf" --action review

# Bước 3: Dập điểm chuẩn LaTeX Overlay xuất file PDF từng học sinh
python cham_thi/cham_thi_offline.py --buoi "cham_thi/QuanLyChamThi/LOP_9/Tuan_03/Buoi_02" --scan "scan_online.pdf" --action apply
```

Kết quả: Mỗi học sinh online sẽ nhận được file PDF bài thi riêng (`HO_TEN_DIEM.pdf`) dập điểm đỏ, nhận xét từng câu và lời phê sư phạm trang trọng như bài thi giấy thông thường.
