# ĐÁP ÁN & LỜI GIẢI CHI TIẾT
## PHIẾU HỌC TẬP TOÁN 12 -- BUỔI 4: ÔN TẬP PHƯƠNG PHÁP ĐỔI BIẾN SỐ
*(Chuyên đề: Rèn luyện thành thạo phương pháp đổi biến số & Kỹ thuật vi phân nhẩm)*

---

## 📄 TRANG 1: PHƯƠNG PHÁP ĐỔI BIẾN SỐ -- ĐA THỨC VÀ PHÂN THỨC HỮU TỈ

### Bài 1 (4,0 điểm). Đa thức lũy thừa bậc cao
* **a)** $\displaystyle\int 4x(2x^2 - 1)^5 \, dx$:
  - Đặt $t = 2x^2 - 1 \implies dt = 4x\,dx$.
  - Nguyên hàm theo $t$: $\displaystyle\int t^5 \, dt = \frac{t^6}{6} + C$.
  - Trả về biến $x$: $\mathbf{\dfrac{(2x^2 - 1)^6}{6} + C}$.
* **b)** $\displaystyle\int 3x^2(1 - x^3)^6 \, dx$:
  - Đặt $t = 1 - x^3 \implies dt = -3x^2 \, dx \implies 3x^2 \, dx = -dt$.
  - Nguyên hàm: $\displaystyle-\int t^6 \, dt = -\frac{t^7}{7} + C = \mathbf{-\dfrac{(1 - x^3)^7}{7} + C}$.
* **c)** $\displaystyle\int x(3x^2 + 2)^4 \, dx$:
  - Đặt $t = 3x^2 + 2 \implies dt = 6x\,dx \implies x\,dx = \dfrac{1}{6}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{6}\int t^4 \, dt = \frac{1}{6} \cdot \frac{t^5}{5} + C = \mathbf{\dfrac{(3x^2 + 2)^5}{30} + C}$.
* **d)** $\displaystyle\int x^3(2x^4 - 3)^5 \, dx$:
  - Đặt $t = 2x^4 - 3 \implies dt = 8x^3 \, dx \implies x^3 \, dx = \dfrac{1}{8}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{8}\int t^5 \, dt = \frac{1}{8} \cdot \frac{t^6}{6} + C = \mathbf{\dfrac{(2x^4 - 3)^6}{48} + C}$.

---

### Bài 2 (4,0 điểm). Phân thức hữu tỉ mẫu lũy thừa
* **a)** $\displaystyle\int \frac{2x}{(x^2 + 3)^3} \, dx$:
  - Đặt $t = x^2 + 3 \implies dt = 2x\,dx$.
  - Nguyên hàm: $\displaystyle\int t^{-3} \, dt = \frac{t^{-2}}{-2} + C = \mathbf{-\dfrac{1}{2(x^2 + 3)^2} + C}$.
* **b)** $\displaystyle\int \frac{x}{(3x^2 + 1)^2} \, dx$:
  - Đặt $t = 3x^2 + 1 \implies dt = 6x\,dx \implies x\,dx = \dfrac{1}{6}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{6}\int t^{-2} \, dt = \frac{1}{6}\left(-\frac{1}{t}\right) + C = \mathbf{-\dfrac{1}{6(3x^2 + 1)} + C}$.
* **c)** $\displaystyle\int \frac{3x^2}{(2x^3 - 5)^4} \, dx$:
  - Đặt $t = 2x^3 - 5 \implies dt = 6x^2 \, dx \implies 3x^2 \, dx = \dfrac{1}{2}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{2}\int t^{-4} \, dt = \frac{1}{2} \cdot \frac{t^{-3}}{-3} + C = \mathbf{-\dfrac{1}{6(2x^3 - 5)^3} + C}$.
* **d)** $\displaystyle\int \frac{x + 2}{(x^2 + 4x + 1)^3} \, dx$:
  - Đặt $t = x^2 + 4x + 1 \implies dt = (2x + 4)dx = 2(x + 2)dx \implies (x + 2)dx = \dfrac{1}{2}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{2}\int t^{-3} \, dt = \frac{1}{2} \cdot \frac{t^{-2}}{-2} + C = \mathbf{-\dfrac{1}{4(x^2 + 4x + 1)^2} + C}$.

