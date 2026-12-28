---
name: quy_trinh_cham_thi
description: Quy trình chấm thi tự động Toán THCS bằng Gemini-3.8-Flash / DeepSeek-V4-Pro AI và PyMuPDF + XeLaTeX. Mặc định chạy 1 chạm tự động toàn diện khi có file scan hoặc yêu cầu chấm bài; hỗ trợ chạy tách lẻ từng bước khi được yêu cầu đích danh.
---

# QUY TRÌNH CHẤM THI TINH GỌN (CHUẨN TOÁN THCS)

## ⚡ 1. CHẾ ĐỘ MẶC ĐỊNH: CHẤM 1 CHẠM (1-CLICK AUTO PIPELINE)
Khi người dùng cung cấp file scan bài thi hoặc yêu cầu "chấm bài" / "chấm ca này", Agent **CHẠY NGAY 1 LỆNH DUY NHẤT** để hoàn tất toàn bộ quy trình từ A đến Z:

```bash
python cham_thi/cham_thi_offline.py --scan "<path_file_scan.pdf>"
# hoặc theo buổi:
python cham_thi/cham_thi_offline.py --buoi "<path_buoi_thi>"
```

### Các bước tự động diễn ra trong 1 lần chấm:
1. **Kiểm tra Ma trận Barem**: Nếu chưa có ma trận JSON, hệ thống tự động đồng bộ đề gốc từ `soan_de/` (hoặc kho `SACH`) và gọi AI (`gemini-3.8-flash`) tạo ma trận Barem chi tiết.
2. **Quét bài thi học sinh**: AI `gemini-3.8-flash` quét bài thi đa luồng, nhận diện nét chữ, chấm trắc nghiệm & tự luận sư phạm chi tiết và lưu `gemini_cache_*.json`.
3. **Dập điểm & Xuất file PDF**: XeLaTeX Overlay dập điểm thẩm mỹ và xuất trực tiếp toàn bộ bài thi `HO_TEN_DIEM.pdf` vào thư mục `ket_qua/<scan>/hoc_sinh/pdf/`.
4. **Bước cuối bắt buộc — Đồng bộ Google Drive (2 nhánh song song) & Xuất Link chia sẻ**:
   - Script tự động copy song song sang 2 nhánh trên `G:\My Drive\DIEM THI\`:
     - **Nhánh Theo Tuần:** `G:\My Drive\DIEM THI\<Năm học>\<Tuần>\<Khối>\<Nhóm lớp_Buổi>\` (toàn bộ PDF + `00_BANG_DIEM.pdf` để gửi Zalo lớp).
     - **Nhánh Hồ sơ học sinh:** `G:\My Drive\DIEM THI\HO_SO_HOC_SINH\<Năm học>\<Khối>\<Lớp>\<Họ và tên>\<WWBB>_<HO_TEN>_<DIEM>.pdf` (VD: `1401_DUONG_HOANG_THIEN_9.5.pdf`, lưu xuyên suốt cả năm theo từng em).
   - **Tự động dọn file nặng cục bộ sau khi lên Drive:** Ngay sau khi xác minh đủ 100% PDF trên `G:\My Drive\DIEM THI\...` (khớp dung lượng), hệ thống tự động xóa `hoc_sinh/pdf/`, `hoc_sinh/tex/`, `anh_bai_thi/`, `file_scan/*.pdf` (và file gốc trong `SCAN_GOP/DA_XU_LY/` khi mọi lớp đều chấm xong), tự cập nhật link trong `BANG_DIEM.md` sang ổ `G:\`. Luôn giữ lại `BANG_DIEM.md`, `gemini_cache_*.json`, `de_goc/`, `danh_sach_*.csv`. Dùng cờ `--keep-local` nếu cần giữ lại file cục bộ.
   - Nếu log cuối cùng in ra `[DRIVE_LINK_PENDING]` (thư mục tuần/lớp mới chưa có trong `cham_thi/configs/drive_index.json`), Agent **BẮT BUỘC** thực hiện ngay bằng lệnh `gdrive` trần:
     1. Tra Folder ID theo từng tầng còn thiếu bằng `gdrive readonly ls <parent_id> --json`.
     2. Bật quyền xem riêng trên đúng thư mục lớp cuối cùng: `gdrive mutate share <leaf_id> --type anyone --role reader --notify=false` (KHÔNG bật ở cấp Tuần hoặc Khối).
     3. Lưu cache và chèn link vào `BANG_DIEM.md` (chạy từ thư mục `cham_thi/`): `python -m src.drive_sync --register --route-key "<route_key>" --folder-id "<leaf_id>" --extra "<parent_key>=<id>" --bang-diem "<path>" --local-dest "<local_dest>"`.
   - Nếu log in `[DRIVE_SHARE_PENDING]`, chạy `gdrive mutate share <session_id> --type anyone --role reader --notify=false` rồi `--register`.

### Tác phong Agent:
- Chạy lệnh ngay, không hỏi lại.
- Không chạy các bước kiểm tra ảnh trung gian gây chậm trễ.
- **Báo cáo kết thúc siêu tinh gọn (2-3 dòng)**, luôn đính kèm **Link Google Drive buổi học đã bật quyền xem** (`https://drive.google.com/drive/folders/<ID>`), link thư mục `hoc_sinh/pdf/` và link `BANG_DIEM.md`.

---

## 🛠 2. CHẾ ĐỘ TÁCH BƯỚC (CHỈ DÙNG KHI YÊU CẦU ĐÍCH DANH)

### Bước 1: Tạo Ma trận Barem ("Bước 1" / "Matrix")
```bash
python cham_thi/cham_thi_offline.py --buoi "<path_buoi_thi>" --action matrix
# hoặc: python cham_thi/tao_ma_tran_api.py --de_goc "<path_buoi_thi>/de_goc"
```
- Mô hình mặc định: **`gemini-3.8-flash`** (qua APIVN, fallback `deepseek-v4-pro`).
- Tự động trích xuất tọa độ chuẩn `mcq_positions` từ PDF đề gốc, phân rã biểu điểm siêu chi tiết từng bước, nhiều cách giải và tập nghiệm phong phú.

### Bước 2: Quét bài xuất JSON duyệt ("Bước 2" / "Review")
```bash
python cham_thi/cham_thi_offline.py --buoi "<path_buoi_thi>" --scan "<scan.pdf>" --action review
```
- Mô hình mặc định: **`gemini-3.8-flash`**, đa luồng, `thinking_budget=0` (fallback `deepseek-v4-pro`).
- Nguyên tắc sư phạm: Bắt `box_vung_trong` lề phải; câu đúng hoàn toàn chỉ ghi `+...đ`; câu sai ghi rõ dòng sai bằng bút đỏ; tuyệt đối không khen ngợi; không ghi điểm số vào lời phê.

### Bước 3: Dập điểm XeLaTeX & Tách bài ("Bước 3" / "Apply")
```bash
python cham_thi/cham_thi_offline.py --buoi "<path_buoi_thi>" --scan "<scan.pdf>" --action apply
```
- 100% offline (0đ API) từ cache JSON.
- Dập tem trắc nghiệm `(Đ)`/`(S)` chính xác theo `mcq_positions`, font chữ viết tay Patrick Hand, xuất riêng các file `HO_TEN_DIEM.pdf` trong `hoc_sinh/pdf/` và tự động đẩy sang Google Drive cục bộ.

### Bước 4 (Bước cuối): Đồng bộ Google Drive & Xuất Link ("Bước 4" / "Drive")
```bash
python cham_thi/cham_thi_offline.py --buoi "<path_buoi_thi>" --scan "<scan.pdf>" --action drive
```
- Copy toàn bộ PDF + `00_BANG_DIEM.pdf` vào `G:\My Drive\DIEM THI\<Năm học>\<Tuần>\<Khối>\<Nhóm lớp_Buổi>\`, tra Folder ID qua `gdrive`, bật quyền xem riêng từng lớp và xuất link Google Drive sẵn gửi Zalo.

---

## 📋 DANH SÁCH HỌC SINH (ROSTER)
- Tự động nạp từ `de_goc/` hoặc cấp Khối (`LOP_9`, `LOP_8`, `LOP_6`...).
- AI tự động so khớp chữ viết tay với danh sách lớp chuẩn.
