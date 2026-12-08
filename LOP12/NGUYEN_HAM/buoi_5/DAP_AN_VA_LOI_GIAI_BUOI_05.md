# ĐÁP ÁN & LỜI GIẢI CHI TIẾT
## PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 5: NGUYÊN HÀM TỪNG PHẦN CƠ BẢN
*(Chuyên đề: Phương pháp Nguyên hàm từng phần, Kỹ thuật Múa cột & Ứng dụng)*

---

## 📄 TRANG 1: CÔNG THỨC NGUYÊN HÀM TỪNG PHẦN & ĐA THỨC $\times$ HÀM MŨ

### Bài 1 (4,0 điểm). Dạng $x \cdot e^{ax+b}$ cơ bản
* **a)** $\displaystyle\int x e^x \, dx$:
  - Đặt $\begin{cases} u = x \\ dv = e^x \, dx \end{cases} \implies \begin{cases} du = dx \\ v = e^x \end{cases}$.
  - $I = x e^x - \displaystyle\int e^x \, dx = x e^x - e^x + C = \mathbf{(x - 1)e^x + C}$.
* **b)** $\displaystyle\int x e^{2x} \, dx$:
  - Đặt $\begin{cases} u = x \\ dv = e^{2x} \, dx \end{cases} \implies \begin{cases} du = dx \\ v = \frac{1}{2}e^{2x} \end{cases}$.
  - $I = \dfrac{x}{2}e^{2x} - \dfrac{1}{2}\displaystyle\int e^{2x} \, dx = \dfrac{x}{2}e^{2x} - \dfrac{1}{4}e^{2x} + C = \mathbf{\dfrac{2x - 1}{4}e^{2x} + C}$.
* **c)** $\displaystyle\int x e^{-x} \, dx$:
  - Đặt $\begin{cases} u = x \\ dv = e^{-x} \, dx \end{cases} \implies \begin{cases} du = dx \\ v = -e^{-x} \end{cases}$.
  - $I = -x e^{-x} + \displaystyle\int e^{-x} \, dx = -x e^{-x} - e^{-x} + C = \mathbf{-(x + 1)e^{-x} + C}$.
* **d)** $\displaystyle\int x e^{3x + 1} \, dx$:
  - Đặt $\begin{cases} u = x \\ dv = e^{3x + 1} \, dx \end{cases} \implies \begin{cases} du = dx \\ v = \frac{1}{3}e^{3x + 1} \end{cases}$.
  - $I = \dfrac{x}{3}e^{3x + 1} - \dfrac{1}{3}\displaystyle\int e^{3x + 1} \, dx = \dfrac{x}{3}e^{3x + 1} - \dfrac{1}{9}e^{3x + 1} + C = \mathbf{\dfrac{3x - 1}{9}e^{3x + 1} + C}$.

---

### Bài 2 (4,0 điểm). Đa thức bậc nhất $(ax+b)e^{cx+d}$
* **a)** $\displaystyle\int (x + 2)e^x \, dx$:
  - Đặt $u = x + 2 \implies du = dx$; $dv = e^x dx \implies v = e^x$.
  - $I = (x + 2)e^x - \displaystyle\int e^x \, dx = (x + 2)e^x - e^x + C = \mathbf{(x + 1)e^x + C}$.
* **b)** $\displaystyle\int (2x - 1)e^x \, dx$:
  - Đặt $u = 2x - 1 \implies du = 2\,dx$; $dv = e^x dx \implies v = e^x$.
  - $I = (2x - 1)e^x - 2\displaystyle\int e^x \, dx = (2x - 1)e^x - 2e^x + C = \mathbf{(2x - 3)e^x + C}$.
* **c)** $\displaystyle\int (2x + 3)e^{2x} \, dx$:
  - Đặt $u = 2x + 3 \implies du = 2\,dx$; $dv = e^{2x}dx \implies v = \dfrac{1}{2}e^{2x}$.
  - $I = \dfrac{2x + 3}{2}e^{2x} - \displaystyle\int e^{2x} \, dx = \dfrac{2x + 3}{2}e^{2x} - \dfrac{1}{2}e^{2x} + C = \mathbf{(x + 1)e^{2x} + C}$.
