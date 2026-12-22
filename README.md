# SOẠN ĐỀ & CHẤM THI TỰ ĐỘNG TOÁN THCS (`SOAN_VA_CHAM_THI`)

Kho lưu trữ hợp nhất 2 phân hệ liên hoàn cho dạy học Toán THCS:
1. **`soan_de/`**: Biên soạn Phiếu Kiểm Tra Định Kỳ, Đề thi & Đáp án chuẩn LaTeX (4 mã đề 101–104, 2 mặt A4, 8 trang PDF, tích hợp ô `Mã HS:`).
2. **`cham_thi/`**: Hệ thống chấm bài tự luận & trắc nghiệm tự động bằng Multimodal AI (`gemini-3.8-flash`), dập điểm XeLaTeX + TikZ (font viết tay Patrick Hand), tách PDF riêng từng học sinh và đồng bộ 2 nhánh Google Drive.

---

## 📂 Cấu Trúc Thư Mục

```text
SOAN_VA_CHAM_THI/
├── .agents/                        # Bộ kỹ năng & quy tắc cho AI Agent
│   ├── rules/offline_grading_rules.md
│   └── skills/
│       ├── phieu-kiem-tra-generator/
│       ├── quy_trinh_cham_thi/
│       └── xu_ly_anh_online/
├── AGENTS.md                       # Quy ước làm việc thống nhất cho cả Soạn đề & Chấm thi
├── .env                            # API keys dùng chung (không push lên Git)
├── .gitignore                      # Bỏ qua file tạm, .env và dữ liệu scan trong QuanLyChamThi/
├── soan_de/                        # PHÂN HỆ SOẠN ĐỀ
│   ├── LOP1/ ... LOP12/            # Kho phiếu kiểm tra, đề thi, đáp án theo khối lớp
│   ├── auto_create_exam.py         # Tự động sinh đề bằng AI
│   └── exam_engine.py              # Engine tạo LaTeX & biên dịch PDF
└── cham_thi/                       # PHÂN HỆ CHẤM THI TỰ ĐỘNG
    ├── cham_thi_offline.py         # Script điều phối chính (1 chạm / từng bước)
    ├── cham_gop_nhieu_lop.py       # Tách & chấm file scan gộp nhiều lớp
    ├── cham_bai_le.py              # Chấm bài lẻ theo thư mục
    ├── tao_ma_tran_api.py          # Tự kéo đề từ soan_de/ & tạo ma trận barem JSON
    ├── ghep_anh_online.py          # Ghép ảnh chụp học sinh online thành PDF scan
    ├── xuat_barem_pdf.py           # Xuất barem ra PDF
    ├── CHAMTHI_APP.bat / .py       # Trình khởi động Desktop Web App
    ├── requirements.txt            # Thư viện Python phụ thuộc
    ├── assets/                     # Font Patrick Hand
    ├── configs/                    # Ma trận mẫu & drive_index.json
    ├── app/                        # Backend Desktop GUI (aiohttp)
    ├── src/                        # Core engine (gemini_grader, latex_overlay, pdf_processor, drive_sync, student_id)
    └── QuanLyChamThi/              # Dữ liệu scan & kết quả bài làm (local + Drive, ignore khỏi Git)
```

---

## 🚀 Lệnh Chạy Nhanh

### 1. Chấm thi 1 chạm (tự đồng bộ đề từ `soan_de/` → chấm → dập điểm → đẩy Google Drive)
```powershell
python cham_thi/cham_thi_offline.py --buoi "cham_thi/QuanLyChamThi/LOP_9/Tuan_03/Buoi_02"
# Hoặc chỉ định file scan cụ thể:
python cham_thi/cham_thi_offline.py --scan "cham_thi/QuanLyChamThi/LOP_9/Tuan_03/Buoi_02/file_scan/file.pdf"
# Hoặc chấm file scan gộp nhiều lớp:
python cham_thi/cham_gop_nhieu_lop.py --dir "cham_thi/QuanLyChamThi/SCAN_GOP"
```

### 2. Khởi động giao diện Desktop App
Chạy file `cham_thi/CHAMTHI_APP.bat` hoặc:
```powershell
python cham_thi/CHAMTHI_APP.py
```

### 3. Ghép ảnh bài làm online thành PDF scan
```powershell
python cham_thi/ghep_anh_online.py --input "<thu_muc_anh>" --output "<file_scan.pdf>"
```
