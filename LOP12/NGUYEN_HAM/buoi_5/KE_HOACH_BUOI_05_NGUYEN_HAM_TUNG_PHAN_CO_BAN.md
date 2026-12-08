# KẾ HOẠCH BÀI DẠY: NGUYÊN HÀM (BUỔI 5)
## CHUYÊN ĐỀ: PHƯƠNG PHÁP NGUYÊN HÀM TỪNG PHẦN CƠ BẢN
*(Chương trình Toán 12 -- GDPT 2018 | Lớp Toán Thầy Lĩnh | Bộ 8 Trang A4 Có Dòng Kẻ)*

---

## 🎯 I. MỤC TIÊU SƯ PHẠM BUỔI 5

1. **Chuyển dịch tư duy: Từ Đổi biến số sang Nguyên hàm từng phần:**
   - Ở Buổi 3 & 4, học sinh đã thành thạo kỹ năng nhận diện vi phân $u'(x)\,dx$ để đổi biến số.
   - Buổi 5 giới thiệu trụ cột thứ hai của phép tính nguyên hàm: **Phương pháp Nguyên hàm từng phần** dành cho các tích của hai hàm số khác họ (không có quan hệ đạo hàm trực tiếp).
   - Khắc sâu công thức nền tảng:
     $$\int u \, dv = u \cdot v - \int v \, du$$
     và khẩu quyết chọn $u$ bất biến: **"Nhất Lô -- Nhì Đa -- Tam Lượng -- Tứ Mũ"**.

2. **Làm chủ 6 dạng nguyên hàm từng phần cơ bản & kỹ thuật hỗ trợ:**
   - **Dạng 1 (Đa thức $\times$ Hàm mũ):** $\int (ax+b)e^{cx+d}\,dx$ — rèn chuẩn hóa bước đặt $u, dv$ và chia hệ số $c$.
   - **Dạng 2 (Đa thức $\times$ Lượng giác):** $\int (ax+b)\sin(cx+d)\,dx$, $\int (ax+b)\cos(cx+d)\,dx$ — chống sai dấu nguyên hàm $\sin/\cos$.
   - **Dạng 3 (Hàm Logarit):** $\int P(x)\ln x\,dx$, $\int \ln(ax+b)\,dx$ — ưu tiên *"Nhất Lô"* và mẹo chọn hằng số $v$ để triệt tiêu mẫu.
   - **Dạng 4 (Từng phần bậc hai & Kỹ thuật "Múa cột"):** $\int P_2(x)e^{ax}\,dx$, $\int P_2(x)\sin x\,dx$, $\int \ln^2 x\,dx$ — giải nhanh bằng sơ đồ đường chéo.
   - **Dạng 5 (Lượng giác đặc biệt & Hạ bậc kết hợp):** $\int \frac{P(x)}{\cos^2 x}\,dx$, $\int \frac{P(x)}{\sin^2 x}\,dx$, $\int x\sin^2 x\,dx$, $\int x\tan^2 x\,dx$.
   - **Dạng 6 (Từng phần xoay vòng & Đổi biến nhẹ kết hợp):** $\int e^{ax}\sin bx\,dx$, $\int e^{\sqrt{x}}\,dx$, $\int x^3 e^{x^2}\,dx$.
   - **Nâng cao nhẹ & Ứng dụng:** Phản xạ múa cột, bài toán hàm ẩn $\int u(x)f'(x)\,dx$, tìm hằng số $C$ và toán thực tế liên môn.

3. **Quy chuẩn tài liệu (đồng bộ hoàn toàn với Buổi 3 & Buổi 4):**
   - Phiếu gồm **chính xác 8 trang A4** (4 tờ in 2 mặt).
   - Dòng kẻ chấm mờ cự ly $18{,}5\text{pt}$ chuẩn viết tay học sinh THPT.
   - Đầu mỗi trang có khung **"PHƯƠNG PHÁP VÀNG & CẢNH BÁO LỖI SAI"**.
   - Bố trí lề đáy chuẩn đẹp **10 -- 15 mm** trên cả 8 trang.

---

## 📑 II. MA TRẬN 8 TRANG A4 CHI TIẾT