* **d)** $\displaystyle\int (3x - 2)e^{-x} \, dx$:
  - Đặt $u = 3x - 2 \implies du = 3\,dx$; $dv = e^{-x}dx \implies v = -e^{-x}$.
  - $I = -(3x - 2)e^{-x} + 3\displaystyle\int e^{-x} \, dx = -(3x - 2)e^{-x} - 3e^{-x} + C = \mathbf{-(3x + 1)e^{-x} + C}$.

---

## 📄 TRANG 2: ĐA THỨC BẬC NHẤT $\times$ LƯỢNG GIÁC ($\sin, \cos$)

### Bài 3 (4,0 điểm). Tích $x$ với $\sin, \cos$ cơ bản
* **a)** $\displaystyle\int x \sin x \, dx$:
  - Đặt $u = x \implies du = dx$; $dv = \sin x \, dx \implies v = -\cos x$.
  - $I = -x\cos x + \displaystyle\int \cos x \, dx = \mathbf{-x\cos x + \sin x + C}$.
* **b)** $\displaystyle\int x \cos x \, dx$:
  - Đặt $u = x \implies du = dx$; $dv = \cos x \, dx \implies v = \sin x$.
  - $I = x\sin x - \displaystyle\int \sin x \, dx = \mathbf{x\sin x + \cos x + C}$.
* **c)** $\displaystyle\int x \sin 2x \, dx$:
  - Đặt $u = x \implies du = dx$; $dv = \sin 2x \, dx \implies v = -\dfrac{1}{2}\cos 2x$.
  - $I = -\dfrac{x}{2}\cos 2x + \dfrac{1}{2}\displaystyle\int \cos 2x \, dx = \mathbf{-\dfrac{x}{2}\cos 2x + \dfrac{1}{4}\sin 2x + C}$.
* **d)** $\displaystyle\int x \cos 3x \, dx$:
  - Đặt $u = x \implies du = dx$; $dv = \cos 3x \, dx \implies v = \dfrac{1}{3}\sin 3x$.
  - $I = \dfrac{x}{3}\sin 3x - \dfrac{1}{3}\displaystyle\int \sin 3x \, dx = \mathbf{\dfrac{x}{3}\sin 3x + \dfrac{1}{9}\cos 3x + C}$.

---

### Bài 4 (4,0 điểm). Đa thức bậc nhất nhân lượng giác góc $ax+b$
* **a)** $\displaystyle\int (x + 1)\sin x \, dx$:
  - Đặt $u = x + 1 \implies du = dx$; $dv = \sin x \, dx \implies v = -\cos x$.
  - $I = -(x + 1)\cos x + \displaystyle\int \cos x \, dx = \mathbf{-(x + 1)\cos x + \sin x + C}$.
* **b)** $\displaystyle\int (2x - 1)\cos x \, dx$:
  - Đặt $u = 2x - 1 \implies du = 2\,dx$; $dv = \cos x \, dx \implies v = \sin x$.
  - $I = (2x - 1)\sin x - 2\displaystyle\int \sin x \, dx = \mathbf{(2x - 1)\sin x + 2\cos x + C}$.
* **c)** $\displaystyle\int (2x + 1)\sin 2x \, dx$:
  - Đặt $u = 2x + 1 \implies du = 2\,dx$; $dv = \sin 2x \, dx \implies v = -\dfrac{1}{2}\cos 2x$.
  - $I = -\dfrac{2x + 1}{2}\cos 2x + \displaystyle\int \cos 2x \, dx = \mathbf{-\dfrac{2x + 1}{2}\cos 2x + \dfrac{1}{2}\sin 2x + C}$.