---

## 📄 TRANG 2: ĐỔI BIẾN CĂN THỨC & RÚT THỪA SỐ LŨY THỪA

### Bài 3 (4,0 điểm). Căn thức bậc hai cơ bản
* **a)** $\displaystyle\int 2x\sqrt{x^2 + 3} \, dx$:
  - Đặt $t = \sqrt{x^2 + 3} \implies t^2 = x^2 + 3 \implies 2t\,dt = 2x\,dx$.
  - Nguyên hàm: $\displaystyle\int t \cdot 2t\,dt = 2\int t^2 \, dt = \frac{2}{3}t^3 + C = \mathbf{\dfrac{2}{3}(x^2 + 3)\sqrt{x^2 + 3} + C}$.
* **b)** $\displaystyle\int x\sqrt{5 - 2x^2} \, dx$:
  - Đặt $t = \sqrt{5 - 2x^2} \implies t^2 = 5 - 2x^2 \implies 2t\,dt = -4x\,dx \implies x\,dx = -\dfrac{1}{2}t\,dt$.
  - Nguyên hàm: $\displaystyle\int t\left(-\frac{1}{2}t\,dt\right) = -\frac{1}{2}\int t^2 \, dt = -\frac{t^3}{6} + C = \mathbf{-\dfrac{1}{6}(5 - 2x^2)\sqrt{5 - 2x^2} + C}$.
* **c)** $\displaystyle\int \frac{x}{\sqrt{x^2 + 9}} \, dx$:
  - Đặt $t = \sqrt{x^2 + 9} \implies t^2 = x^2 + 9 \implies t\,dt = x\,dx$.
  - Nguyên hàm: $\displaystyle\int \frac{t\,dt}{t} = \int 1\,dt = t + C = \mathbf{\sqrt{x^2 + 9} + C}$.
* **d)** $\displaystyle\int \frac{x}{\sqrt{4 - x^2}} \, dx$:
  - Đặt $t = \sqrt{4 - x^2} \implies t^2 = 4 - x^2 \implies 2t\,dt = -2x\,dx \implies x\,dx = -t\,dt$.
  - Nguyên hàm: $\displaystyle\int \frac{-t\,dt}{t} = -t + C = \mathbf{-\sqrt{4 - x^2} + C}$.

---

### Bài 4 (4,0 điểm). Căn thức bậc cao & rút thừa số
* **a)** $\displaystyle\int x^3\sqrt{x^2 + 4} \, dx = \int x^2\sqrt{x^2 + 4} \cdot x\,dx$:
  - Đặt $t = \sqrt{x^2 + 4} \implies t^2 = x^2 + 4 \implies x^2 = t^2 - 4$ và $t\,dt = x\,dx$.
  - Nguyên hàm: $\displaystyle\int (t^2 - 4)t \cdot t\,dt = \int (t^4 - 4t^2)dt = \frac{t^5}{5} - \frac{4t^3}{3} + C = \mathbf{\dfrac{1}{15}(3x^2 - 8)(x^2 + 4)\sqrt{x^2 + 4} + C}$.
* **b)** $\displaystyle\int x^3(x^2 + 1)^4 \, dx = \int x^2(x^2 + 1)^4 \cdot x\,dx$:
  - Đặt $t = x^2 + 1 \implies x^2 = t - 1$ và $x\,dx = \dfrac{1}{2}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{2}\int (t - 1)t^4 dt = \frac{1}{2}\int (t^5 - t^4)dt = \mathbf{\dfrac{(x^2 + 1)^6}{12} - \dfrac{(x^2 + 1)^5}{10} + C = \dfrac{(5x^2 - 1)(x^2 + 1)^5}{60} + C}$.
* **c)** $\displaystyle\int x^2\sqrt[3]{2x^3 + 1} \, dx$:
  - Đặt $t = \sqrt[3]{2x^3 + 1} \implies t^3 = 2x^3 + 1 \implies 3t^2 dt = 6x^2 dx \implies x^2 dx = \dfrac{1}{2}t^2 dt$.
  - Nguyên hàm: $\displaystyle\int t \cdot \frac{1}{2}t^2 dt = \frac{1}{2}\int t^3 dt = \frac{t^4}{8} + C = \mathbf{\dfrac{1}{8}(2x^3 + 1)\sqrt[3]{2x^3 + 1} + C}$.