```
[Trang 1: Công thức & Đa thức × Hàm mũ] ────► [Trang 2: Đa thức × Lượng giác (sin, cos)]
                   │                                                │
[Trang 3: Nguyên hàm chứa Logarit (ln)] ────► [Trang 4: Từng phần bậc 2 & Sơ đồ Múa cột]
                   │                                                │
[Trang 5: Lượng giác 1/cos², 1/sin² & Hạ bậc] ► [Trang 6: Từng phần Xoay vòng & Đổi biến nhẹ]
                   │                                                │
[Trang 7: Múa cột siêu tốc & Hàm ẩn 8+] ────► [Trang 8: Tìm hằng số C & Toán thực tế liên môn]
```

---

### 📄 TRANG 1: CÔNG THỨC NGUYÊN HÀM TỪNG PHẦN & DẠNG ĐA THỨC $\times$ HÀM MŨ
* **Khung ghi nhớ:**
  - Công thức: $\displaystyle\int u \, dv = u \cdot v - \int v \, du$.
  - **Thứ tự ưu tiên đặt $u$:** **"Nhất Lô -- Nhì Đa -- Tam Lượng -- Tứ Mũ"** ($\ln \to P(x) \to \sin/\cos \to e^{ax+b}$).
  - Với dạng $\int P(x)e^{ax+b}\,dx$: Đặt $u = P(x) \implies du = P'(x)\,dx$; đặt $dv = e^{ax+b}\,dx \implies v = \frac{1}{a}e^{ax+b}$.
* **Bài 1 (4,0 điểm) -- Nguyên hàm dạng $x \cdot e^{ax+b}$ cơ bản (4 câu, mỗi câu 6 dòng kẻ):**
  - a) $\displaystyle\int x e^x \, dx$
  - b) $\displaystyle\int x e^{2x} \, dx$
  - c) $\displaystyle\int x e^{-x} \, dx$
  - d) $\displaystyle\int x e^{3x + 1} \, dx$
* **Bài 2 (4,0 điểm) -- Nguyên hàm dạng $(ax + b)e^{cx + d}$ (4 câu, mỗi câu 6 dòng kẻ):**
  - a) $\displaystyle\int (x + 2)e^x \, dx$
  - b) $\displaystyle\int (2x - 1)e^x \, dx$
  - c) $\displaystyle\int (2x + 3)e^{2x} \, dx$
  - d) $\displaystyle\int (3x - 2)e^{-x} \, dx$

---

### 📄 TRANG 2: DẠNG ĐA THỨC BẬC NHẤT $\times$ LƯỢNG GIÁC ($\sin, \cos$)
* **Khung phương pháp:**
  - Theo quy tắc **"Nhì Đa -- Tam Lượng"**: Đặt $u = P(x)$, $dv = \sin(ax+b)\,dx$ hoặc $dv = \cos(ax+b)\,dx$.
  - **Cảnh báo sai dấu kinh điển:** $\displaystyle\int \sin(ax+b)\,dx = -\frac{1}{a}\cos(ax+b)$ *(có dấu trừ)*; $\displaystyle\int \cos(ax+b)\,dx = \frac{1}{a}\sin(ax+b)$ *(dấu cộng)*.
* **Bài 3 (4,0 điểm) -- Tích $x$ với $\sin$, $\cos$ cơ bản (4 câu, mỗi câu 7 dòng kẻ):**
  - a) $\displaystyle\int x \sin x \, dx$
  - b) $\displaystyle\int x \cos x \, dx$
  - c) $\displaystyle\int x \sin 2x \, dx$
  - d) $\displaystyle\int x \cos 3x \, dx$
* **Bài 4 (4,0 điểm) -- Đa thức bậc nhất nhân lượng giác góc $ax + b$ (4 câu, mỗi câu 6 dòng kẻ):**
  - a) $\displaystyle\int (x + 1)\sin x \, dx$
  - b) $\displaystyle\int (2x - 1)\cos x \, dx$
  - c) $\displaystyle\int (2x + 1)\sin 2x \, dx$
  - d) $\displaystyle\int (x - 1)\cos(2x + 1) \, dx$

---

