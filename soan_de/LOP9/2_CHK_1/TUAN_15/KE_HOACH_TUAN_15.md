# KẾ HOẠCH TỔNG THỂ TOÁN 9 - TUẦN 15 (CHIẾN LƯỢC THI CUỐI HỌC KỲ I)
## CHỦ ĐỀ TRỌNG TÂM: TỔNG ÔN ĐỀ CHUẨN MA TRẬN CUỐI HỌC KỲ I (CĂN THỨC, HỆ PT, LẬP HỆ PT & ĐƯỜNG TRÒN TIẾP TUYẾN)
### Bám sát chương trình: SGK Toán 9 – Kết nối tri thức với cuộc sống (Chương I–V) & cấu trúc đề CHK1 Sở/Phòng GD&ĐT
### Đơn vị biên soạn: Lớp Toán Thầy Lĩnh

---

## 🎯 I. TUÂN THỦ 4 QUY TẮC CỐT LÕI CỦA THẦY CHO TOÁN 9

1. **10 câu trả lời ngắn (`\shortans`):** 100% câu tính toán ra số / biểu thức ngắn gọn, mỗi câu đúng 1 dòng, 10 ô `KQ:` dóng thẳng hàng dọc sát mép phải.
2. **Câu 11 (2,5 điểm – Trang 1 – Bảng 2 cột `\oBaiTap[20]`):**
   - **11a)** Giải hệ phương trình bậc nhất hai ẩn thông thường (nghiệm nguyên đẹp).
   - **11b)** **Rút gọn biểu thức chứa căn thuần túy (KHÔNG ý phụ)** — chuẩn form Bộ 55 Đề thi vào 10!
3. **Câu 12 (2,5 điểm – Trang 2 – Chia 2 cột `\dongkeHaiCot{16}`):** Giải bài toán bằng cách lập hệ phương trình chuẩn 100% đề CHK1 (Buổi 1: Toán năng suất tăng $\%$ vượt mức kế hoạch; Buổi 2: Toán chuyển động canô xuôi dòng – ngược dòng).
4. **Câu 13 (2,5 điểm – Trang 2 – KHÔNG vẽ trước hình – Chia 2 cột `\dongkeHaiCot{16}`):** Bài toán hình học Đường tròn & Tiếp tuyến chuẩn đề CHK1 (2 ý a, b — kiểm chứng chặt chẽ từng bước qua API `claude-sonnet-5-5`).

---

## 📅 II. PHÂN CHIA CHI TIẾT 2 BUỔI HỌC TUẦN 15 (CHUẨN MA TRẬN THI CHK1)

### 1. Buổi 01: Trọng tâm Đại số (Căn thức, Hệ PT, Toán vượt mức %) & Tiếp tuyến – Hệ thức $OH \cdot OM = R^2$
* **Câu 1–10 (2,5 điểm – `\shortans`):**
  - Câu 1–2: ĐKXĐ của căn thức & Rút gọn biểu thức số chứa căn ($\sqrt{A^2}=|A|$, căn bậc ba).
  - Câu 3–4: Giải phương trình tích / Bất phương trình bậc nhất một ẩn.
  - Câu 5–6: Hệ thức lượng trong tam giác vuông ($\sin, \cos, \tan$ và bài toán thực tế góc nâng đơn giản).
  - Câu 7–8: Độ dài dây cung ($R, d \to AB$) & Vị trí tương đối đường thẳng – đường tròn.
  - Câu 9–10: Độ dài cung tròn $l = \frac{\pi R n}{180}$ & Diện tích hình quạt tròn $S_q = \frac{\pi R^2 n}{360}$.