* **d)** $\displaystyle\int (x - 1)\cos(2x + 1) \, dx$:
  - Đặt $u = x - 1 \implies du = dx$; $dv = \cos(2x + 1) \, dx \implies v = \dfrac{1}{2}\sin(2x + 1)$.
  - $I = \dfrac{x - 1}{2}\sin(2x + 1) - \dfrac{1}{2}\displaystyle\int \sin(2x + 1) \, dx = \mathbf{\dfrac{x - 1}{2}\sin(2x + 1) + \dfrac{1}{4}\cos(2x + 1) + C}$.

---

## 📄 TRANG 3: HÀM SỐ LOGARIT ($\ln x$ VÀ $\ln(ax+b)$)

### Bài 5 (4,0 điểm). Nguyên hàm chứa $\ln x$ cơ bản
* **a)** $\displaystyle\int \ln x \, dx$:
  - Đặt $u = \ln x \implies du = \dfrac{1}{x}dx$; $dv = dx \implies v = x$.
  - $I = x\ln x - \displaystyle\int 1 \, dx = \mathbf{x\ln x - x + C}$.
* **b)** $\displaystyle\int x \ln x \, dx$:
  - Đặt $u = \ln x \implies du = \dfrac{1}{x}dx$; $dv = x\,dx \implies v = \dfrac{x^2}{2}$.
  - $I = \dfrac{x^2}{2}\ln x - \displaystyle\int \dfrac{x}{2} \, dx = \mathbf{\dfrac{x^2}{2}\ln x - \dfrac{x^2}{4} + C}$.
* **c)** $\displaystyle\int x^2 \ln x \, dx$:
  - Đặt $u = \ln x \implies du = \dfrac{1}{x}dx$; $dv = x^2 \, dx \implies v = \dfrac{x^3}{3}$.
  - $I = \dfrac{x^3}{3}\ln x - \displaystyle\int \dfrac{x^2}{3} \, dx = \mathbf{\dfrac{x^3}{3}\ln x - \dfrac{x^3}{9} + C}$.
* **d)** $\displaystyle\int (2x + 1)\ln x \, dx$:
  - Đặt $u = \ln x \implies du = \dfrac{1}{x}dx$; $dv = (2x + 1)dx \implies v = x^2 + x$.
  - $I = (x^2 + x)\ln x - \displaystyle\int (x + 1) \, dx = \mathbf{(x^2 + x)\ln x - \dfrac{x^2}{2} - x + C}$.

---

### Bài 6 (4,0 điểm). Nguyên hàm chứa $\ln(ax+b)$ và mẫu lũy thừa
* **a)** $\displaystyle\int \ln(x + 1) \, dx$:
  - Đặt $u = \ln(x + 1) \implies du = \dfrac{dx}{x + 1}$; $dv = dx \implies$ chọn $v = x + 1$.
  - $I = (x + 1)\ln(x + 1) - \displaystyle\int 1 \, dx = \mathbf{(x + 1)\ln(x + 1) - x + C}$.
* **b)** $\displaystyle\int \ln(2x + 3) \, dx$:
  - Đặt $u = \ln(2x + 3) \implies du = \dfrac{2\,dx}{2x + 3}$; $dv = dx \implies$ chọn $v = x + \dfrac{3}{2} = \dfrac{2x + 3}{2}$.
  - $I = \dfrac{2x + 3}{2}\ln(2x + 3) - \displaystyle\int 1 \, dx = \mathbf{\dfrac{2x + 3}{2}\ln(2x + 3) - x + C}$.
* **c)** $\displaystyle\int \frac{\ln x}{x^2} \, dx$:
  - Đặt $u = \ln x \implies du = \dfrac{1}{x}dx$; $dv = \dfrac{dx}{x^2} \implies v = -\dfrac{1}{x}$.
  - $I = -\dfrac{\ln x}{x} + \displaystyle\int \dfrac{dx}{x^2} = -\dfrac{\ln x}{x} - \dfrac{1}{x} + C = \mathbf{-\dfrac{\ln x + 1}{x} + C}$.