### 📄 TRANG 3: DẠNG HÀM SỐ LOGARIT ($\ln x$ VÀ $\ln(ax + b)$)
* **Khung phương pháp:**
  - Quy tắc **"NHẤT LÔ"**: Gặp $\ln$ luôn đặt $u = \ln(\dots)$, phần còn lại là $dv = P(x)\,dx$.
  - **Mẹo chọn hằng số $v$ triệt tiêu mẫu:** Khi tính $\int \ln(ax+b)\,dx$, đặt $u = \ln(ax+b) \implies du = \frac{a}{ax+b}\,dx$, chọn $v = x + \frac{b}{a}$ (thay vì $v = x$) để $v\,du = dx$ rút gọn trực tiếp!
* **Bài 5 (4,0 điểm) -- Nguyên hàm chứa $\ln x$ cơ bản (4 câu, mỗi câu 7 dòng kẻ):**
  - a) $\displaystyle\int \ln x \, dx$
  - b) $\displaystyle\int x \ln x \, dx$
  - c) $\displaystyle\int x^2 \ln x \, dx$
  - d) $\displaystyle\int (2x + 1)\ln x \, dx$
* **Bài 6 (4,0 điểm) -- Nguyên hàm chứa $\ln(ax+b)$ và mẫu lũy thừa (4 câu, mỗi câu 6 dòng kẻ):**
  - a) $\displaystyle\int \ln(x + 1) \, dx$
  - b) $\displaystyle\int \ln(2x + 3) \, dx$
  - c) $\displaystyle\int \frac{\ln x}{x^2} \, dx$
  - d) $\displaystyle\int x \ln(x + 1) \, dx$ *(Gợi ý: Đặt $u = \ln(x+1)$, chọn $v = \frac{x^2 - 1}{2}$)*

---

### 📄 TRANG 4: TỪNG PHẦN BẬC HAI & KỸ THUẬT "MÚA CỘT" (SƠ ĐỒ ĐƯỜNG CHÉO)
* **Khung phương pháp:**
  - Khi đa thức $P(x)$ có bậc $2$ (hoặc $3$) nhân với $e^{ax}, \sin x, \cos x$: áp dụng từng phần **2 lần liên tiếp** hoặc lập **Bảng múa cột**:
    - Cột trái ($u$): lấy **đạo hàm** liên tiếp đến khi bằng $0$.
    - Cột phải ($dv$): lấy **nguyên hàm** liên tiếp tương ứng.
    - Nhân chéo xuống và **đan dấu** $+, -, +, \dots$
* **Bài 7 (4,0 điểm) -- Đa thức bậc hai nhân hàm số mũ (4 câu, mỗi câu 7 dòng kẻ):**
  - a) $\displaystyle\int x^2 e^x \, dx$
  - b) $\displaystyle\int x^2 e^{-x} \, dx$
  - c) $\displaystyle\int (x^2 + 2x)e^x \, dx$
  - d) $\displaystyle\int (x^2 - 1)e^{2x} \, dx$
* **Bài 8 (4,0 điểm) -- Đa thức bậc hai nhân lượng giác & bình phương logarit (4 câu, mỗi câu 6 dòng kẻ):**
  - a) $\displaystyle\int x^2 \sin x \, dx$
  - b) $\displaystyle\int x^2 \cos x \, dx$
  - c) $\displaystyle\int (x^2 + 1)\sin x \, dx$
  - d) $\displaystyle\int \ln^2 x \, dx$

---

### 📄 TRANG 5: LƯỢNG GIÁC ĐẶC BIỆT ($\frac{1}{\cos^2 x}, \frac{1}{\sin^2 x}$) & HẠ BẬC KẾT HỢP
* **Khung phương pháp:**
  - Ghi nhớ cặp nguyên hàm đặc biệt: $\displaystyle\int \frac{dx}{\cos^2 x} = \tan x + C$; $\displaystyle\int \frac{dx}{\sin^2 x} = -\cot x + C$; $\displaystyle\int \tan x\,dx = -\ln|\cos x| + C$; $\displaystyle\int \cot x\,dx = \ln|\sin x| + C$.
  - Khi gặp $\sin^2 x, \cos^2 x, \sin x\cos x$ nhân với $x$: dùng **công thức nhân đôi / hạ bậc** trước rồi mới từng phần!