* **Câu 11 (2,5 điểm – Trang 1 – 2 cột):**
  - **11a)** Giải hệ PT bậc nhất hai ẩn (nghiệm nguyên đẹp).
  - **11b)** Rút gọn biểu thức chứa căn dạng mẫu $\sqrt{x}(\sqrt{x}+k)$ (4 mã đề kiểm chứng SymPy):
    - 101: $\left(\frac{1}{\sqrt{x}+2}-\frac{1}{x+2\sqrt{x}}\right):\frac{\sqrt{x}-1}{2\sqrt{x}+4} = \frac{2}{\sqrt{x}}$
    - 102: $\left(\frac{1}{\sqrt{x}+1}-\frac{1}{x+\sqrt{x}}\right):\frac{\sqrt{x}-1}{2\sqrt{x}+2} = \frac{2}{\sqrt{x}}$
    - 103: $\left(\frac{1}{\sqrt{x}+3}-\frac{1}{x+3\sqrt{x}}\right):\frac{\sqrt{x}-1}{3\sqrt{x}+9} = \frac{3}{\sqrt{x}}$
    - 104: $\left(\frac{1}{\sqrt{x}+4}-\frac{1}{x+4\sqrt{x}}\right):\frac{\sqrt{x}-1}{4\sqrt{x}+16} = \frac{4}{\sqrt{x}}$
* **Câu 12 (2,5 điểm – Trang 2 – 2 cột):** Bài toán thực tế hai tổ sản xuất vượt mức kế hoạch $\%$ (4 mã đề):
  - 101: Tổng $600$, tổ I $+10\%$, tổ II $+20\%$ $\to$ đạt $680$ $\implies (400; 200)$
  - 102: Tổng $700$, tổ I $+10\%$, tổ II $+15\%$ $\to$ đạt $790$ $\implies (300; 400)$
  - 103: Tổng $800$, tổ I $+15\%$, tổ II $+20\%$ $\to$ đạt $940$ $\implies (400; 400)$
  - 104: Tổng $900$, tổ I $+10\%$, tổ II $+20\%$ $\to$ đạt $1030$ $\implies (500; 400)$
* **Câu 13 (2,5 điểm – Trang 2 – KHÔNG vẽ hình – 2 cột):**
  - *Đề bài chuẩn CHK1:* Từ điểm $M$ nằm ngoài đường tròn $(O; R)$, kẻ hai tiếp tuyến $MA, MB$ với $(O)$ ($A, B$ là các tiếp điểm). Gọi $H$ là giao điểm của $OM$ và $AB$.
  - **a) (1,25 điểm)** Chứng minh rằng bốn điểm $M, A, O, B$ cùng thuộc một đường tròn và $OM \perp AB$ tại $H$.
  - **b) (1,25 điểm)** Chứng minh rằng $OH \cdot OM = R^2$ và $MA^2 = MH \cdot MO$.

### 2. Buổi 02: Trọng tâm Biến đổi căn ($x - k^2$), Canô xuôi/ngược dòng & Tiếp tuyến song song – Đường kính
* **Câu 1–10 (2,5 điểm – `\shortans`):**
  - Câu 1–4: Trục căn thức, căn bậc ba, nghiệm hệ phương trình, bất phương trình bậc nhất.
  - Câu 5–6: Tỉ số lượng giác & tính cạnh trong tam giác vuông.
  - Câu 7–8: Hai đường tròn tiếp xúc ngoài/trong ($OO' = R \pm r$) & tính chất hai tiếp tuyến cắt nhau.
  - Câu 9–10: Diện tích hình vành khuyên $\pi(R^2 - r^2)$ & số đo góc nội tiếp / góc ở tâm.
* **Câu 11 (2,5 điểm – Trang 1 – 2 cột):**
  - **11a)** Giải hệ PT bậc nhất hai ẩn (nghiệm nguyên đẹp).
  - **11b)** Rút gọn biểu thức chứa căn dạng mẫu $x - k^2$ (4 mã đề kiểm chứng SymPy):
    - 101: $\left(\frac{2}{\sqrt{x}-2}-\frac{\sqrt{x}+4}{x-4}\right):\frac{\sqrt{x}}{\sqrt{x}+2} = \frac{1}{\sqrt{x}-2}$
    - 102: $\left(\frac{2}{\sqrt{x}-3}-\frac{\sqrt{x}+6}{x-9}\right):\frac{\sqrt{x}}{\sqrt{x}+3} = \frac{1}{\sqrt{x}-3}$
    - 103: $\left(\frac{2}{\sqrt{x}-1}-\frac{\sqrt{x}+2}{x-1}\right):\frac{\sqrt{x}}{\sqrt{x}+1} = \frac{1}{\sqrt{x}-1}$
    - 104: $\left(\frac{2}{\sqrt{x}-4}-\frac{\sqrt{x}+8}{x-16}\right):\frac{\sqrt{x}}{\sqrt{x}+4} = \frac{1}{\sqrt{x}-4}$
