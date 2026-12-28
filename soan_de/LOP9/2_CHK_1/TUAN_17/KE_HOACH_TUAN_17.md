# KẾ HOẠCH TỔNG THỂ TOÁN 9 - TUẦN 17 (THI THỬ CUỐI HỌC KÌ I & TIỀN TUYỂN SINH 10)
## CHỦ ĐỀ: 02 ĐỀ THI THỬ CHK1 TOÀN DIỆN + 02 PHIẾU BÀI GIẢNG RIÊNG (CÂU 11–13)
### Chương trình: SGK Toán 9 GDPT 2018 (Kết nối tri thức) — Không bó hẹp theo bài tuần 17

---

## 🎯 I. TUÂN THỦ QUY CHUẨN TOÁN 9
- **Phiếu kiểm tra (`Phieu_Kiem_Tra_Tuan_17_Buoi_01/02.pdf`):** 4 mã đề (`101, 102, 103, 104`), chính xác **8 trang PDF**, Header 3 cột chuẩn mới, Footer `TOÁN 9 - TUẦN 17 - BUỔI 1/2`.
  - **Câu 1–10 (2,5đ — `\shortans`):** 10 câu trả lời ngắn phủ toàn bộ Chương I–V, 10 ô `KQ:` thẳng cột sát mép phải.
  - **Câu 11 (2,5đ — Trang 1 — 2 cột `\oBaiTap[20]`):** a) Giải hệ phương trình bậc nhất hai ẩn (1,25đ); b) **Rút gọn biểu thức chứa căn thuần túy (KHÔNG ý phụ)** (1,25đ).
  - **Câu 12 (2,5đ — Trang 2 — 2 cột `\dongkeHaiCot{15}`):** Giải bài toán bằng cách lập hệ phương trình chuẩn đề thi CHK1.
  - **Câu 13 (2,5đ — Trang 2 — KHÔNG vẽ hình — 2 cột `\dongkeHaiCot{15}`):** Hình học Đường tròn – Tiếp tuyến 2 ý (a, b), chuẩn GDPT 2018 (dùng tam giác đồng dạng & tỉ số lượng giác, kiểm chứng chặt qua API `claude-sonnet-5-5`).
- **Phiếu bài giảng riêng (`BAI_GIANG.pdf` — 2 trang A4/buổi):** Đổi số 100%, tổng hợp **Câu 11 (a: 2 hệ PT; b: 2 bài rút gọn căn) + Câu 12 (1 bài toán giải hệ PT) + Câu 13 (1 bài hình học đường tròn)**, kèm `DAP_AN_BAI_GIANG.md`.

---

## 📅 II. MA TRẬN CHI TIẾT 2 BUỔI HỌC TUẦN 17

### 1. Buổi 01: Đề Thi Thử CHK1 Số 1 — Rút Gọn Căn Mẫu $\sqrt{x}(\sqrt{x}-a)$, Toán Chuyển Động Ngược Chiều & Hai Tiếp Tuyến $OM = 2R$
* **Câu 1–10 (2,5đ — `\shortans`):** ĐKXĐ căn bậc hai, trục căn thức, rút gọn $\sqrt{(\sqrt{a}-b)^2}$, nghiệm PT tích, BPT bậc nhất, tỉ số lượng giác góc nhọn & bài toán thực tế góc nâng, khoảng cách từ tâm đến dây cung, vị trí tương đối 2 đường tròn, độ dài cung tròn & diện tích hình quạt tròn.
* **Câu 11 (2,5đ — Trang 1 — 2 cột):**
  - **11a) (1,25đ)** Giải hệ phương trình bậc nhất hai ẩn có dấu ngoặc đơn giản (nghiệm nguyên đẹp).
  - **11b) (1,25đ)** Rút gọn biểu thức chứa căn thuần túy (kiểm chứng SymPy):
    - 101: $P = \left(\dfrac{\sqrt{x}}{\sqrt{x} - 1} - \dfrac{1}{x - \sqrt{x}}\right) : \dfrac{\sqrt{x} + 1}{\sqrt{x}} = 1$ (hoặc $\left(\dfrac{1}{\sqrt{x}-1} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x}+1}{x-1} = \dfrac{1}{\sqrt{x}}$ — dùng dạng ra $\dfrac{1}{\sqrt{x}}$ để phân hóa tốt hơn!).
    - Check: $\left(\dfrac{1}{\sqrt{x}-a} - \dfrac{1}{\sqrt{x}}\right) : \dfrac{\sqrt{x}+a}{x-a^2} = \dfrac{a}{\sqrt{x}(\sqrt{x}-a)} \cdot \dfrac{(\sqrt{x}-a)(\sqrt{x}+a)}{\sqrt{x}+a} = \dfrac{a}{\sqrt{x}}$ ($x > 0, x \ne a^2$) với $a = 1, 2, 3, 4$ cho 4 mã 101–104! SIÊU GỌN VÀ CHUẨN ĐỀ THI VÀO 10!!
