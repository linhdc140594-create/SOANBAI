# KẾ HOẠCH TỔNG THỂ TOÁN 9 - TUẦN 16 (CHIẾN LƯỢC TỔNG DUYỆT THI CUỐI HỌC KỲ I)
## CHỦ ĐỀ TRỌNG TÂM: ĐỀ THI THỬ CHUẨN MA TRẬN CHK1 — RÚT GỌN CĂN, TOÁN VÒI NƯỚC & GIẢM GIÁ %, CHỨNG MINH TIẾP TUYẾN & ĐƯỜNG KÍNH
### Bám sát chương trình: SGK Toán 9 – Kết nối tri thức với cuộc sống (Chương I–V) & cấu trúc đề CHK1 Sở/Phòng GD&ĐT
### Đơn vị biên soạn: Lớp Toán Thầy Lĩnh

---

## 🎯 I. TUÂN THỦ 4 QUY TẮC CỐT LÕI CỦA THẦY CHO TOÁN 9

1. **10 câu trả lời ngắn (`\shortans` – 2,5đ):** 100% câu tính toán ra số/biểu thức gọn, mỗi câu đúng 1 dòng, 10 ô `KQ:` dóng thẳng hàng dọc sát mép phải.
2. **Câu 11 (2,5đ – Trang 1 – Bảng 2 cột `\oBaiTap[20]`):**
   - **11a) (1,25đ)** Giải hệ phương trình bậc nhất hai ẩn (nghiệm nguyên đẹp).
   - **11b) (1,25đ)** **Rút gọn biểu thức chứa căn thuần túy (KHÔNG ý phụ)** — chuẩn form Bộ 55 Đề thi vào 10.
3. **Câu 12 (2,5đ – Trang 2 – Chia 2 cột `\dongkeHaiCot{15}`):** Giải bài toán bằng cách lập hệ phương trình chuẩn 100% đề CHK1 (Buổi 1: Toán làm chung – làm riêng 2 vòi nước; Buổi 2: Toán thực tế mua 2 mặt hàng giảm giá $\%$).
4. **Câu 13 (2,5đ – Trang 2 – KHÔNG vẽ trước hình – Chia 2 cột `\dongkeHaiCot{15}`):** Bài toán hình học Đường tròn – Tiếp tuyến chuẩn đề CHK1 (2 ý a, b — 100% chuẩn GDPT 2018 không dùng hệ thức lượng cũ hay góc nội tiếp chưa học, kiểm chứng chặt chẽ qua API `claude-sonnet-5-5`).

---

## 📅 II. PHÂN CHIA CHI TIẾT 2 BUỔI HỌC TUẦN 16 (CHUẨN ĐỀ THI THỬ CHK1)

### 1. Buổi 01: Đề Thi Thử CHK1 Số 1 — Rút gọn mẫu $x - k^2$, Toán 2 Vòi Nước & Chứng minh Tiếp tuyến
* **Câu 1–10 (2,5đ – `\shortans`):** Phủ đủ ĐKXĐ căn thức, rút gọn biểu thức căn số, nghiệm PT tích/BPT bậc nhất, tỉ số lượng giác $\sin/\cos/\tan$ & tính cạnh tam giác vuông, độ dài dây cung, vị trí tương đối đường thẳng – đường tròn, độ dài cung tròn & diện tích hình quạt tròn.
* **Câu 11 (2,5đ – Trang 1 – 2 cột):**
  - **11a)** Giải hệ PT bậc nhất hai ẩn (có bước nhân hệ số cân bằng, nghiệm nguyên đẹp).
  - **11b)** Rút gọn biểu thức chứa căn thuần túy (4 mã đề kiểm chứng Python):
    - 101: $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}-2} - \dfrac{2}{\sqrt{x}+2}\right) : \dfrac{x+4}{2\sqrt{x}+4} = \dfrac{2}{\sqrt{x}-2}$ ($x \ge 0, x \ne 4$)
    - 102: $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}-3} - \dfrac{3}{\sqrt{x}+3}\right) : \dfrac{x+9}{3\sqrt{x}+9} = \dfrac{3}{\sqrt{x}-3}$ ($x \ge 0, x \ne 9$)
    - 103: $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}-1} - \dfrac{1}{\sqrt{x}+1}\right) : \dfrac{x+1}{2\sqrt{x}+2} = \dfrac{2}{\sqrt{x}-1}$ ($x \ge 0, x \ne 1$)
    - 104: $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}-4} - \dfrac{4}{\sqrt{x}+4}\right) : \dfrac{x+16}{4\sqrt{x}+16} = \dfrac{4}{\sqrt{x}-4}$ ($x \ge 0, x \ne 16$)