* **d)** $\displaystyle\int x \ln(x + 1) \, dx$:
  - Đặt $u = \ln(x + 1) \implies du = \dfrac{dx}{x + 1}$; $dv = x\,dx \implies$ chọn $v = \dfrac{x^2 - 1}{2}$.
  - $I = \dfrac{x^2 - 1}{2}\ln(x + 1) - \displaystyle\int \dfrac{x - 1}{2} \, dx = \mathbf{\dfrac{x^2 - 1}{2}\ln(x + 1) - \dfrac{x^2}{4} + \dfrac{x}{2} + C}$.

---

## 📄 TRANG 4: TỪNG PHẦN BẬC HAI & KỸ THUẬT "MÚA CỘT"

### Bài 7 (4,0 điểm). Đa thức bậc hai nhân hàm số mũ
* **a)** $\displaystyle\int x^2 e^x \, dx$:
  - Múa cột: $u: x^2 \to 2x \to 2 \to 0$; $dv: e^x \to e^x \to e^x \to e^x$.
  - $I = x^2 e^x - 2x e^x + 2e^x + C = \mathbf{(x^2 - 2x + 2)e^x + C}$.
* **b)** $\displaystyle\int x^2 e^{-x} \, dx$:
  - Múa cột: $u: x^2 \to 2x \to 2 \to 0$; $dv: e^{-x} \to -e^{-x} \to e^{-x} \to -e^{-x}$.
  - $I = -x^2 e^{-x} - 2x e^{-x} - 2e^{-x} + C = \mathbf{-(x^2 + 2x + 2)e^{-x} + C}$.
* **c)** $\displaystyle\int (x^2 + 2x)e^x \, dx$:
  - Múa cột: $u: x^2 + 2x \to 2x + 2 \to 2 \to 0$; $dv: e^x \to e^x \to e^x \to e^x$.
  - $I = [(x^2 + 2x) - (2x + 2) + 2]e^x + C = \mathbf{x^2 e^x + C}$.
* **d)** $\displaystyle\int (x^2 - 1)e^{2x} \, dx$:
  - Múa cột: $u: x^2 - 1 \to 2x \to 2 \to 0$; $dv: e^{2x} \to \frac{1}{2}e^{2x} \to \frac{1}{4}e^{2x} \to \frac{1}{8}e^{2x}$.
  - $I = \left(\dfrac{x^2 - 1}{2} - \dfrac{2x}{4} + \dfrac{2}{8}\right)e^{2x} + C = \mathbf{\dfrac{2x^2 - 2x - 1}{4}e^{2x} + C}$.

---

### Bài 8 (4,0 điểm). Đa thức bậc hai nhân lượng giác & $\ln^2 x$
* **a)** $\displaystyle\int x^2 \sin x \, dx$:
  - Múa cột: $u: x^2 \to 2x \to 2 \to 0$; $dv: \sin x \to -\cos x \to -\sin x \to \cos x$.
  - $I = -x^2\cos x + 2x\sin x + 2\cos x + C = \mathbf{(-x^2 + 2)\cos x + 2x\sin x + C}$.
* **b)** $\displaystyle\int x^2 \cos x \, dx$:
  - Múa cột: $u: x^2 \to 2x \to 2 \to 0$; $dv: \cos x \to \sin x \to -\cos x \to -\sin x$.
  - $I = x^2\sin x + 2x\cos x - 2\sin x + C = \mathbf{(x^2 - 2)\sin x + 2x\cos x + C}$.
* **c)** $\displaystyle\int (x^2 + 1)\sin x \, dx$:
  - Múa cột: $u: x^2 + 1 \to 2x \to 2 \to 0$; $dv: \sin x \to -\cos x \to -\sin x \to \cos x$.
  - $I = -(x^2 + 1)\cos x + 2x\sin x + 2\cos x + C = \mathbf{(-x^2 + 1)\cos x + 2x\sin x + C}$.
* **d)** $\displaystyle\int \ln^2 x \, dx$:
  - Đặt $u = \ln^2 x \implies du = \dfrac{2\ln x}{x}dx$; $dv = dx \implies v = x$.
  - $I = x\ln^2 x - 2\displaystyle\int \ln x \, dx = x\ln^2 x - 2(x\ln x - x) + C = \mathbf{x\ln^2 x - 2x\ln x + 2x + C}$.