* **d)** $\displaystyle\int \frac{x^3}{\sqrt{x^2 + 1}} \, dx = \int \frac{x^2 \cdot x\,dx}{\sqrt{x^2 + 1}}$:
  - Đặt $t = \sqrt{x^2 + 1} \implies t^2 = x^2 + 1 \implies x^2 = t^2 - 1$ và $t\,dt = x\,dx$.
  - Nguyên hàm: $\displaystyle\int \frac{(t^2 - 1)t\,dt}{t} = \int (t^2 - 1)dt = \frac{t^3}{3} - t + C = \mathbf{\dfrac{1}{3}(x^2 - 2)\sqrt{x^2 + 1} + C}$.

---

## 📄 TRANG 3: ĐỔI BIẾN HÀM SỐ MŨ ($e^x$ VÀ $a^x$)

### Bài 5 (4,0 điểm). Hàm mũ trực diện & phân thức
* **a)** $\displaystyle\int e^x (2e^x + 1)^4 \, dx$:
  - Đặt $t = 2e^x + 1 \implies dt = 2e^x dx \implies e^x dx = \dfrac{1}{2}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{2}\int t^4 dt = \frac{t^5}{10} + C = \mathbf{\dfrac{(2e^x + 1)^5}{10} + C}$.
* **b)** $\displaystyle\int \frac{e^x}{e^x + 5} \, dx$:
  - Đặt $t = e^x + 5 \implies dt = e^x dx$.
  - Nguyên hàm: $\displaystyle\int \frac{1}{t}dt = \ln|t| + C = \mathbf{\ln(e^x + 5) + C}$ *(do $e^x + 5 > 0$)*.
* **c)** $\displaystyle\int \frac{e^x}{(2e^x + 3)^2} \, dx$:
  - Đặt $t = 2e^x + 3 \implies dt = 2e^x dx \implies e^x dx = \dfrac{1}{2}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{2}\int t^{-2}dt = -\frac{1}{2t} + C = \mathbf{-\dfrac{1}{2(2e^x + 3)} + C}$.
* **d)** $\displaystyle\int \frac{e^x}{1 - 3e^x} \, dx$:
  - Đặt $t = 1 - 3e^x \implies dt = -3e^x dx \implies e^x dx = -\dfrac{1}{3}dt$.
  - Nguyên hàm: $\displaystyle-\frac{1}{3}\int \frac{1}{t}dt = \mathbf{-\dfrac{1}{3}\ln|1 - 3e^x| + C}$.

---

### Bài 6 (4,0 điểm). Hàm mũ chứa căn thức & mũ nâng cao
* **a)** $\displaystyle\int e^x \sqrt{2e^x + 1} \, dx$:
  - Đặt $t = \sqrt{2e^x + 1} \implies t^2 = 2e^x + 1 \implies 2t\,dt = 2e^x dx \implies e^x dx = t\,dt$.
  - Nguyên hàm: $\displaystyle\int t \cdot t\,dt = \frac{t^3}{3} + C = \mathbf{\dfrac{1}{3}(2e^x + 1)\sqrt{2e^x + 1} + C}$.
* **b)** $\displaystyle\int \frac{e^x}{\sqrt{e^x + 4}} \, dx$:
  - Đặt $t = \sqrt{e^x + 4} \implies t^2 = e^x + 4 \implies 2t\,dt = e^x dx$.
  - Nguyên hàm: $\displaystyle\int \frac{2t\,dt}{t} = 2t + C = \mathbf{2\sqrt{e^x + 4} + C}$.
* **c)** $\displaystyle\int x e^{1 - x^2} \, dx$:
  - Đặt $t = 1 - x^2 \implies dt = -2x\,dx \implies x\,dx = -\dfrac{1}{2}dt$.
  - Nguyên hàm: $\displaystyle-\frac{1}{2}\int e^t dt = -\frac{1}{2}e^t + C = \mathbf{-\dfrac{1}{2}e^{1 - x^2} + C}$.
