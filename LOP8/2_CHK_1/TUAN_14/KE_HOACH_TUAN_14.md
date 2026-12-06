# KẾ HOẠCH TỔNG THỂ TOÁN 8 - TUẦN 14 (GIAI ĐOẠN 2_CHK_1)
## CHỦ ĐỀ TRỌNG TÂM: THU THẬP, BIỂU DIỄN DỮ LIỆU & TỔNG ÔN CUỐI HỌC KỲ I
### Bám sát chương trình SGK mới (Kết nối tri thức với cuộc sống – Chương V, IV, VI & Cánh diều)
### Đơn vị biên soạn: Lớp Toán Thầy Lĩnh

---

## 🎯 I. MỤC TIÊU CHIẾN LƯỢC TUẦN 14

Sau khi hoàn thiện Định lí Thalès, Đường phân giác (Chương IV) và 4 phép toán Phân thức đại số (Chương VI) ở Tuần 13, **Tuần 14** triển khai **Chương V: Dữ liệu và biểu đồ** đồng thời đẩy mạnh **Rút gọn biểu thức hữu tỉ tổng hợp & Hình học Tứ giác – Thalès** chuẩn bị cho kỳ thi Cuối Học Kỳ I:

1. **Buổi 01: Thu thập, phân loại dữ liệu, Lựa chọn biểu đồ & Biểu thức hữu tỉ tổng hợp**
   - **Thống kê (Chương V):**
     * Phân loại dữ liệu (số liệu rời rạc, số liệu liên tục, dữ liệu không là số có thể sắp thứ tự / không sắp thứ tự).
     * Lựa chọn biểu đồ phù hợp (biểu đồ cột kép để so sánh 2 nhóm dữ liệu; biểu đồ hình quạt tròn để biểu diễn cơ cấu $\%$; biểu đồ đoạn thẳng để biểu diễn xu thế theo thời gian).
   - **Đại số (Trọng tâm thi HK1):**
     * Rút gọn biểu thức phân thức phối hợp Cộng, Trừ, Nhân, Chia có dấu ngoặc; tính giá trị biểu thức tại $x = x_0$ thỏa mãn ĐKXĐ.
     * Tìm $x$ từ phương trình phân tích đa thức thành nhân tử và phương trình đưa về bậc nhất.
   - **Hình học (Câu 13):**
     * Tổng hợp Tứ giác đặc biệt (Hình chữ nhật / Hình thoi / Hình bình hành) kết hợp Đường trung bình & Định lí Thalès.
   - **Câu điểm 10 (Câu 14):**
     * Tìm giá trị nguyên của $x$ để biểu thức phân thức $P = \dfrac{A(x)}{B(x)}$ nhận giá trị nguyên hoặc chứng minh đẳng thức từ hằng đẳng thức bậc 3 ($a + b + c = 0 \implies a^3 + b^3 + c^3 = 3abc$).

2. **Buổi 02: Phân tích số liệu dựa vào biểu đồ & Đề ôn tập tổng hợp Cuối Học Kỳ I**
   - **Thống kê (Chương V):**
     * Đọc, xử lý số liệu từ bảng/biểu đồ cột kép và hình quạt tròn, tính tỉ lệ phần trăm, phát hiện cách biểu diễn gây hiểu nhầm.
   - **Đại số (Tổng ôn HK1):**
     * Phối hợp Hằng đẳng thức đáng nhớ, Phân tích đa thức thành nhân tử, Tìm $x$ và Rút gọn phân thức đại số.
   - **Hình học (Câu 13):**
     * Bài toán Hình học tổng hợp chuẩn đề thi HK1 (Tam giác vuông + trung tuyến / hình chữ nhật + hình đối xứng + Thalès / phân giác).
   - **Câu điểm 10 (Câu 14):**
     * Tìm GTLN / GTNN của đa thức bậc hai hoặc phân thức dạng $P = \dfrac{k}{x^2 - 2ax + b}$ (kiểm chứng dấu bằng qua API `claude-sonnet-5-5`).