* **Bài 9 (4,0 điểm) -- Dạng $\dfrac{P(x)}{\cos^2(ax)}$ và $\dfrac{P(x)}{\sin^2(ax)}$ (4 câu, mỗi câu 7 dòng kẻ):**
  - a) $\displaystyle\int \frac{x}{\cos^2 x} \, dx$
  - b) $\displaystyle\int \frac{x}{\sin^2 x} \, dx$
  - c) $\displaystyle\int \frac{2x + 1}{\cos^2 x} \, dx$
  - d) $\displaystyle\int \frac{x}{\cos^2 2x} \, dx$
* **Bài 10 (4,0 điểm) -- Biến đổi lượng giác kết hợp từng phần (4 câu, mỗi câu 6 dòng kẻ):**
  - a) $\displaystyle\int x \sin x \cos x \, dx$
  - b) $\displaystyle\int x \cos^2 x \, dx$
  - c) $\displaystyle\int x \sin^2 x \, dx$
  - d) $\displaystyle\int x \tan^2 x \, dx$ *(Gợi ý: Tách $\tan^2 x = \frac{1}{\cos^2 x} - 1$)*

---

### 📄 TRANG 6: TỪNG PHẦN XOAY VÒNG & KẾT HỢP ĐỔI BIẾN ĐƠN GIẢN
* **Khung phương pháp:**
  - **Dạng xoay vòng ($\int e^{ax}\sin bx\,dx$, $\int e^{ax}\cos bx\,dx$):** Thực hiện từng phần **2 lần** (chọn thống nhất $u$ cùng một loại hàm ở cả 2 lần) để quay lại nguyên hàm $I$ ban đầu, rồi chuyển vế tìm $I$.
  - **Kết hợp đổi biến nhẹ + từng phần:** Gặp $e^{\sqrt{x}}, \cos\sqrt{x}, x^3 e^{x^2}$ $\implies$ đổi biến $t = \sqrt{x}$ hoặc $t = x^2$ trước để đưa về từng phần cơ bản.
* **Bài 11 (4,0 điểm) -- Nguyên hàm từng phần xoay vòng (4 câu, mỗi câu 7 dòng kẻ):**
  - a) $\displaystyle\int e^x \sin x \, dx$
  - b) $\displaystyle\int e^x \cos x \, dx$
  - c) $\displaystyle\int e^{2x} \sin x \, dx$
  - d) $\displaystyle\int e^{-x} \cos 2x \, dx$
* **Bài 12 (4,0 điểm) -- Kết hợp đổi biến nhẹ và từng phần (4 câu, mỗi câu 6 dòng kẻ):**
  - a) $\displaystyle\int e^{\sqrt{x}} \, dx$
  - b) $\displaystyle\int \cos\sqrt{x} \, dx$
  - c) $\displaystyle\int x^3 e^{x^2} \, dx$
  - d) $\displaystyle\int \frac{\ln(\ln x)}{x} \, dx$

---

### 📄 TRANG 7: MÚA CỘT SIÊU TỐC & BÀI TOÁN HÀM ẨN TỪNG PHẦN (MỨC 8+)
* **Khung phương pháp:**
  - **4 kết quả từng phần chuẩn nên nhớ nhanh:**
    1) $\int x e^x dx = (x - 1)e^x + C$; \qquad 2) $\int \ln x\,dx = x\ln x - x + C$;
    3) $\int x\sin x\,dx = -x\cos x + \sin x + C$; \quad 4) $\int x\cos x\,dx = x\sin x + \cos x + C$.
  - **Nguyên hàm từng phần cho hàm ẩn:** $\displaystyle\int u(x)f'(x)\,dx = u(x)f(x) - \int u'(x)f(x)\,dx$.
* **Bài 13 (4,0 điểm) -- Tính nhanh bằng kỹ thuật múa cột (4 câu, mỗi câu 4 dòng kẻ):**
  - a) $\displaystyle\int (x - 3)e^x \, dx =$
  - b) $\displaystyle\int (4x + 1)e^{2x} \, dx =$
  - c) $\displaystyle\int (2x + 3)\cos x \, dx =$
  - d) $\displaystyle\int x^3 e^x \, dx =$