---

## 📄 TRANG 5: LƯỢNG GIÁC ĐẶC BIỆT & HẠ BẬC KẾT HỢP

### Bài 9 (4,0 điểm). Dạng $\dfrac{P(x)}{\cos^2(ax)}$ và $\dfrac{P(x)}{\sin^2(ax)}$
* **a)** $\displaystyle\int \frac{x}{\cos^2 x} \, dx$:
  - Đặt $u = x \implies du = dx$; $dv = \dfrac{dx}{\cos^2 x} \implies v = \tan x$.
  - $I = x\tan x - \displaystyle\int \tan x \, dx = \mathbf{x\tan x + \ln|\cos x| + C}$.
* **b)** $\displaystyle\int \frac{x}{\sin^2 x} \, dx$:
  - Đặt $u = x \implies du = dx$; $dv = \dfrac{dx}{\sin^2 x} \implies v = -\cot x$.
  - $I = -x\cot x + \displaystyle\int \cot x \, dx = \mathbf{-x\cot x + \ln|\sin x| + C}$.
* **c)** $\displaystyle\int \frac{2x + 1}{\cos^2 x} \, dx$:
  - Đặt $u = 2x + 1 \implies du = 2\,dx$; $dv = \dfrac{dx}{\cos^2 x} \implies v = \tan x$.
  - $I = (2x + 1)\tan x - 2\displaystyle\int \tan x \, dx = \mathbf{(2x + 1)\tan x + 2\ln|\cos x| + C}$.
* **d)** $\displaystyle\int \frac{x}{\cos^2 2x} \, dx$:
  - Đặt $u = x \implies du = dx$; $dv = \dfrac{dx}{\cos^2 2x} \implies v = \dfrac{1}{2}\tan 2x$.
  - $I = \dfrac{x}{2}\tan 2x - \dfrac{1}{2}\displaystyle\int \tan 2x \, dx = \mathbf{\dfrac{x}{2}\tan 2x + \dfrac{1}{4}\ln|\cos 2x| + C}$.

---

### Bài 10 (4,0 điểm). Biến đổi lượng giác kết hợp từng phần
* **a)** $\displaystyle\int x \sin x \cos x \, dx = \dfrac{1}{2}\int x\sin 2x \, dx$:
  - Dùng kết quả Bài 3c: $I = \dfrac{1}{2}\left(-\dfrac{x}{2}\cos 2x + \dfrac{1}{4}\sin 2x\right) + C = \mathbf{-\dfrac{x}{4}\cos 2x + \dfrac{1}{8}\sin 2x + C}$.
* **b)** $\displaystyle\int x \cos^2 x \, dx = \dfrac{1}{2}\int x(1 + \cos 2x)\,dx = \dfrac{1}{2}\int x\,dx + \dfrac{1}{2}\int x\cos 2x\,dx$:
  - Tính $\displaystyle\int x\cos 2x\,dx = \dfrac{x}{2}\sin 2x + \dfrac{1}{4}\cos 2x$.
  - Suy ra $I = \mathbf{\dfrac{x^2}{4} + \dfrac{x}{4}\sin 2x + \dfrac{1}{8}\cos 2x + C}$.
* **c)** $\displaystyle\int x \sin^2 x \, dx = \dfrac{1}{2}\int x(1 - \cos 2x)\,dx$:
  - Tương tự câu b: $I = \mathbf{\dfrac{x^2}{4} - \dfrac{x}{4}\sin 2x - \dfrac{1}{8}\cos 2x + C}$.
* **d)** $\displaystyle\int x \tan^2 x \, dx = \int x\left(\dfrac{1}{\cos^2 x} - 1\right)dx = \int \dfrac{x}{\cos^2 x}dx - \int x\,dx$:
  - Dùng kết quả Bài 9a: $I = \mathbf{x\tan x + \ln|\cos x| - \dfrac{x^2}{2} + C}$.