---

## 📅 II. MA TRẬN ĐỀ CHUẨN 10 ĐIỂM (4 MÃ ĐỀ: 101, 102, 103, 104)

| Cấu trúc | Điểm | Buổi 01 (Dữ liệu, Biểu đồ & Phân thức tổng hợp) | Buổi 02 (Phân tích biểu đồ & Tổng ôn HK1) |
| :--- | :---: | :--- | :--- |
| **Câu 1–10** (`\shortans`) | **2,5đ** | 4 câu phân loại dữ liệu & chọn biểu đồ + 3 câu ĐKXĐ & rút gọn phân thức nhanh + 3 câu đường trung bình, Thalès, phân giác | 3 câu đọc số liệu biểu đồ/tỉ lệ $\%$ + 4 câu hằng đẳng thức, phân tích nhân tử, phân thức + 3 câu hình học tứ giác & Thalès |
| **Câu 11** *(Trang 1 – 6 ý)* | **3,0đ** | Rút gọn biểu thức phân thức phối hợp 4 phép toán (6 ý: 2 ý cộng/trừ, 2 ý nhân/chia, 2 ý phối hợp ngoặc) (`\oBaiTap[6]`) | Phân tích đa thức thành nhân tử & Rút gọn biểu thức tổng hợp HK1 (6 ý: 3 ý phân tích nhân tử, 3 ý rút gọn đa thức/phân thức) (`\oBaiTap[6]`) |
| **Câu 12** *(Trang 2 – 4 ý)* | **2,0đ** | Tìm $x$: a) khai triển triệt tiêu $x^2$; b) đặt nhân tử chung; c) hằng đẳng thức $A^2 - B^2 = 0$; d) tách hạng tử bậc 2 (`\oBaiTap[5]`) | Tìm $x$ tổng hợp HK1: a) khai triển HĐT; b) phương trình tích bậc 2; c) $x^3 - ax = 0$; d) phân thức bằng $0$ có đối chiếu ĐKXĐ (`\oBaiTap[5]`) |
| **Câu 13** *(Trang 2 – Hình học)* | **2,0đ** | Cho $\triangle ABC$ nhọn ($AB < AC$), trung tuyến $AM$, phân giác $AD$, kẻ $DE \parallel AB$ ($E \in AC$): a) Tính $DB, DC$ theo số liệu cụ thể; b) Chứng minh tứ giác / hệ thức Thalès (`\dongke{10}`) | Cho $\triangle ABC$ vuông tại $A$ ($AB < AC$), $M$ là trung điểm $BC$, kẻ $MD \perp AB, ME \perp AC$: a) Chứng minh $ADME$ là hình chữ nhật; b) Chứng minh $DE \parallel BC$ và $D, E$ là trung điểm, suy ra tính chất hình bình hành (`\dongke{10}`) |
| **Câu 14** *(Trang 2 – Điểm 10)* | **0,5đ** | Cho $a + b + c = 0$ ($a, b, c \ne 0$), tính giá trị biểu thức liên quan $a^3 + b^3 + c^3 = 3abc$ (`\dongke{8}`) | Tìm GTLN của phân thức $M = \dfrac{k}{x^2 - 2ax + b}$ (kiểm chứng qua API) (`\dongke{8}`) |

---

## 📐 III. QUY CHUẨN KỸ THUẬT XUẤT BẢN
* Chuẩn thiết kế Tối Ưu Mới (`AGENTS.md`): Header 1 dòng, ô điểm `\rule{0pt}{1.8cm}`, 10 câu `\shortans`, **chính xác 8 trang PDF / buổi** (4 mã đề `101–104` × 2 trang A4), kèm `DAP_AN_VA_THANG_DIEM.md`.
* Các câu Hình học (Câu 13) và Cực trị / Hằng đẳng thức nâng cao (Câu 14) bắt buộc kiểm chứng qua API `claude-sonnet-5-5`.