* **Bài 14 (4,0 điểm) -- Bài toán hàm ẩn ứng dụng nguyên hàm từng phần (2 câu, mỗi câu 7 dòng kẻ):**
  - a) Biết $F(x) = x^2 e^x$ là một nguyên hàm của hàm số $f(x)$ trên $\mathbb{R}$. Hãy tính nguyên hàm $\displaystyle\int x f'(x) \, dx$ (biểu diễn kết quả tường minh theo $x$).
  - b) Biết $F(x) = x e^x$ là một nguyên hàm của hàm số $f(x)$ trên $\mathbb{R}$. Hãy tìm họ nguyên hàm của hàm số $g(x) = (x + 1)f'(x)$ và xác định nguyên hàm $G(x)$ của $g(x)$ thỏa mãn $G(0) = 2$.

---

### 📄 TRANG 8: TÌM HẰNG SỐ $C$ & BÀI TOÁN THỰC TẾ LIÊN MÔN
* **Khung phương pháp:**
  - Tìm họ nguyên hàm $F(x) + C$ bằng từng phần, sau đó thế điều kiện $F(x_0) = y_0$ để xác định hằng số $C$.
  - Ứng dụng thực tế: Chuyển động tắt dần theo hàm mũ $s(t) = \int v(t)\,dt$; Dược động học hấp thu thuốc $Q(t) = \int Q'(t)\,dt$.
* **Bài 15 (4,0 điểm) -- Tìm nguyên hàm $F(x)$ thỏa mãn điều kiện ban đầu (2 câu, mỗi câu 8 dòng kẻ):**
  - a) Tìm nguyên hàm $F(x)$ của hàm số $f(x) = (2x + 1)e^x$, biết rằng $F(0) = 5$.
  - b) Tìm nguyên hàm $F(x)$ của hàm số $f(x) = x\ln x$ (với $x > 0$), biết rằng đồ thị hàm số $F(x)$ đi qua điểm $M(1; 2)$.
* **Bài 16 (4,0 điểm) -- Bài toán thực tế liên môn Vật lý & Y học (2 câu, mỗi câu 7 dòng kẻ):**
  - a) **[Vật lý -- Chuyển động chịu lực cản tắt dần]** Một xe thử nghiệm chạy trên đường ray thẳng có vận tốc tức thời sau $t$ giây ($t \ge 0$) được mô tả bởi công thức $v(t) = 20 t e^{-0{,}5t}\text{ (m/s)}$. Biết tại thời điểm ban đầu $t = 0$, xe ở vị trí xuất phát $s(0) = 0\text{ m}$.
    - 1) Thiết lập hàm quãng đường $s(t)$ của xe theo thời gian $t$.
    - 2) Tính quãng đường xe đi được sau $4$ giây đầu tiên (làm tròn kết quả đến hàng phần chục).
  - b) **[Y học -- Tốc độ hấp thu dược chất]** Trong một thí nghiệm dược động học, tốc độ hấp thu dược chất vào mô sau $t$ giờ ($t \ge 0$) được mô tả bởi hàm số $Q'(t) = 10\ln(t + 1)\text{ (mg/giờ)}$. Biết tại thời điểm bắt đầu ($t = 0$), lượng dược chất hấp thu bằng $0$ ($Q(0) = 0$).
    - 1) Xác định hàm số tổng lượng dược chất hấp thu $Q(t)$ theo thời gian $t$.
    - 2) Tính tổng lượng dược chất hấp thu sau $3$ giờ (làm tròn kết quả đến $2$ chữ số thập phân).

---

## ✅ III. KIỂM CHỨNG ĐÁP ÁN NHANH (TÓM TẮT)