---

## 📄 TRANG 6: TỪNG PHẦN XOAY VÒNG & KẾT HỢP ĐỔI BIẾN NHẸ

### Bài 11 (4,0 điểm). Nguyên hàm từng phần xoay vòng
* **a)** $I = \displaystyle\int e^x \sin x \, dx$:
  - Lần 1 ($u = \sin x, dv = e^x dx$): $I = e^x\sin x - \displaystyle\int e^x\cos x \, dx$.
  - Lần 2 ($u = \cos x, dv = e^x dx$): $I = e^x\sin x - \left(e^x\cos x + \displaystyle\int e^x\sin x \, dx\right) = e^x(\sin x - \cos x) - I$.
  - $\implies 2I = e^x(\sin x - \cos x) \implies I = \mathbf{\dfrac{1}{2}e^x(\sin x - \cos x) + C}$.
* **b)** $I = \displaystyle\int e^x \cos x \, dx$:
  - Lần 1 ($u = \cos x, dv = e^x dx$): $I = e^x\cos x + \displaystyle\int e^x\sin x \, dx$.
  - Lần 2 ($u = \sin x, dv = e^x dx$): $I = e^x\cos x + e^x\sin x - I \implies 2I = e^x(\sin x + \cos x)$.
  - $\implies I = \mathbf{\dfrac{1}{2}e^x(\sin x + \cos x) + C}$.
* **c)** $I = \displaystyle\int e^{2x} \sin x \, dx$:
  - Lần 1 ($u = \sin x, dv = e^{2x}dx$): $I = \dfrac{1}{2}e^{2x}\sin x - \dfrac{1}{2}\displaystyle\int e^{2x}\cos x \, dx$.
  - Lần 2 ($u = \cos x, dv = e^{2x}dx$): $I = \dfrac{1}{2}e^{2x}\sin x - \dfrac{1}{2}\left(\dfrac{1}{2}e^{2x}\cos x + \dfrac{1}{2}I\right) = \dfrac{1}{4}e^{2x}(2\sin x - \cos x) - \dfrac{1}{4}I$.
  - $\implies \dfrac{5}{4}I = \dfrac{1}{4}e^{2x}(2\sin x - \cos x) \implies I = \mathbf{\dfrac{1}{5}e^{2x}(2\sin x - \cos x) + C}$.
* **d)** $I = \displaystyle\int e^{-x} \cos 2x \, dx$:
  - Lần 1 ($u = \cos 2x, dv = e^{-x}dx$): $I = -e^{-x}\cos 2x - 2\displaystyle\int e^{-x}\sin 2x \, dx$.
  - Lần 2 ($u = \sin 2x, dv = e^{-x}dx$): $I = -e^{-x}\cos 2x - 2\left(-e^{-x}\sin 2x + 2I\right) = e^{-x}(2\sin 2x - \cos 2x) - 4I$.
  - $\implies 5I = e^{-x}(2\sin 2x - \cos 2x) \implies I = \mathbf{\dfrac{1}{5}e^{-x}(2\sin 2x - \cos 2x) + C}$.

---

### Bài 12 (4,0 điểm). Kết hợp đổi biến nhẹ và từng phần
* **a)** $\displaystyle\int e^{\sqrt{x}} \, dx$:
  - Đặt $t = \sqrt{x} \implies t^2 = x \implies dx = 2t\,dt$.
  - $I = 2\displaystyle\int t e^t \, dt = 2(t - 1)e^t + C = \mathbf{2(\sqrt{x} - 1)e^{\sqrt{x}} + C}$.
* **b)** $\displaystyle\int \cos\sqrt{x} \, dx$:
  - Đặt $t = \sqrt{x} \implies dx = 2t\,dt$.
  - $I = 2\displaystyle\int t\cos t \, dt = 2(t\sin t + \cos t) + C = \mathbf{2\sqrt{x}\sin\sqrt{x} + 2\cos\sqrt{x} + C}$.