* **d)** $\displaystyle\int \frac{e^{2x}}{e^x + 2} \, dx = \int \frac{e^x \cdot e^x dx}{e^x + 2}$:
  - Đặt $t = e^x + 2 \implies e^x = t - 2$ và $e^x dx = dt$.
  - Nguyên hàm: $\displaystyle\int \frac{t - 2}{t}dt = \int \left(1 - \frac{2}{t}\right)dt = t - 2\ln|t| + C = \mathbf{e^x - 2\ln(e^x + 2) + C}$.

---

## 📄 TRANG 4: ĐỔI BIẾN HÀM SỐ LOGARIT ($\ln x$)

### Bài 7 (4,0 điểm). Chứa $\ln x$ và $\dfrac{1}{x}$ cơ bản
* **a)** $\displaystyle\int \frac{\ln^2 x}{x} \, dx$:
  - Đặt $t = \ln x \implies dt = \dfrac{dx}{x}$.
  - Nguyên hàm: $\displaystyle\int t^2 dt = \frac{t^3}{3} + C = \mathbf{\dfrac{\ln^3 x}{3} + C}$.
* **b)** $\displaystyle\int \frac{2\ln x - 1}{x} \, dx$:
  - Đặt $t = \ln x \implies dt = \dfrac{dx}{x}$.
  - Nguyên hàm: $\displaystyle\int (2t - 1)dt = t^2 - t + C = \mathbf{\ln^2 x - \ln x + C}$.
* **c)** $\displaystyle\int \frac{1}{x(\ln x + 2)} \, dx$:
  - Đặt $t = \ln x + 2 \implies dt = \dfrac{dx}{x}$.
  - Nguyên hàm: $\displaystyle\int \frac{1}{t}dt = \ln|t| + C = \mathbf{\ln|\ln x + 2| + C}$.
* **d)** $\displaystyle\int \frac{(\ln x)^4 + 3}{x} \, dx$:
  - Đặt $t = \ln x \implies dt = \dfrac{dx}{x}$.
  - Nguyên hàm: $\displaystyle\int (t^4 + 3)dt = \frac{t^5}{5} + 3t + C = \mathbf{\dfrac{\ln^5 x}{5} + 3\ln x + C}$.

---

### Bài 8 (4,0 điểm). Mẫu lũy thừa và căn thức chứa $\ln x$
* **a)** $\displaystyle\int \frac{1}{x(\ln x + 3)^2} \, dx$:
  - Đặt $t = \ln x + 3 \implies dt = \dfrac{dx}{x}$.
  - Nguyên hàm: $\displaystyle\int t^{-2}dt = -\frac{1}{t} + C = \mathbf{-\dfrac{1}{\ln x + 3} + C}$.
* **b)** $\displaystyle\int \frac{\sqrt{2\ln x + 1}}{x} \, dx$:
  - Đặt $t = \sqrt{2\ln x + 1} \implies t^2 = 2\ln x + 1 \implies 2t\,dt = \dfrac{2}{x}dx \implies \dfrac{dx}{x} = t\,dt$.
  - Nguyên hàm: $\displaystyle\int t \cdot t\,dt = \frac{t^3}{3} + C = \mathbf{\dfrac{1}{3}(2\ln x + 1)\sqrt{2\ln x + 1} + C}$.
* **c)** $\displaystyle\int \frac{1}{x\sqrt{\ln x + 4}} \, dx$:
  - Đặt $t = \sqrt{\ln x + 4} \implies t^2 = \ln x + 4 \implies 2t\,dt = \dfrac{dx}{x}$.
  - Nguyên hàm: $\displaystyle\int \frac{2t\,dt}{t} = 2t + C = \mathbf{2\sqrt{\ln x + 4} + C}$.
* **d)** $\displaystyle\int \frac{\ln x}{x(2\ln^2 x + 1)} \, dx$:
  - Đặt $t = 2\ln^2 x + 1 \implies dt = 4\ln x \cdot \dfrac{dx}{x} \implies \dfrac{\ln x}{x}dx = \dfrac{1}{4}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{4}\int \frac{1}{t}dt = \mathbf{\dfrac{1}{4}\ln(2\ln^2 x + 1) + C}$.

---