* **Câu 12 (2,5đ – Trang 2 – 2 cột):** Bài toán 2 vòi nước cùng chảy vào bể cạn (đặt ẩn phụ $u = \frac{1}{x}, v = \frac{1}{y}$):
  - 101: Chảy chung $12\text{ h}$ đầy bể; vòi I $4\text{ h}$ + vòi II $9\text{ h}$ được $\frac{1}{2}$ bể $\implies (20\text{ h};\; 30\text{ h})$.
  - 102: Chảy chung $10\text{ h}$ đầy bể; vòi I $3\text{ h}$ + vòi II $9\text{ h}$ được $\frac{1}{2}$ bể $\implies (15\text{ h};\; 30\text{ h})$.
  - 103: Chảy chung $8\text{ h}$ đầy bể; vòi I $3\text{ h}$ + vòi II $6\text{ h}$ được $\frac{1}{2}$ bể $\implies (12\text{ h};\; 24\text{ h})$.
  - 104: Chảy chung $6\text{ h}$ đầy bể; vòi I $2\text{ h}$ + vòi II $6\text{ h}$ được $\frac{3}{5}$ bể $\implies (10\text{ h};\; 15\text{ h})$.
* **Câu 13 (2,5đ – Trang 2 – KHÔNG vẽ hình – 2 cột):** Dạng **Chứng minh tiếp tuyến kinh điển số 1 thi HK1**:
  - *Đề bài:* Cho đường tròn $(O; R)$ và dây $AB < 2R$. Qua $O$ kẻ đường thẳng vuông góc với $AB$ tại $H$, cắt tiếp tuyến tại $A$ của $(O)$ ở điểm $C$.
  - **a) (1,25đ)** Chứng minh rằng $H$ là trung điểm của $AB$ và $CB$ là tiếp tuyến của đường tròn $(O)$.
  - **b) (1,25đ)** Chứng minh rằng bốn điểm $O, A, C, B$ cùng thuộc một đường tròn và $OH \cdot OC = R^2$. Kẻ đường kính $AD$ của $(O)$, chứng minh $BD \parallel OC$.

### 2. Buổi 02: Đề Thi Thử CHK1 Số 2 — Rút gọn tổng hợp, Toán Giảm Giá % & Đường Kính – Hai Tiếp Tuyến Cắt Nhau
* **Câu 1–10 (2,5đ – `\shortans`):** Phủ đủ trục căn thức, căn bậc ba, hệ PT nhanh, BPT bậc nhất, tỉ số lượng giác & bài toán thực tế góc nâng, vị trí tương đối hai đường tròn, tính chất 2 tiếp tuyến cắt nhau, diện tích hình vành khuyên & hình quạt tròn.
* **Câu 11 (2,5đ – Trang 1 – 2 cột):**
  - **11a)** Giải hệ PT bậc nhất hai ẩn (nghiệm nguyên đẹp).
  - **11b)** Rút gọn biểu thức chứa căn thuần túy (4 mã đề kiểm chứng Python):
    - 101: $P = \left(\dfrac{1}{\sqrt{x}-1} + \dfrac{1}{\sqrt{x}+1}\right) : \dfrac{2\sqrt{x}+2}{x-1} = \dfrac{\sqrt{x}}{\sqrt{x}+1}$ ($x \ge 0, x \ne 1$)
    - 102: $P = \left(\dfrac{1}{\sqrt{x}-2} + \dfrac{1}{\sqrt{x}+2}\right) : \dfrac{2\sqrt{x}+4}{x-4} = \dfrac{\sqrt{x}}{\sqrt{x}+2}$ ($x \ge 0, x \ne 4$)
    - 103: $P = \left(\dfrac{1}{\sqrt{x}-3} + \dfrac{1}{\sqrt{x}+3}\right) : \dfrac{2\sqrt{x}+6}{x-9} = \dfrac{\sqrt{x}}{\sqrt{x}+3}$ ($x \ge 0, x \ne 9$)
    - 104: $P = \left(\dfrac{1}{\sqrt{x}-4} + \dfrac{1}{\sqrt{x}+4}\right) : \dfrac{2\sqrt{x}+8}{x-16} = \dfrac{\sqrt{x}}{\sqrt{x}+4}$ ($x \ge 0, x \ne 16$)