* **Câu 12 (2,5đ — Toán Chuyển động hai xe đi ngược chiều gặp nhau — 4 mã đề):**
  - 101: Quãng đường $AB = 210\text{ km}$, 2 xe đi ngược chiều sau $2\text{ h}$ gặp nhau; vận tốc xe 1 hơn xe 2 là $15\text{ km/h}$ $\Rightarrow (60\text{ km/h};\; 45\text{ km/h})$.
  - 102: Quãng đường $AB = 270\text{ km}$, sau $3\text{ h}$ gặp nhau; xe 1 nhanh hơn xe 2 là $10\text{ km/h}$ $\Rightarrow (50\text{ km/h};\; 40\text{ km/h})$.
  - 103: Quãng đường $AB = 220\text{ km}$, sau $2\text{ h}$ gặp nhau; xe 1 nhanh hơn xe 2 là $10\text{ km/h}$ $\Rightarrow (60\text{ km/h};\; 50\text{ km/h})$.
  - 104: Quãng đường $AB = 300\text{ km}$, sau $3\text{ h}$ gặp nhau; xe 1 nhanh hơn xe 2 là $20\text{ km/h}$ $\Rightarrow (60\text{ km/h};\; 40\text{ km/h})$.
* **Câu 13 (2,5đ — Hình học Đường tròn: Hai tiếp tuyến với $OM = 2R$ & Tính toán theo $R$ — kiểm chứng API):**
  - Cho đường tròn $(O; R)$ và điểm $M$ nằm ngoài $(O)$ sao cho $OM = 2R$. Kẻ hai tiếp tuyến $MA, MB$ tới $(O)$ ($A, B$ là các tiếp điểm). Gọi $H$ là giao điểm của $OM$ và $AB$. *(Các mã 102–104 đổi tên điểm.)*
  - **a) (1,25đ)** Chứng minh bốn điểm $M, A, O, B$ cùng thuộc một đường tròn và $OM \perp AB$ tại trung điểm $H$ của $AB$.
  - **b) (1,25đ)** Tính $MA$, số đo góc $\widehat{AMB}$, độ dài $OH$ và $AB$ theo $R$ (dùng Pythagore & Tỉ số lượng giác — $MA = R\sqrt{3}$, $\widehat{AMB} = 60^\circ$, $OH = \frac{R}{2}$, $AB = R\sqrt{3}$).