## 📄 TRANG 5: ĐỔI BIẾN HÀM LƯỢNG GIÁC ($\sin x$ VÀ $\cos x$ BẬC LẺ)

### Bài 9 (4,0 điểm). Lượng giác tích lũy thừa bậc lẻ
* **a)** $\displaystyle\int \sin x \cos^5 x \, dx$:
  - Đặt $t = \cos x \implies dt = -\sin x dx \implies \sin x dx = -dt$.
  - Nguyên hàm: $\displaystyle-\int t^5 dt = -\frac{t^6}{6} + C = \mathbf{-\dfrac{\cos^6 x}{6} + C}$.
* **b)** $\displaystyle\int \cos x \sin^4 x \, dx$:
  - Đặt $t = \sin x \implies dt = \cos x dx$.
  - Nguyên hàm: $\displaystyle\int t^4 dt = \frac{t^5}{5} + C = \mathbf{\dfrac{\sin^5 x}{5} + C}$.
* **c)** $\displaystyle\int \cos^3 x \sin^2 x \, dx = \int (1 - \sin^2 x)\sin^2 x \cos x \, dx$:
  - Đặt $t = \sin x \implies dt = \cos x dx$.
  - Nguyên hàm: $\displaystyle\int (1 - t^2)t^2 dt = \int (t^2 - t^4)dt = \frac{t^3}{3} - \frac{t^5}{5} + C = \mathbf{\dfrac{\sin^3 x}{3} - \dfrac{\sin^5 x}{5} + C}$.
* **d)** $\displaystyle\int \sin^3 x \, dx = \int (1 - \cos^2 x)\sin x \, dx$:
  - Đặt $t = \cos x \implies dt = -\sin x dx \implies \sin x dx = -dt$.
  - Nguyên hàm: $\displaystyle-\int (1 - t^2)dt = \int (t^2 - 1)dt = \frac{t^3}{3} - t + C = \mathbf{\dfrac{\cos^3 x}{3} - \cos x + C}$.

---

### Bài 10 (4,0 điểm). Phân thức lượng giác và căn thức
* **a)** $\displaystyle\int \frac{\cos x}{2\sin x + 3} \, dx$:
  - Đặt $t = 2\sin x + 3 \implies dt = 2\cos x dx \implies \cos x dx = \dfrac{1}{2}dt$.
  - Nguyên hàm: $\displaystyle\frac{1}{2}\int \frac{1}{t}dt = \mathbf{\dfrac{1}{2}\ln(2\sin x + 3) + C}$.
* **b)** $\displaystyle\int \frac{\sin x}{(\cos x + 2)^2} \, dx$:
  - Đặt $t = \cos x + 2 \implies dt = -\sin x dx \implies \sin x dx = -dt$.
  - Nguyên hàm: $\displaystyle-\int t^{-2}dt = \frac{1}{t} + C = \mathbf{\dfrac{1}{\cos x + 2} + C}$.
* **c)** $\displaystyle\int \cos x \sqrt{\sin x + 1} \, dx$:
  - Đặt $t = \sqrt{\sin x + 1} \implies t^2 = \sin x + 1 \implies 2t\,dt = \cos x dx$.
  - Nguyên hàm: $\displaystyle\int t \cdot 2t\,dt = \frac{2}{3}t^3 + C = \mathbf{\dfrac{2}{3}(\sin x + 1)\sqrt{\sin x + 1} + C}$.
* **d)** $\displaystyle\int \frac{\sin x}{\sqrt{2\cos x + 3}} \, dx$:
  - Đặt $t = \sqrt{2\cos x + 3} \implies t^2 = 2\cos x + 3 \implies 2t\,dt = -2\sin x dx \implies \sin x dx = -t\,dt$.
  - Nguyên hàm: $\displaystyle\int \frac{-t\,dt}{t} = -t + C = \mathbf{-\sqrt{2\cos x + 3} + C}$.

---

## 📄 TRANG 6: ĐỔI BIẾN LƯỢNG GIÁC $\tan x, \cot x$ & KỸ THUẬT PHỤ

