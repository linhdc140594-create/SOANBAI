# HƯỚNG DẪN DỰ ÁN HỢP NHẤT: SOẠN ĐỀ & CHẤM THI TỰ ĐỘNG (`SOAN_VA_CHAM_THI`)

Kho lưu trữ hợp nhất gồm 2 phân hệ nối tiếp nhau trong cùng 1 quy trình dạy học Toán THCS:
- `soan_de/` — Biên soạn Phiếu Kiểm Tra Định Kỳ, Đề thi & Đáp án LaTeX (`LOP1`–`LOP12`).
- `cham_thi/` — Hệ thống chấm thi tự động bằng VLM AI + XeLaTeX Overlay + đồng bộ Google Drive (`QuanLyChamThi/`, `src/`, `app/`, `configs/`, `assets/`).
- `.env` dùng chung tại thư mục gốc (`SOAN_VA_CHAM_THI/.env`).

---

# PHẦN I. PHÂN HỆ SOẠN ĐỀ (`soan_de/`)

## 🔄 QUY TRÌNH 3 BƯỚC BIÊN SOẠN PHIẾU KIỂM TRA ĐỊNH KỲ (BẮT BUỘC TUÂN THỦ)

Mỗi khi nhận yêu cầu làm phiếu kiểm tra cho bất kỳ tuần/buổi nào, Agent **bắt buộc thực hiện tuần tự theo đúng 3 bước**, không đốt cháy giai đoạn:

### 📌 BƯỚC 1: TẠO KẾ HOẠCH BUỔI / TUẦN (PLANNING & APPROVAL)
1. Tạo thư mục làm việc: `soan_de/LOP<K>/1_GHK_1/TUAN_<X>/buoi_<Y>/` (hoặc `soan_de/LOP<K>/<KY>/TUAN_<X>/`).
2. Sao chép `ex_test.sty` vào thư mục để phục vụ biên dịch.
3. Soạn file `KE_HOACH_TUAN_<X>_BUOI_<Y>.md`:
   - Xác định chủ đề SGK (Kết nối tri thức / Cánh diều).
   - Thiết lập ma trận đề chuẩn 10 điểm (10 câu trả lời ngắn + 4 câu tự luận).
   - Chi tiết hóa số liệu toán học chuẩn xác, nghiệm nguyên đẹp cho cả 4 mã đề tương đương ($101, 102, 103, 104$).
4. **Trình bản kế hoạch cho Thầy duyệt trước khi bắt đầu tạo code.**

### 📌 BƯỚC 2: TẠO ĐỀ & XUẤT FILE PDF (GENERATION & COMPILATION)
1. Sau khi Thầy duyệt kế hoạch, tạo script Python `generate_tuan<X>_buoi<Y>.py` để sinh file `.tex`.
2. Áp dụng chuẩn thiết kế tối ưu mới:
   - Header 1 dòng duy nhất (bỏ chủ đề, thời gian, khung họ tên riêng).
   - Bảng Điểm & Nhận xét cao `\rule{0pt}{1.8cm}`.
   - Bỏ toàn bộ phân cách: bỏ bảng điền đáp án, bỏ "Phần I/II", bỏ nhãn thể loại ("Bài toán thực tế", "Bài toán nâng cao").
   - 10 câu ngắn dùng `\shortans` với `\SAOPTN{widthSA=3.2,heightSA=0.62}`.
   - Ghép trực tiếp số câu + số điểm vào đầu khung đề bài (Câu 13, Câu 14).
3. Biên dịch bằng `pdflatex -interaction=nonstopmode` để kiểm tra cú pháp và xuất file PDF sơ bộ.

### 📌 BƯỚC 3: DÃN DÒNG ĐỂ KÍN TỜ GIẤY & HOÀN THIỆN ĐÁP ÁN (AUTO-FILL & POLISH)
1. **Dãn dòng làm bài sát đáy giấy:**
   - Dùng thông số dòng kẻ chuẩn: `\baselineskip=18.5pt`, `\vspace{1.0mm}` trước, `\vspace{0.6mm}` sau.
   - Trang 1: Tinh chỉnh Câu 11 đạt **`\oBaiTap[8]`** và giãn cách các câu ngắn để lấp kín sát lề dưới Trang 1.
   - Trang 2: Tinh chỉnh Câu 12 (**`\oBaiTap[5]`**), Câu 13 (**`\dongke{11}`**), Câu 14 (**`\dongke{7}`**) để lấp kín sát lề dưới Trang 2.
