# TỔNG KẾT KINH NGHIỆM VÀ QUY TẮC HOÀN THIỆN HỆ THỐNG CHẤM THI OFFLINE

> **Mục đích tài liệu:** Lưu trữ toàn bộ các kinh nghiệm thực chiến, bài học kỹ thuật, nguyên tắc thiết kế thuật toán và danh sách kiểm tra (checklist) để tiếp tục hoàn thiện, mở rộng hệ thống chấm thi tự luận & trắc nghiệm Offline (PyMuPDF + VietOCR + OpenCV).

---

## 1. NGUYÊN TẮC BÓC TÁCH BỐ CỤC (LAYOUT & COMPUTER VISION)

### ❌ Sai lầm thường gặp
- Sử dụng tọa độ cố định (Hardcoded Coordinates) dạng `(x, y, w, h)` để cắt ô điểm, ô trắc nghiệm, ô làm bài tự luận.
- Khi máy scan thực tế có góc nghiêng 0.5° – 2.0°, mép giấy bị thụt lề, hoặc tài liệu in bị co giãn 1–3%, tọa độ cứng sẽ cắt mất dòng đầu/dòng cuối của học sinh hoặc cắt lệch khung bảng.

### ✅ Giải pháp & Kinh nghiệm chuẩn
1. **Khử nghiêng tự động (Auto-Deskew):**
   - Trước khi bóc tách bất kỳ vùng nào, luôn dùng OpenCV (`cv2.HoughLinesP` hoặc tính trung vị góc của các đường viền bảng) để nắn thẳng trang về 0.0°.
2. **Phát hiện cấu trúc bảng động (Dynamic Contour Morphology):**
   - Dùng phần tử cấu trúc ngang `cv2.getStructuringElement(cv2.MORPH_RECT, (35, 1))` và dọc `(1, 35)` để bắt lưới bảng thực tế trên từng trang.
3. **Phân tách cột độc lập (Multi-Column Splitting):**
   - Đối với các câu hỏi trình bày 2 cột song song (như Câu 1a bên trái và Câu 1b bên phải), **bắt buộc phải tách đôi theo trục giữa** trước khi đưa vào thuật toán phân đoạn dòng. Không bao giờ để một hộp crop bao trọn cả hai cột vì thuật toán tách dòng sẽ cắt ngang qua cả 2 cột làm xáo trộn các biểu thức toán học.
4. **Mở rộng ngưỡng phát hiện ô tự luận (Câu 3):**
   - Không đặt ngưỡng lọc quá khắt khe (ví dụ `y > 0.45 * height` sẽ bỏ sót ô Câu 3 ở tọa độ `y ~ 0.42`). Luôn đặt ngưỡng an toàn `y > 0.35 * height` kết hợp fallback bounding box theo tỷ lệ phần trăm trang khi bảng scan bị mờ nét viền.

---

## 2. CHIẾN LƯỢC NHẬN DIỆN MÃ ĐỀ THI (EXAM CODE RECOGNITION)

### ❌ Sai lầm thường gặp
- Chỉ dùng biểu thức chính quy (Regex) quét số `101`, `102`... trên đầu hoặc chân trang.
- **Hậu quả:** Bị bẫy bởi **mã vạch máy in, số seri, mã quản lý tài liệu** (ví dụ chuỗi barcode `03100100...` chứa chuỗi con `"101"`). Khi gán sai mã đề, học sinh làm đề 102/103/104 nhưng bị đem chấm theo barem đề 101, dẫn tới **mất trắng toàn bộ điểm tự luận**.

### ✅ Giải pháp & Kinh nghiệm chuẩn
Áp dụng **Nhận diện đa tầng (Multi-tier Fallback Architecture)**:
1. **Tầng 1 (Header OCR có nhãn):** Chỉ chấp nhận mã đề khi có nhãn rõ ràng: `Mã đề: 10x` hoặc số `10x` đứng độc lập (`(?<!\d)(10[1-4])(?!\d)`).
2. **Tầng 2 (Vân tay nội dung - Semantic Fingerprinting - Độ chính xác 100%):**
   - Quét dòng mở đầu của bài toán thực tế Câu 3 ở mặt sau để nhận dạng đề thi thông qua từ khóa độc nhất (Unique Semantic Keywords):
     - **Mã 103:** *Thời trang học sinh / Áo đồng phục / Giày / Lan / 180k / 320k / 432k / 5/11*
     - **Mã 104:** *Siêu thị mini / Bình giữ nhiệt / Hộp cơm / 160k / 250k / 345k / 6/13*
     - **Mã 102:** *Văn phòng phẩm / Bút sáp / Tri ân / 280k / 292k / 208k / 4/9*
     - **Mã 101:** *Nhà sách / Khai giảng / Bút bi / Cặp sách / 236k / 264k / 3/8*
   - Kể cả khi header bị rách, mất góc, scan quá mờ hoặc học sinh quên tô/viết mã đề, tầng này vẫn phân loại chính xác tuyệt đối.