* **Câu 12 (2,5đ – Trang 2 – 2 cột):** Bài toán thực tế mua 2 mặt hàng khuyến mãi giảm giá $\%$:
  - 101: Tổng niêm yết $1\,500\,000$đ; hàng I giảm $10\%$, hàng II giảm $20\%$, tổng trả $1\,260\,000$đ $\implies (600\,000\text{đ};\; 900\,000\text{đ})$.
  - 102: Tổng niêm yết $2\,000\,000$đ; hàng I giảm $15\%$, hàng II giảm $10\%$, tổng trả $1\,760\,000$đ $\implies (800\,000\text{đ};\; 1\,200\,000\text{đ})$.
  - 103: Tổng niêm yết $1\,800\,000$đ; hàng I giảm $10\%$, hàng II giảm $25\%$, tổng trả $1\,470\,000$đ $\implies (800\,000\text{đ};\; 1\,000\,000\text{đ})$.
  - 104: Tổng niêm yết $1\,600\,000$đ; hàng I giảm $20\%$, hàng II giảm $10\%$, tổng trả $1\,370\,000$đ $\implies (700\,000\text{đ};\; 900\,000\text{đ})$.
* **Câu 13 (2,5đ – Trang 2 – KHÔNG vẽ hình – 2 cột):** Dạng **Đường kính $AB$ – Hai tiếp tuyến tại $A, C$ cắt nhau tại $M$**:
  - *Đề bài:* Cho đường tròn $(O; R)$ đường kính $AB$. Lấy điểm $C$ thuộc đường tròn $(O)$ sao cho $CA < CB$ ($C \ne A, B$). Tiếp tuyến tại $A$ và tiếp tuyến tại $C$ của $(O)$ cắt nhau tại $M$.
  - **a) (1,25đ)** Chứng minh rằng bốn điểm $M, A, O, C$ cùng thuộc một đường tròn và $OM \perp AC$.
  - **b) (1,25đ)** Chứng minh rằng $OM \parallel BC$. Gọi $H$ là giao điểm của $OM$ và $AC$, chứng minh $OH \cdot OM = R^2$ và $OM \cdot BC = 2R^2$.

---

## 📐 III. QUY CHUẨN KỸ THUẬT XUẤT BẢN
* Chuẩn mới `AGENTS.md`: Header 3 cột (`Họ & Tên:` | `Mã HS:` 4 ô | `<MÃ> - 1/2`), footer `TOÁN 9 - TUẦN 16 - BUỔI 1/2`, ô điểm `\rule{0pt}{1.8cm}`, 10 câu `\shortans` thẳng cột, Câu 11 (`\oBaiTap[20]`), Câu 12 & 13 (`\dongkeHaiCot{15}`), **chính xác 8 trang PDF / buổi**, kèm `DAP_AN_VA_THANG_DIEM.md`.
* Toàn bộ Câu 13 Hình học của cả 2 buổi được kiểm chứng chặt chẽ qua API `claude-sonnet-5-5`.