### 2. Buổi 02: Đề Thi Thử CHK1 Số 2 — Rút Gọn Căn Tổng Hợp, Toán Kế Hoạch Sản Xuất Vượt Mức % & Nửa Đường Tròn – Tiếp Tuyến $CD = AC + BD$
* **Câu 1–10 (2,5đ — `\shortans`):** Trục căn thức, căn bậc ba, ĐKXĐ, BPT bậc nhất, hệ PT nhanh, bài toán thực tế thang dựa tường, góc phụ nhau ($\sin\alpha = \cos\beta$), diện tích hình vành khuyên, cung tròn & quạt tròn, tiếp xúc trong/ngoài hai đường tròn.
* **Câu 11 (2,5đ — Trang 1 — 2 cột):**
  - **11a) (1,25đ)** Giải hệ phương trình bậc nhất hai ẩn (nghiệm nguyên đẹp).
  - **11b) (1,25đ)** Rút gọn biểu thức chứa căn thuần túy (kiểm chứng SymPy):
    - Dạng $P = \left(\dfrac{\sqrt{x}}{\sqrt{x}+a} + \dfrac{a}{\sqrt{x}-a}\right) : \dfrac{x + a^2}{x - a^2}$ ($x \ge 0, x \ne a^2$) $\Rightarrow \dfrac{x - a\sqrt{x} + a\sqrt{x} + a^2}{x - a^2} \cdot \dfrac{x - a^2}{x + a^2} = 1$? (Muốn kết quả chứa $\sqrt{x}$ đẹp hơn: đổi mẫu chia thành $\dfrac{x + a^2}{\sqrt{x} - a} \Rightarrow P = \dfrac{1}{\sqrt{x} + a}$!).
    - Check: $\left(\dfrac{\sqrt{x}}{\sqrt{x}+a} + \dfrac{a}{\sqrt{x}-a}\right) : \dfrac{x + a^2}{\sqrt{x} - a} = \dfrac{x + a^2}{(\sqrt{x}+a)(\sqrt{x}-a)} \cdot \dfrac{\sqrt{x}-a}{x + a^2} = \dfrac{1}{\sqrt{x} + a}$ với $a = 1, 2, 3, 4$! QUÁ ĐẸP!!
* **Câu 12 (2,5đ — Toán Hai tổ sản xuất vượt mức kế hoạch % — 4 mã đề):**
  - 101: Kế hoạch $600$ sản phẩm; tổ I vượt $15\%$, tổ II vượt $10\%$, thực tế đạt $675$ sp $\Rightarrow (300;\; 300)$? Chỉnh khác nhau: tổng $700$ sp, vượt $15\%$ và $10\%$ đạt $790$ sp $\Rightarrow 0{,}15x + 0{,}10y = 90 \Rightarrow x = 400,\; y = 300$!
  - 102: Kế hoạch $800$ sp; tổ I vượt $10\%$, tổ II vượt $20\%$, thực tế đạt $910$ sp $\Rightarrow 0{,}10x + 0{,}20y = 110 \Rightarrow y = 300,\; x = 500$!
  - 103: Kế hoạch $900$ sp; tổ I vượt $15\%$, tổ II vượt $20\%$, thực tế đạt $1\,055$ sp $\Rightarrow 0{,}15x + 0{,}20y = 155 \Rightarrow y = 400,\; x = 500$!
  - 104: Kế hoạch $1\,000$ sp; tổ I vượt $12\%$, tổ II vượt $18\%$, thực tế đạt $1\,156$ sp $\Rightarrow 0{,}12x + 0{,}18y = 156 \Rightarrow y = 600,\; x = 400$!
* **Câu 13 (2,5đ — Hình học Đường tròn kinh điển số 4: Nửa đường tròn đường kính $AB$ và tiếp tuyến $CD$ — kiểm chứng API):**
  - Cho nửa đường tròn $(O; R)$ đường kính $AB$. Kẻ hai tia tiếp tuyến $Ax, By$ cùng phía với nửa đường tròn. Lấy điểm $M$ thuộc nửa đường tròn ($M \ne A, B$). Tiếp tuyến tại $M$ của $(O)$ cắt $Ax, By$ lần lượt tại $C$ và $D$. *(Các mã 102–104 đổi tên điểm.)*
  - **a) (1,25đ)** Chứng minh rằng $CD = AC + BD$ và $\widehat{COD} = 90^\circ$.
  - **b) (1,25đ)** Chứng minh $AC \cdot BD = R^2$ (dùng $\triangle OAC \sim \triangle DBO$ (g.g) chuẩn GDPT 2018) và chứng minh $AB$ là tiếp tuyến của đường tròn đường kính $CD$.