* **c)** $\displaystyle\int x^3 e^{x^2} \, dx = \int x^2 e^{x^2} \cdot x\,dx$:
  - Đặt $t = x^2 \implies x\,dx = \dfrac{1}{2}dt$.
  - $I = \dfrac{1}{2}\displaystyle\int t e^t \, dt = \dfrac{1}{2}(t - 1)e^t + C = \mathbf{\dfrac{1}{2}(x^2 - 1)e^{x^2} + C}$.
* **d)** $\displaystyle\int \frac{\ln(\ln x)}{x} \, dx$:
  - Đặt $t = \ln x \implies dt = \dfrac{dx}{x}$.
  - $I = \displaystyle\int \ln t \, dt = t\ln t - t + C = \mathbf{\ln x \cdot \ln(\ln x) - \ln x + C}$.

---

## 📄 TRANG 7: MÚA CỘT SIÊU TỐC & BÀI TOÁN HÀM ẨN (8+)

### Bài 13 (4,0 điểm). Tính nhanh bằng bảng múa cột
* **a)** $\displaystyle\int (x - 3)e^x \, dx = [(x - 3) - 1]e^x + C = \mathbf{(x - 4)e^x + C}$.
* **b)** $\displaystyle\int (4x + 1)e^{2x} \, dx = \left(\dfrac{4x + 1}{2} - \dfrac{4}{4}\right)e^{2x} + C = \mathbf{\left(2x - \dfrac{1}{2}\right)e^{2x} + C}$.
* **c)** $\displaystyle\int (2x + 3)\cos x \, dx = \mathbf{(2x + 3)\sin x + 2\cos x + C}$.
* **d)** $\displaystyle\int x^3 e^x \, dx$:
  - Đạo hàm liên tiếp: $x^3 \to 3x^2 \to 6x \to 6 \to 0$; đan dấu $+, -, +, -$.
  - Kết quả: $\mathbf{(x^3 - 3x^2 + 6x - 6)e^x + C}$.

---

### Bài 14 (4,0 điểm). Bài toán hàm ẩn ứng dụng nguyên hàm từng phần
* **a) (2,0 điểm):**
  - Vì $F(x) = x^2 e^x$ là một nguyên hàm của $f(x)$ nên $f(x) = F'(x) = (x^2 + 2x)e^x$. *(0,5đ)*
  - Xét $I = \displaystyle\int x f'(x) \, dx$. Đặt $\begin{cases} u = x \\ dv = f'(x)dx \end{cases} \implies \begin{cases} du = dx \\ v = f(x) \end{cases}$. *(0,5đ)*
  - Áp dụng công thức từng phần:
    $$I = x f(x) - \int f(x) \, dx = x f(x) - F(x) + C \quad (0,5\text{đ})$$
  - Thay $f(x)$ và $F(x)$ vào:
    $$I = x(x^2 + 2x)e^x - x^2 e^x + C = \mathbf{(x^3 + x^2)e^x + C} \quad (0,5\text{đ})$$
* **b) (2,0 điểm):**
  - Vì $F(x) = x e^x$ là một nguyên hàm của $f(x)$ nên $f(x) = F'(x) = (x + 1)e^x$. *(0,5đ)*
  - Xét $\displaystyle\int g(x)\,dx = \int (x + 1)f'(x)\,dx$. Đặt $u = x + 1 \implies du = dx$; $dv = f'(x)dx \implies v = f(x)$. *(0,5đ)*
  - Áp dụng từng phần:
    $$\int g(x)\,dx = (x + 1)f(x) - \int f(x)\,dx = (x + 1)f(x) - F(x) + C = (x + 1)^2 e^x - x e^x + C = (x^2 + x + 1)e^x + C \quad (0,5\text{đ})$$
  - Vì $G(0) = 2 \implies (0 + 0 + 1)e^0 + C = 2 \implies C = 1$.
  - Vậy $\mathbf{G(x) = (x^2 + x + 1)e^x + 1}$. *(0,5đ)*

---

## 📄 TRANG 8: TÌM HẰNG SỐ $C$ & TOÁN THỰC TẾ LIÊN MÔN