### Bài 11 (4,0 điểm). Nguyên hàm chứa $\tan x, \cot x$
* **a)** $\displaystyle\int \frac{\tan^2 x + 1}{\tan x + 1} \, dx$:
  - Nhận xét: $(\tan x + 1)' = 1 + \tan^2 x$.
  - Đặt $t = \tan x + 1 \implies dt = (\tan^2 x + 1)dx$.
  - Nguyên hàm: $\displaystyle\int \frac{1}{t}dt = \mathbf{\ln|\tan x + 1| + C}$.
* **b)** $\displaystyle\int \frac{1}{\sin^2 x (\cot x + 2)} \, dx$:
  - Đặt $t = \cot x + 2 \implies dt = -\dfrac{1}{\sin^2 x}dx \implies \dfrac{dx}{\sin^2 x} = -dt$.
  - Nguyên hàm: $\displaystyle-\int \frac{1}{t}dt = \mathbf{-\ln|\cot x + 2| + C}$.
* **c)** $\displaystyle\int \frac{2\tan x + 3}{\cos^2 x} \, dx$:
  - Đặt $t = \tan x \implies dt = \dfrac{dx}{\cos^2 x}$.
  - Nguyên hàm: $\displaystyle\int (2t + 3)dt = t^2 + 3t + C = \mathbf{\tan^2 x + 3\tan x + C}$.
* **d)** $\displaystyle\int \frac{\sqrt{\cot x}}{\sin^2 x} \, dx$:
  - Đặt $t = \sqrt{\cot x} \implies t^2 = \cot x \implies 2t\,dt = -\dfrac{dx}{\sin^2 x} \implies \dfrac{dx}{\sin^2 x} = -2t\,dt$.
  - Nguyên hàm: $\displaystyle\int t(-2t\,dt) = -\frac{2}{3}t^3 + C = \mathbf{-\dfrac{2}{3}\cot x \sqrt{\cot x} + C}$.

---

### Bài 12 (4,0 điểm). Lượng giác nhân tử và nâng cao
* **a)** $\displaystyle\int \frac{e^{\cot x}}{\sin^2 x} \, dx$:
  - Đặt $t = \cot x \implies dt = -\dfrac{dx}{\sin^2 x} \implies \dfrac{dx}{\sin^2 x} = -dt$.
  - Nguyên hàm: $\displaystyle-\int e^t dt = -e^t + C = \mathbf{-e^{\cot x} + C}$.
* **b)** $\displaystyle\int \frac{\sin 2x}{2 + \sin^2 x} \, dx$:
  - Nhận xét: $(2 + \sin^2 x)' = 2\sin x \cos x = \sin 2x$.
  - Đặt $t = 2 + \sin^2 x \implies dt = \sin 2x dx$.
  - Nguyên hàm: $\displaystyle\int \frac{1}{t}dt = \mathbf{\ln(2 + \sin^2 x) + C}$.
* **c)** $\displaystyle\int \frac{\sin 2x}{(3 - \cos^2 x)^2} \, dx$:
  - Nhận xét: $(3 - \cos^2 x)' = -2\cos x(-\sin x) = \sin 2x$.
  - Đặt $t = 3 - \cos^2 x \implies dt = \sin 2x dx$.
  - Nguyên hàm: $\displaystyle\int t^{-2}dt = -\frac{1}{t} + C = \mathbf{-\dfrac{1}{3 - \cos^2 x} + C = -\dfrac{1}{2 + \sin^2 x} + C}$.
* **d)** $\displaystyle\int \frac{1}{\cos x} \, dx = \int \frac{\cos x \, dx}{\cos^2 x} = \int \frac{\cos x \, dx}{1 - \sin^2 x}$:
  - Đặt $t = \sin x \implies dt = \cos x dx$.
  - Nguyên hàm: $\displaystyle\int \frac{dt}{1 - t^2} = \frac{1}{2}\ln\left|\frac{1 + t}{1 - t}\right| + C = \mathbf{\frac{1}{2}\ln\left|\dfrac{1 + \sin x}{1 - \sin x}\right| + C = \ln\left|\tan\left(\frac{x}{2} + \frac{\pi}{4}\right)\right| + C}$.

---

## 📄 TRANG 7: KỸ THUẬT VI PHÂN SIÊU TỐC ($du$) & BÀI TOÁN HÀM ẨN