| Trang | Bài | Kết quả kiểm chứng |
| :---: | :---: | :--- |
| **1** | Bài 1 | a) $(x-1)e^x+C$; b) $\frac{2x-1}{4}e^{2x}+C$; c) $-(x+1)e^{-x}+C$; d) $\frac{3x-1}{9}e^{3x+1}+C$ |
| **1** | Bài 2 | a) $(x+1)e^x+C$; b) $(2x-3)e^x+C$; c) $(x+1)e^{2x}+C$; d) $-(3x+1)e^{-x}+C$ |
| **2** | Bài 3 | a) $-x\cos x+\sin x+C$; b) $x\sin x+\cos x+C$; c) $-\frac{x}{2}\cos 2x+\frac{1}{4}\sin 2x+C$; d) $\frac{x}{3}\sin 3x+\frac{1}{9}\cos 3x+C$ |
| **2** | Bài 4 | a) $-(x+1)\cos x+\sin x+C$; b) $(2x-1)\sin x+2\cos x+C$; c) $-\frac{2x+1}{2}\cos 2x+\frac{1}{2}\sin 2x+C$; d) $\frac{x-1}{2}\sin(2x+1)+\frac{1}{4}\cos(2x+1)+C$ |
| **3** | Bài 5 | a) $x\ln x-x+C$; b) $\frac{x^2}{2}\ln x-\frac{x^2}{4}+C$; c) $\frac{x^3}{3}\ln x-\frac{x^3}{9}+C$; d) $(x^2+x)\ln x-\frac{x^2}{2}-x+C$ |
| **3** | Bài 6 | a) $(x+1)\ln(x+1)-x+C$; b) $\frac{2x+3}{2}\ln(2x+3)-x+C$; c) $-\frac{\ln x+1}{x}+C$; d) $\frac{x^2-1}{2}\ln(x+1)-\frac{x^2}{4}+\frac{x}{2}+C$ |
| **4** | Bài 7 | a) $(x^2-2x+2)e^x+C$; b) $-(x^2+2x+2)e^{-x}+C$; c) $x^2e^x+C$; d) $\frac{2x^2-2x-1}{4}e^{2x}+C$ |
| **4** | Bài 8 | a) $(-x^2+2)\cos x+2x\sin x+C$; b) $(x^2-2)\sin x+2x\cos x+C$; c) $(-x^2+1)\cos x+2x\sin x+C$; d) $x\ln^2 x-2x\ln x+2x+C$ |
| **5** | Bài 9 | a) $x\tan x+\ln\|\cos x\|+C$; b) $-x\cot x+\ln\|\sin x\|+C$; c) $(2x+1)\tan x+2\ln\|\cos x\|+C$; d) $\frac{x}{2}\tan 2x+\frac{1}{4}\ln\|\cos 2x\|+C$ |
| **5** | Bài 10 | a) $-\frac{x}{4}\cos 2x+\frac{1}{8}\sin 2x+C$; b) $\frac{x^2}{4}+\frac{x}{4}\sin 2x+\frac{1}{8}\cos 2x+C$; c) $\frac{x^2}{4}-\frac{x}{4}\sin 2x-\frac{1}{8}\cos 2x+C$; d) $x\tan x+\ln\|\cos x\|-\frac{x^2}{2}+C$ |
| **6** | Bài 11 | a) $\frac{1}{2}e^x(\sin x-\cos x)+C$; b) $\frac{1}{2}e^x(\sin x+\cos x)+C$; c) $\frac{1}{5}e^{2x}(2\sin x-\cos x)+C$; d) $\frac{1}{5}e^{-x}(2\sin 2x-\cos 2x)+C$ |
| **6** | Bài 12 | a) $2(\sqrt{x}-1)e^{\sqrt{x}}+C$; b) $2\sqrt{x}\sin\sqrt{x}+2\cos\sqrt{x}+C$; c) $\frac{1}{2}(x^2-1)e^{x^2}+C$; d) $\ln x\cdot\ln(\ln x)-\ln x+C$ |
| **7** | Bài 13 | a) $(x-4)e^x+C$; b) $(2x-\frac{1}{2})e^{2x}+C$; c) $(2x+3)\sin x+2\cos x+C$; d) $(x^3-3x^2+6x-6)e^x+C$ |
| **7** | Bài 14 | a) $(x^3+x^2)e^x+C$; b) $G(x)=(x^2+x+1)e^x+1$ |
| **8** | Bài 15 | a) $F(x)=(2x-1)e^x+6$; b) $F(x)=\frac{x^2}{2}\ln x-\frac{x^2}{4}+\frac{9}{4}$ |
| **8** | Bài 16 | a) $s(t)=80-40(t+2)e^{-0,5t}$, $s(4)\approx 47{,}5\text{ m}$; b) $Q(t)=10(t+1)\ln(t+1)-10t$, $Q(3)\approx 25{,}45\text{ mg}$ |