---

## 3. XỬ LÝ BẤT ĐỊNH THỨ TỰ TRANG QUÉT (SCAN INVERSION)

### ❌ Sai lầm thường gặp
- Mặc định rằng Trang $2k+1$ luôn là Mặt trước và Trang $2k+2$ luôn là Mặt sau.
- Trong thực tế, học sinh hoặc giáo viên scan có thể đưa nhầm mặt sau vào trước (như trường hợp Học sinh số 8). Nếu không kiểm tra, trắc nghiệm sẽ bị chấm vào trang tự luận và ngược lại.

### ✅ Giải pháp & Kinh nghiệm chuẩn
- **Kiểm tra ngữ cảnh trang độc lập (Semantic Page Orientation):**
  - Quét OCR nhanh tiêu đề trang:
    - Nếu chứa từ khóa: *"Phiếu kiểm tra"*, *"Trắc nghiệm"*, *"Bảng điền đáp án"* $\to$ **Mặt trước (Front Page)**.
    - Nếu chứa từ khóa: *"Tự luận (tiếp theo)"*, *"Câu 2"*, *"Câu 3"* $\to$ **Mặt sau (Back Page)**.
  - Tự động hoán đổi `(page_front, page_back)` cho từng học sinh để luôn đảm bảo:
    - **Trang 1 bài thi riêng:** Luôn là mặt trước (nơi dập điểm đỏ và lời phê).
    - **Trang 2 bài thi riêng:** Luôn là mặt sau.

---

## 4. PHÂN ĐOẠN DÒNG CHỮ VIẾT TAY & KÝ HIỆU TOÁN HỌC

### ❌ Sai lầm thường gặp
- Sử dụng bộ lọc dòng quá chặt chẽ (ví dụ bỏ qua dòng nếu có ít hơn N chữ cái tiếng Việt).
- Khi chấm môn Toán, học sinh viết các dòng biến đổi thuần túy chữ số và phép tính (ví dụ `19 12 19 12`, `1 - 1 = 0`, phân số $\frac{a}{b}$). Bộ lọc văn bản thông thường sẽ coi đây là "dòng kẻ chấm" và vứt bỏ, làm mất toàn bộ bước giải của học sinh.

### ✅ Giải pháp & Kinh nghiệm chuẩn
1. **Phân đoạn dựa trên đỉnh mực (Horizontal Projection Profile):**
   - Làm mượt đồ thị mật độ mực bằng Gaussian Filter (`scipy.ndimage.gaussian_filter1d`).
   - Dùng `find_peaks` với độ nổi `prominence = w * 0.015` và khoảng cách tối thiểu giữa các dòng `distance = 20px`.
2. **Bộ lọc dòng rác thông minh:**
   - Chỉ loại bỏ dòng nếu dòng đó **chỉ chứa toàn dấu chấm li ti hoặc gạch nối**: `re.match(r'^[\.\s\-_,:\'"`~]+$', line)`.
   - Giữ lại tất cả các dòng có chứa số hoặc dấu phép toán (`=`, `+`, `-`, `/`, `x`).

---

## 5. THIẾT KẾ ENGINE CHẤM SƯ PHẠM (PEDAGOGICAL GRADING)

### ❌ Sai lầm thường gặp
- Chỉ so khớp chính xác chuỗi kết quả (Exact Match). Nếu học sinh viết cách khác hoặc máy OCR nhận diện thiếu 1 nét thì cho 0 điểm.

### ✅ Giải pháp & Kinh nghiệm chuẩn
1. **Chuẩn hóa đa hình (Polymorphic Equivalence):**
   - Tiền tệ / Số lớn: `432k` $\equiv$ `432.000` $\equiv$ `432000` $\equiv$ `432 nghìn`.
   - Phân số: $\frac{-7}{12} \equiv -\frac{7}{12}$, $0.5 \equiv \frac{1}{2}$.
   - Biểu thức logic: chấp nhận cả dấu phẩy `,`, dấu hoặc `hoặc`, dấu ngoặc vuông `[` để phân tách nghiệm.