### Bài 15 (4,0 điểm). Tìm nguyên hàm $F(x)$ thỏa mãn điều kiện ban đầu
* **a) (2,0 điểm):**
  - Tính họ nguyên hàm $F(x) = \displaystyle\int (2x + 1)e^x \, dx$:
    Đặt $u = 2x + 1 \implies du = 2\,dx$; $dv = e^x dx \implies v = e^x$.
    $F(x) = (2x + 1)e^x - 2\displaystyle\int e^x \, dx = (2x - 1)e^x + C$. *(1,25đ)*
  - Thay $F(0) = 5 \implies (-1)e^0 + C = 5 \implies C = 6$.
  - Vậy $\mathbf{F(x) = (2x - 1)e^x + 6}$. *(0,75đ)*
* **b) (2,0 điểm):**
  - Tính họ nguyên hàm $F(x) = \displaystyle\int x\ln x \, dx = \dfrac{x^2}{2}\ln x - \dfrac{x^2}{4} + C$ (từ Bài 5b). *(1,25đ)*
  - Đồ thị đi qua $M(1; 2) \implies F(1) = 2 \implies \dfrac{1}{2}\ln 1 - \dfrac{1}{4} + C = 2 \implies C = \dfrac{9}{4}$.
  - Vậy $\mathbf{F(x) = \dfrac{x^2}{2}\ln x - \dfrac{x^2}{4} + \dfrac{9}{4}}$. *(0,75đ)*

---

### Bài 16 (4,0 điểm). Bài toán thực tế liên môn (Vật lý & Y học)
* **a) (2,0 điểm) [Vật lý -- Chuyển động chịu lực cản tắt dần]:**
  - *1)* Quãng đường $s(t) = \displaystyle\int v(t) \, dt = \int 20t e^{-0,5t} \, dt$.
    - Đặt $u = 20t \implies du = 20\,dt$; $dv = e^{-0,5t}dt \implies v = -2e^{-0,5t}$.
    - $s(t) = -40t e^{-0,5t} + \displaystyle\int 40 e^{-0,5t} \, dt = -40t e^{-0,5t} - 80e^{-0,5t} + C = -40(t + 2)e^{-0,5t} + C$. *(1,0đ)*
    - Tại $t = 0$, $s(0) = 0 \implies -80 + C = 0 \implies C = 80$.
    - Vậy phương trình quãng đường: $\mathbf{s(t) = 80 - 40(t + 2)e^{-0,5t}}$ (m). *(0,5đ)*
  - *2)* Quãng đường xe đi được sau $4$ giây đầu tiên:
    $$s(4) = 80 - 40(4 + 2)e^{-2} = 80 - 240e^{-2} \approx 80 - 32,48 = 47,52 \approx \mathbf{47,5\text{ m}} \quad (0,5\text{đ})$$
* **b) (2,0 điểm) [Y học -- Tốc độ hấp thu dược chất]:**
  - *1)* Tổng lượng dược chất hấp thu $Q(t) = \displaystyle\int 10\ln(t + 1) \, dt$.
    - Đặt $u = \ln(t + 1) \implies du = \dfrac{dt}{t + 1}$; $dv = 10\,dt \implies$ chọn $v = 10(t + 1)$.
    - $Q(t) = 10(t + 1)\ln(t + 1) - \displaystyle\int 10 \, dt = 10(t + 1)\ln(t + 1) - 10t + C$. *(1,0đ)*
    - Tại $t = 0$, $Q(0) = 0 \implies 10(1)\ln 1 - 0 + C = 0 \implies C = 0$.
    - Vậy $\mathbf{Q(t) = 10(t + 1)\ln(t + 1) - 10t}$ (mg). *(0,5đ)*
  - *2)* Tổng lượng dược chất hấp thu sau $3$ giờ:
    $$Q(3) = 10(3 + 1)\ln(3 + 1) - 10 \cdot 3 = 40\ln 4 - 30 \approx \mathbf{25,45\text{ mg}} \quad (0,5\text{đ})$$