### Bài 13 (4,0 điểm). Điền kết quả trực tiếp bằng vi phân nhẩm
* **a)** $\displaystyle\int 6x(3x^2 + 2)^4 \, dx = \int (3x^2 + 2)^4 d(3x^2 + 2) = \mathbf{\dfrac{(3x^2 + 2)^5}{5} + C}$.
* **b)** $\displaystyle\int \frac{2x - 3}{x^2 - 3x + 5} \, dx = \int \frac{d(x^2 - 3x + 5)}{x^2 - 3x + 5} = \mathbf{\ln(x^2 - 3x + 5) + C}$.
* **c)** $\displaystyle\int \frac{2x}{\sqrt{x^2 + 7}} \, dx = \int \frac{d(x^2 + 7)}{\sqrt{x^2 + 7}} = \mathbf{2\sqrt{x^2 + 7} + C}$.
* **d)** $\displaystyle\int 4x^3 e^{x^4} \, dx = \int e^{x^4} d(x^4) = \mathbf{e^{x^4} + C}$.

---

### Bài 14 (4,0 điểm). Bài toán hàm ẩn mức vận dụng (8+)
* **a) (2,0 điểm)** Xác định $f(x)$ biết $f'(x) \cdot [f(x)]^2 = 6x^2$ và $f(0) = 2$:
  - Ta có: $[f(x)]^2 \cdot f'(x) = 6x^2$.
  - Lấy nguyên hàm hai vế theo $x$:
    $$\int [f(x)]^2 f'(x) \, dx = \int 6x^2 \, dx \iff \int [f(x)]^2 d(f(x)) = 2x^3 + C \iff \frac{[f(x)]^3}{3} = 2x^3 + C.$$
  - Thay điều kiện $x = 0, f(0) = 2$:
    $$\frac{2^3}{3} = 2(0)^3 + C \implies C = \frac{8}{3}.$$
  - Do đó: $\dfrac{[f(x)]^3}{3} = 2x^3 + \dfrac{8}{3} \iff [f(x)]^3 = 6x^3 + 8$.
  - Kết luận: $\mathbf{f(x) = \sqrt[3]{6x^3 + 8}}$.

* **b) (2,0 điểm)** Tìm GTNN của $f(x)$ biết $\dfrac{f'(x)}{f(x)} = 2x - 6$ và $f(2) = e^{-4}$:
  - Lấy nguyên hàm hai vế:
    $$\int \frac{f'(x)}{f(x)} \, dx = \int (2x - 6) \, dx \iff \ln|f(x)| = x^2 - 6x + C.$$
  - Vì $f(x) > 0$ nên $\ln(f(x)) = x^2 - 6x + C \iff f(x) = e^{x^2 - 6x + C}$.
  - Thay $x = 2, f(2) = e^{-4}$:
    $$e^{2^2 - 6(2) + C} = e^{-8 + C} = e^{-4} \iff -8 + C = -4 \implies C = 4.$$
  - Do đó: $f(x) = e^{x^2 - 6x + 4}$.
  - Xét số mũ: $g(x) = x^2 - 6x + 4 = (x - 3)^2 - 5 \ge -5$ với mọi $x \in \mathbb{R}$.
  - Vì hàm số mũ $y = e^u$ đồng biến trên $\mathbb{R}$ nên:
    $$\min_{\mathbb{R}} f(x) = e^{\min g(x)} = e^{-5} = \frac{1}{e^5}, \quad \text{đạt được khi } x = 3.$$
  - Kết luận: $\mathbf{\min_{\mathbb{R}} f(x) = \dfrac{1}{e^5}}$ tại $x = 3$.

---

## 📄 TRANG 8: TÌM HẰNG SỐ $C$ & TOÁN THỰC TẾ LIÊN MÔN

### Bài 15 (4,0 điểm). Tìm nguyên hàm thỏa mãn điều kiện điểm thuộc
* **a)** Tìm $F(x)$ của $f(x) = \dfrac{2x + 3}{\sqrt{x^2 + 3x + 5}}$ biết $F(1) = 8$:
  - Họ nguyên hàm:
    $$F(x) = \int \frac{2x + 3}{\sqrt{x^2 + 3x + 5}} \, dx = \int \frac{d(x^2 + 3x + 5)}{\sqrt{x^2 + 3x + 5}} = 2\sqrt{x^2 + 3x + 5} + C.$$
  - Thay $x = 1$: $F(1) = 2\sqrt{1^2 + 3(1) + 5} + C = 2\sqrt{9} + C = 6 + C = 8 \implies C = 2$.
  - Kết luận: $\mathbf{F(x) = 2\sqrt{x^2 + 3x + 5} + 2}$.
* **b)** Tìm $F(x)$ của $f(x) = \dfrac{e^x}{2e^x + 1}$ biết đồ thị đi qua $M\left(0; \frac{1}{2}\ln 3 + 2\right)$:
  - Họ nguyên hàm:
    $$F(x) = \int \frac{e^x}{2e^x + 1} \, dx = \frac{1}{2}\int \frac{d(2e^x + 1)}{2e^x + 1} = \frac{1}{2}\ln(2e^x + 1) + C.$$
  - Đồ thị đi qua điểm $M$:
    $$F(0) = \frac{1}{2}\ln(2e^0 + 1) + C = \frac{1}{2}\ln 3 + C = \frac{1}{2}\ln 3 + 2 \implies C = 2.$$
  - Kết luận: $\mathbf{F(x) = \frac{1}{2}\ln(2e^x + 1) + 2}$.