2. **Chấm điểm từng bước (Step-by-step Partial Credit):**
   - Câu 1 (Tính toán phân số): Nếu học sinh thực hiện đúng bước then chốt (nhóm phân số cùng mẫu số, áp dụng tính chất phân phối $A(B + C)$) $\to$ cho điểm bước giải (0.5 – 0.75đ) ngay cả khi đáp số cuối cùng tính nhẩm sai.
   - Câu 2 (Tìm x trị tuyệt đối $|x + a| = b$): 
     - Chia 2 trường hợp: nếu giải đúng hoàn toàn 1 trường hợp $\to$ cho 50% điểm câu đó.
     - Có biến đổi chuyển vế đổi dấu đúng nhưng chưa tìm ra kết quả cuối $\to$ cho 25% điểm khuyến khích phương pháp.
3. **Bù lỗi OCR Trắc nghiệm:**
   - Hộp trắc nghiệm chỉ chấp nhận A, B, C, D.
   - Chuyển đổi các dạng nhầm lẫn phổ biến của OCR: `0, O, Q` $\to$ `D` (nếu không có B), `( hoặc {` $\to$ `C`, `4` $\to$ `A`, `8` $\to$ `B`.

---

## 6. QUY CHUẨN XUẤT BẢN FILE & BẢNG ĐIỂM

### ✅ Quy tắc đặt tên file bài thi học sinh
- Định dạng bắt buộc: **`2_TU_CUOI_DIEM.pdf`**
  - **2 từ cuối họ tên:** Bỏ dấu tiếng Việt, viết hoa, nối dấu gạch dưới `_`.
  - **Điểm số:** Nếu là số nguyên thì không để phần thập phân (`9`, `8`), nếu số lẻ thì giữ nguyên (`7.75`, `8.5`, `9.25`).
  - *Ví dụ mẫu:*
    - `Lương Đăng Khôi`, 9.0đ $\to$ **`DANG_KHOI_9.pdf`**
    - `Đặng Khôi Nguyên`, 9.0đ $\to$ **`KHOI_NGUYEN_9.pdf`**
    - `Lê Thanh Hưng`, 9.25đ $\to$ **`THANH_HUNG_9.25.pdf`**
    - `Trần Hà Anh`, 7.75đ $\to$ **`HA_ANH_7.75.pdf`**
- **Lợi ích:** Tên file ngắn gọn, chuẩn ASCII, tương thích 100% với hệ thống file Windows, Linux, dễ dàng lập trình gửi tự động qua email/Zalo mà không bị lỗi mã hóa URL.

### ✅ Quy chuẩn Bảng điểm CSV
- Luôn lưu dưới dạng `utf-8-sig` (UTF-8 có BOM) để giáo viên click mở trực tiếp bằng Microsoft Excel trên Windows mà không bị lỗi bảng mã tiếng Việt.

---

## 7. CHECKLIST KIỂM TRA TRƯỚC VÀ SAU KHI CHẤM MỖI BUỔI THI

- [ ] **File scan đầu vào:** Đã đặt đúng trong thư mục `QuanLyChamThi/.../file_scan/` (định dạng PDF).
- [ ] **Ma trận đề thi:** Đã có file `.json` trong `de_goc/` chứa đầy đủ đáp án cho tất cả mã đề (101, 102, 103, 104).
- [ ] **Chạy thử nghiệm nhanh:** Luôn chạy `--limit 3` để kiểm tra độ khớp mã đề và điểm số trước khi chạy toàn bộ lớp.
- [ ] **Kiểm tra lật trang:** Xác nhận các học sinh scan ngược trang (nếu có) đã được tự động đảo đúng mặt trước ở Trang 1.
- [ ] **Kiểm tra điểm số trung bình:** Nếu toàn bộ học sinh đều dưới 5 điểm, lập tức kiểm tra lại việc nhận diện Mã đề thi xem có bị gán nhầm mã 101 hay không.
- [ ] **Kiểm tra thư mục đầu ra:**
  - `BaiThi_DaCham_TongHop.pdf`: Có đủ điểm đỏ và lời phê cho từng trang mặt trước.
  - `BangDiem_TongHop.csv`: Đầy đủ danh sách học sinh, điểm trắc nghiệm, tự luận, tổng điểm.
  - Thư mục `hoc_sinh/`: Đủ N file PDF riêng biệt theo định dạng `2_TU_CUOI_DIEM.pdf`.