* **Câu 12 (2,5 điểm – Trang 2 – 2 cột):** Bài toán thực tế canô chạy xuôi dòng – ngược dòng (đặt $u = \frac{1}{v_{\text{xuôi}}}$, $v = \frac{1}{v_{\text{ngược}}}$ hoặc lập hệ từ 2 chuyến chạy, số liệu cực đẹp):
  - 101: ($60\text{ km}$ xuôi + $60\text{ km}$ ngược hết $5\text{ h}$; $90\text{ km}$ xuôi + $40\text{ km}$ ngược hết $5\text{ h}$) $\implies v_{\text{canô}} = 25\text{ km/h},\; v_{\text{nước}} = 5\text{ km/h}$.
  - 102: ($48\text{ km}$ xuôi + $54\text{ km}$ ngược hết $5\text{ h}$; $72\text{ km}$ xuôi + $36\text{ km}$ ngược hết $5\text{ h}$) $\implies v_{\text{canô}} = 21\text{ km/h},\; v_{\text{nước}} = 3\text{ km/h}$.
  - 103: ($50\text{ km}$ xuôi + $45\text{ km}$ ngược hết $5\text{ h}$; $75\text{ km}$ xuôi + $30\text{ km}$ ngược hết $5\text{ h}$) $\implies v_{\text{canô}} = 20\text{ km/h},\; v_{\text{nước}} = 5\text{ km/h}$.
  - 104: ($72\text{ km}$ xuôi + $72\text{ km}$ ngược hết $5\text{ h}$; $108\text{ km}$ xuôi + $48\text{ km}$ ngược hết $5\text{ h}$) $\implies v_{\text{canô}} = 30\text{ km/h},\; v_{\text{nước}} = 6\text{ km/h}$.
* **Câu 13 (2,5 điểm – Trang 2 – KHÔNG vẽ hình – 2 cột):**
  - *Đề bài chuẩn CHK1:* Cho nửa đường tròn tâm $O$ đường kính $AB = 2R$. Kẻ hai tiếp tuyến $Ax, By$ với nửa đường tròn ($Ax, By$ cùng thuộc nửa mặt phẳng bờ $AB$ chứa nửa đường tròn). Lấy điểm $M$ thuộc nửa đường tròn ($M \ne A, B$), tiếp tuyến tại $M$ cắt $Ax, By$ lần lượt tại $C$ và $D$.
  - **a) (1,25 điểm)** Chứng minh rằng $\widehat{COD} = 90^\circ$ và $CD = AC + BD$.
  - **b) (1,25 điểm)** Chứng minh rằng $AC \cdot BD = R^2$ và đường tròn đường kính $CD$ tiếp xúc với $AB$ tại $O$.

---

## 📐 III. QUY CHUẨN KỸ THUẬT XUẤT BẢN
* Chuẩn `AGENTS.md`: Header 1 dòng, ô điểm `\rule{0pt}{1.8cm}`, 10 câu `\shortans`, Câu 11 (`\oBaiTap[20]`), Câu 12 & 13 (`\dongkeHaiCot{16}`), **chính xác 8 trang PDF / buổi**, kèm `DAP_AN_VA_THANG_DIEM.md`.
* Toàn bộ Câu 13 Hình học của cả 2 buổi sẽ được kiểm chứng và chuẩn hóa lời giải qua API `claude-sonnet-5-5`.