---

### Bài 16 (4,0 điểm). Bài toán thực tế liên môn Vật lý & Sinh thái học
* **a) (2,0 điểm) [Vật lý -- Chuyển động biến đổi phi tuyến]**
  - **1)** Phương trình quãng đường $s(t)$:
    $$s(t) = \int v(t) \, dt = \int t\sqrt{t^2 + 16} \, dt.$$
    Đặt $u = \sqrt{t^2 + 16} \implies u^2 = t^2 + 16 \implies u\,du = t\,dt$.
    $$s(t) = \int u^2 \, du = \frac{u^3}{3} + C = \frac{1}{3}(t^2 + 16)\sqrt{t^2 + 16} + C.$$
    Tại $t = 0$, $s(0) = 0 \implies \dfrac{1}{3}(16)\sqrt{16} + C = 0 \iff \dfrac{64}{3} + C = 0 \implies C = -\dfrac{64}{3}$.
    $$\mathbf{s(t) = \frac{1}{3}(t^2 + 16)\sqrt{t^2 + 16} - \frac{64}{3}\text{ (m)}}.$$
  - **2)** Quãng đường vật đi được sau 3 giây đầu:
    $$s(3) = \frac{1}{3}(3^2 + 16)\sqrt{3^2 + 16} - \frac{64}{3} = \frac{1}{3}(25)(5) - \frac{64}{3} = \frac{125 - 64}{3} = \mathbf{\frac{61}{3} \approx 20{,}33\text{ m}}.$$

* **b) (2,0 điểm) [Sinh thái học -- Quá trình phân hủy chất hữu cơ]**
  - **1)** Xác định hàm số tổng lượng chất hữu cơ đã phân hủy $A(t)$:
    $$A(t) = \int A'(t) \, dt = \int \frac{30t}{(t^2 + 4)^2} \, dt.$$
    Đặt $u = t^2 + 4 \implies du = 2t\,dt \implies 30t\,dt = 15\,du$.
    $$A(t) = 15\int u^{-2} \, du = -\frac{15}{u} + C_0 = -\frac{15}{t^2 + 4} + C_0.$$
    Ban đầu $t = 0$, $A(0) = 0 \implies -\dfrac{15}{4} + C_0 = 0 \implies C_0 = \dfrac{15}{4}$.
    $$\mathbf{A(t) = \frac{15}{4} - \frac{15}{t^2 + 4} = \frac{15t^2}{4(t^2 + 4)}\text{ (g/m}^3\text{)}}.$$
  - **2)** Lượng chất hữu cơ đã phân hủy sau 4 ngày:
    $$A(4) = \frac{15(4^2)}{4(4^2 + 4)} = \frac{15 \cdot 16}{4 \cdot 20} = \frac{240}{80} = \mathbf{3\text{ g/m}^3} \quad \text{(đúng } 3{,}00\text{ g/m}^3\text{)}.$$