2. **Kiểm tra số trang tuyệt đối:**
   - Biên dịch lại và kiểm tra bằng `pypdf`: **Bắt buộc chính xác 8 trang PDF** cho 4 mã đề ($101, 102, 103, 104$). Tuyệt đối không để xảy ra tràn sang trang thứ 9 hoặc thiếu trang.
3. **Hoàn thiện file Đáp án & Thang điểm (`DAP_AN_VA_THANG_DIEM.md`):**
   - Bảng đáp án 10 câu trả lời ngắn của cả 4 mã đề.
   - Lời giải chi tiết từng bước cho Câu 11, 12, 13, 14 kèm barem điểm chia nhỏ đến $0{,}25$đ.

### 📐 QUY CHUẨN KỸ THUẬT LATEX
1. **Header 3 Cột (`Họ & Tên:` | `Mã HS:` 4 ô | `<MÃ> - 1/2`) & Footer Đáy Trang (`fancyhdr`):**
   - `\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{geometry}` và `\fancyfoot[C]{\small\textbf{TOÁN <K> - TUẦN <X> - BUỔI <Y>}}`.
   - Macro 4 ô `\oMaHS` (`2,6 cm | 1,1 cm | 1,1 cm | 1,8 cm`, cao `7,8 mm`, tương ứng `TLTT | 14 | 05 | 2013`).
   - Header `|X|c|c|`, cao `\rule[-4.2mm]{0pt}{11.4mm}`, bỏ chữ "Mã đề", chỉ ghi `<MÃ> - 1` (Trang 1) và `<MÃ> - 2` (Trang 2).
2. **Kích thước Ô Điểm số & Lời nhận xét:** Bắt buộc dùng `\rule{0pt}{1.8cm}`.
3. **Ghép Tiêu Đề Câu Trực Tiếp Trong Khung Box** (Câu 13 `\dongke{11}`, Câu 14 `\dongke{7}`).
4. **Thông Số Dòng Kẻ Chấm Mờ:** `\baselineskip=18.5pt`, `\vspace{1.0mm}` trước, `\vspace{0.6mm}` sau, `\color{gray!60}\dotfill`.

### 🤖 QUY TẮC BỔ SUNG: CHỮA CÂU HÌNH VÀ CÂU BẤT ĐẲNG THỨC BẰNG API
- Đối với các câu **Hình học** và **Bất đẳng thức / Cực trị phân hóa (câu điểm 9+ / 10)**:
- **Bắt buộc sử dụng API** (đọc `APIVN_BASE_URL`, `APIVN_API_KEY` từ `.env` gốc, model `claude-sonnet-5-5`) để tham vấn, phản biện, giải chi tiết từng bước, kiểm chứng điều kiện dấu bằng và xây dựng barem điểm tối ưu trước khi xuất bản PDF Lời giải chính thức.

---

# PHẦN II. PHÂN HỆ CHẤM THI TỰ ĐỘNG (`cham_thi/`)

## ⚡ QUY TRÌNH CHẤM THI TINH GỌN (STREAMLINED PIPELINE)

### 1. CHẾ ĐỘ MẶC ĐỊNH: CHẤM 1 CHẠM (1-CLICK AUTO PIPELINE)
Khi người dùng gửi file scan (ví dụ: `@[.../file_scan/KR_0001.pdf]`), nhắc đến buổi thi, hoặc yêu cầu "chấm bài", Agent **BẮT BUỘC thực hiện chế độ 1 chạm**, không chia nhỏ bước, không giải thích dài dòng:
```powershell
python cham_thi/cham_thi_offline.py --scan "<đường_dẫn_file_scan.pdf>"
# hoặc theo buổi:
python cham_thi/cham_thi_offline.py --buoi "<đường_dẫn_buổi_thi>"
# hoặc file scan gộp nhiều lớp thả trong cham_thi\QuanLyChamThi\SCAN_GOP\:
python cham_thi/cham_gop_nhieu_lop.py --dir "cham_thi/QuanLyChamThi/SCAN_GOP"
```

**Cơ chế tự động trọn gói của lệnh:**
1. **Tự động đồng bộ & tạo Ma trận Barem (nếu chưa có)**: Tự động kéo PDF/Đáp án từ `soan_de/` (hoặc kho `SACH`) nếu thiếu, tự động gọi AI (`gemini-3.8-flash`) bóc tách barem và trích xuất tọa độ trắc nghiệm chuẩn xác.
2. **Quét chấm siêu tốc**: Chạy đa luồng bằng `gemini-3.8-flash` (fallback `deepseek-v4-pro`).
3. **Dập điểm & Tách file PDF**: Tự động dập điểm XeLaTeX Overlay thẩm mỹ (font chữ viết tay Patrick Hand, tem trắc nghiệm theo tọa độ thật `mcq_positions`) và xuất riêng các file `HO_TEN_DIEM.pdf` trong `ket_qua/<scan>/hoc_sinh/pdf/`. Tự động dọn sạch thư mục ảnh nền tạm `anh_bai_thi`.
4. **Bước cuối bắt buộc — Tự động đồng bộ Google Drive (2 nhánh song song) & Xuất link chia sẻ (`cham_thi/src/drive_sync.py` + `gdrive` CLI)**: Sau khi xuất PDF xong (cả `cham_thi_offline.py` lẫn `cham_bai_le.py`), script tự động:
   - **Nhánh Theo Tuần (gửi Zalo lớp):** Copy toàn bộ PDF bài chấm + xuất `00_BANG_DIEM.pdf` vào `G:\My Drive\DIEM THI\<Năm học>\<Tuần>\<Khối>\<Nhóm lớp_Buổi>\` (VD: `2026-2027\Tuan_14\LOP_9\9HT_Buoi_01`, riêng Thi thử đặt ở `2026-2027\Thi_Thu\LOP_9\9_THI_THU_Buoi_02`).
   - **Nhánh Hồ sơ từng học sinh (theo dõi cả năm):** Tự động copy bài của từng em vào `G:\My Drive\DIEM THI\HO_SO_HOC_SINH\<Năm học>\<Khối>\<Lớp>\<Họ và tên>\<WWBB>_<HO_TEN>_<DIEM>.pdf` (VD: `1401_DUONG_HOANG_THIEN_9.5.pdf`, Thi thử: `TT02_HO_TEN_DIEM.pdf`).
   - **Tự động dọn sạch file nặng cục bộ sau khi lên Drive (`cleanup_local_after_drive_sync`):** Ngay sau khi xác minh 100% file PDF đã được copy nguyên vẹn (khớp dung lượng) sang `G:\My Drive\DIEM THI\...`, hệ thống tự động xóa `hoc_sinh/pdf/`, `hoc_sinh/tex/`, `anh_bai_thi/`, `file_scan/*.pdf` (và file scan gộp gốc trong `SCAN_GOP/DA_XU_LY/` sau khi mọi lớp chấm xong), đồng thời tự động cập nhật link trong `BANG_DIEM.md` trỏ sang Google Drive. Chỉ giữ lại `BANG_DIEM.md`, `gemini_cache_*.json`, `de_goc/`, `danh_sach_*.csv`. Thêm cờ `--keep-local` nếu muốn giữ lại file cục bộ; có thể chạy `python cham_thi/don_dep_quan_ly_cham_thi.py [--dry-run]` để dọn định kỳ.
   - Nếu log xuất hiện `[DRIVE_LINK_PENDING]` (thư mục buổi mới chưa có ID trong `cham_thi/configs/drive_index.json`), Agent **BẮT BUỘC** thực hiện ngay trước khi trả lời người dùng:
     - Chạy `gdrive readonly ls <parent_id> --json` theo các tầng `missing` để lấy Folder ID thư mục lớp mới.
     - Bật quyền xem riêng đúng trên thư mục lớp đó: `gdrive mutate share <leaf_id> --type anyone --role reader --notify=false` (không bật ở cấp Tuần/Khối để tách biệt giữa các lớp).
     - Chạy `python -m src.drive_sync --register --route-key "<route_key>" --folder-id "<leaf_id>" --extra "<k>=<v>" --bang-diem "<bang_diem>" --local-dest "<local_dest>"` (từ thư mục `cham_thi/`) để lưu cache và chèn link vào `BANG_DIEM.md`.
5. **Tác phong Báo cáo Siêu Tinh Gọn (3 dòng duy nhất)**: TUYỆT ĐỐI KHÔNG in bảng 20–30 dòng dài tràn màn hình chat. Chỉ báo cáo tóm tắt 2–3 dòng (Số bài đã chấm, Điểm cao nhất, Thấp nhất, Trung bình), **bắt buộc đính kèm Link Google Drive buổi học đã bật quyền xem (`https://drive.google.com/drive/folders/<session_id>`)**, 1 link mở thư mục `hoc_sinh/pdf/` và 1 link file `BANG_DIEM.md`.

### 2. CHẾ ĐỘ NÂNG CAO (CHỈ CHẠY KHI NGƯỜI DÙNG YÊU CẦU ĐÍCH DANH)
- **Bước 1 (Matrix):** `python cham_thi/cham_thi_offline.py --buoi "<path>" --action matrix` (hoặc `python cham_thi/tao_ma_tran_api.py --de_goc "<path>"`). Luôn dùng `gemini-3.8-flash` (fallback `deepseek-v4-pro`).
- **Bước 2 (Review):** `python cham_thi/cham_thi_offline.py --buoi "<path>" --scan "<scan.pdf>" --action review`. Nguyên tắc sư phạm: câu đúng hoàn toàn chỉ ghi `+...đ`; câu sai ghi rõ dòng sai bằng bút đỏ; **TUYỆT ĐỐI KHÔNG KHEN NGỢI HỌC SINH**; **KHÔNG GHI ĐIỂM SỐ VÀO LỜI PHÊ**.
- **Bước 3 (Apply):** `python cham_thi/cham_thi_offline.py --buoi "<path>" --scan "<scan.pdf>" --action apply` (100% offline từ cache JSON, xuất `hoc_sinh/tex/` và `hoc_sinh/pdf/`, đồng bộ Drive).
- **Bước 4 (Drive):** `python cham_thi/cham_thi_offline.py --buoi "<path>" --scan "<scan.pdf>" --action drive`.

### 📋 HỆ THỐNG QUẢN LÝ DANH SÁCH HỌC SINH (ROSTER) & MÃ HỌC SINH (`Ma_HS`)
- Lưu tại `cham_thi/QuanLyChamThi/LOP_<K>/danh_sach_*.csv` (không đẩy lên Git, quản lý local).
- Chuẩn cột hỗ trợ `STT,Họ và tên,Nhóm lớp,Ma_HS` (hoặc `Ngày sinh` để tự sinh `Ma_HS`).
- Đối chiếu 2 tầng: Ưu tiên 1 khớp `Ma_HS` (bản đủ/gọn, chịu sai số 1 chữ số nếu duy nhất), Ưu tiên 2 so khớp Họ tên qua Gemini + danh sách lớp.

---

# PHẦN III. QUY TẮC BẮT BUỘC: ĐỒNG BỘ GIT (`PULL` & `PUSH`)

Áp dụng cho **mọi tác vụ có tạo mới, chỉnh sửa hoặc biên dịch file trong `soan_de/` hoặc mã nguồn `cham_thi/`** (dữ liệu nặng trong `cham_thi/QuanLyChamThi/` đã được `.gitignore` loại trừ hoàn toàn):
1. **Trước khi bắt đầu chỉnh sửa:** Chạy `git pull --rebase` (hoặc `git stash` → `git pull --rebase` → `git stash pop` nếu đang có thay đổi chưa commit).
2. **Ngay sau khi hoàn thành công việc** (đã kiểm tra số trang PDF chuẩn, không lỗi biên dịch, đã dọn file tạm `.aux`/`.log`):
   - Kiểm tra nhanh `git status` đảm bảo không có file bí mật (`.env`), file tạm rác hoặc dữ liệu scan trong `cham_thi/QuanLyChamThi/`.
   - Chạy tuần tự: `git add -A` → `git commit -m "<mô tả ngắn gọn>"` → `git pull --rebase` → `git push`.
   - Báo ngắn gọn trong câu trả lời cuối cùng (kèm mã commit ngắn) là đã đồng bộ lên GitHub thành công.
3. **Khi gặp sự cố** (xung đột merge/rebase, mất mạng hoặc file PDF bị khóa): Dừng `push`, giữ nguyên an toàn dữ liệu và báo rõ nguyên nhân để Thầy xử lý.
