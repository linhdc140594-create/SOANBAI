# ĐÁP ÁN & LỜI GIẢI CHI TIẾT CHUYÊN ĐỀ TOÁN 8 NÂNG CAO
## HẰNG ĐẲNG THỨC $a^3 + b^3 + c^3 - 3abc$ VÀ CÁC BÀI TOÁN ỨNG DỤNG
### Đơn vị biên soạn: Lớp Toán Thầy Lĩnh (loptoanthaylinh.vn)

---

## 📘 I. CHỨNG MINH HẰNG ĐẲNG THỨC CỐT LÕI & HỆ QUẢ

Với mọi số thực $a, b, c$, áp dụng hằng đẳng thức $A^3 + B^3 = (A + B)^3 - 3AB(A + B)$, ta có:
$$\begin{aligned}
a^3 + b^3 + c^3 - 3abc
&= \big[(a + b)^3 - 3ab(a + b)\big] + c^3 - 3abc \\
&= \big[(a + b)^3 + c^3\big] - 3ab(a + b + c) \\
&= (a + b + c)^3 - 3(a + b)c(a + b + c) - 3ab(a + b + c) \\
&= (a + b + c)\big[(a + b + c)^2 - 3ac - 3bc - 3ab\big] \\
&= (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).
\end{aligned}$$
Biến đổi tiếp nhân tử thứ hai:
$$a^2 + b^2 + c^2 - ab - bc - ca = \dfrac{1}{2}\big[(a - b)^2 + (b - c)^2 + (c - a)^2\big] \ge 0.$$
Suy ra hai hệ quả quan trọng:
1. **Chiều thuận:** Nếu $a + b + c = 0$ thì $a^3 + b^3 + c^3 = 3abc$.
2. **Chiều đảo:** Nếu $a^3 + b^3 + c^3 = 3abc$ thì $(a + b + c)\big[(a - b)^2 + (b - c)^2 + (c - a)^2\big] = 0$, suy ra **hoặc $a + b + c = 0$**, **hoặc $a = b = c$**.

---

## 📗 II. LỜI GIẢI CHI TIẾT DẠNG 1: PHÂN TÍCH ĐA THỨC THÀNH NHÂN TỬ

* **Bài 1:** $A = x^3 + y^3 + 1 - 3xy = x^3 + y^3 + 1^3 - 3 \cdot x \cdot y \cdot 1$
  $$= (x + y + 1)(x^2 + y^2 + 1 - xy - x - y).$$

* **Bài 2:** $B = 8x^3 + y^3 - 27 + 18xy = (2x)^3 + y^3 + (-3)^3 - 3 \cdot (2x) \cdot y \cdot (-3)$
  $$= (2x + y - 3)(4x^2 + y^2 + 9 - 2xy + 6x + 3y).$$

* **Bài 3:** $C = (a + b - 2c)^3 + (b + c - 2a)^3 + (c + a - 2b)^3$.
  * Đặt $X = a + b - 2c,\; Y = b + c - 2a,\; Z = c + a - 2b$.
  * Ta có $X + Y + Z = (a + b - 2c) + (b + c - 2a) + (c + a - 2b) = 0$.
  * Áp dụng Hệ quả 1:
    $$C = 3XYZ = 3(a + b - 2c)(b + c - 2a)(c + a - 2b).$$

* **Bài 4:** $D = (x^2 - y^2)^3 + (y^2 - z^2)^3 + (z^2 - x^2)^3$.
  * Nhận thấy $(x^2 - y^2) + (y^2 - z^2) + (z^2 - x^2) = 0$.
  * Suy ra:
    $$D = 3(x^2 - y^2)(y^2 - z^2)(z^2 - x^2) = 3(x - y)(x + y)(y - z)(y + z)(z - x)(z + x).$$

---

## 📙 III. LỜI GIẢI CHI TIẾT DẠNG 2: TÍNH GIÁ TRỊ BIỂU THỨC

* **Ví dụ 2 (Bài mẫu trong ảnh):** Cho $x, y, z \ne 0$ và $x^3 + y^3 + z^3 = 3xyz$. Tính $A = \left(1 + \dfrac{x}{y}\right)\left(1 + \dfrac{y}{z}\right)\left(1 + \dfrac{z}{x}\right)$.
  * $A = \dfrac{(x + y)(y + z)(z + x)}{xyz}$.
  * Từ $x^3 + y^3 + z^3 = 3xyz \implies$ xảy ra 2 trường hợp:
    * **TH1:** $x + y + z = 0 \implies x + y = -z,\; y + z = -x,\; z + x = -y \implies A = \dfrac{(-z)(-x)(-y)}{xyz} = -1$.
    * **TH2:** $x = y = z \ne 0 \implies A = (1 + 1)(1 + 1)(1 + 1) = 8$.
  * **Kết luận:** $A = -1$ hoặc $A = 8$.

* **Bài 5:** Từ $a^3 + b^3 + c^3 = 3abc$ và $a + b + c \ne 0 \implies a = b = c \ne 0$.
  * Thay $b = c = a$ vào $M$:
    $$M = \dfrac{a^2 + a^2 + a^2}{(a + a + a)^2} = \dfrac{3a^2}{9a^2} = \dfrac{1}{3}.$$

* **Bài 6:** Với $x, y, z \ne 0$ và $x + y + z = 0$:
  * $(x + y + z)^2 = 0 \implies x^2 + y^2 + z^2 + 2(xy + yz + zx) = 0 \implies xy + yz + zx = -\dfrac{1}{2}(x^2 + y^2 + z^2)$.
    Vì $x, y, z \ne 0$ nên $x^2 + y^2 + z^2 > 0$, suy ra $N = \dfrac{xy + yz + zx}{x^2 + y^2 + z^2} = -\dfrac{1}{2}$.
  * Vì $x + y + z = 0 \implies x^3 + y^3 + z^3 = 3xyz \implies K = \dfrac{3xyz}{xyz} = 3$.

* **Bài 7:** Đặt $x = \dfrac{1}{a},\; y = \dfrac{1}{b},\; z = \dfrac{1}{c}$. Khi đó $x + y + z = 0 \implies x^3 + y^3 + z^3 = 3xyz$, tức là:
  $$\dfrac{1}{a^3} + \dfrac{1}{b^3} + \dfrac{1}{c^3} = \dfrac{3}{abc}.$$
  * Nhân cả hai vế với $abc$ (vì $a, b, c \ne 0$):
    $$P = \dfrac{bc}{a^2} + \dfrac{ca}{b^2} + \dfrac{ab}{c^2} = abc\left(\dfrac{1}{a^3} + \dfrac{1}{b^3} + \dfrac{1}{c^3}\right) = abc \cdot \dfrac{3}{abc} = 3.$$

* **Bài 8:** Từ $x^3 + y^3 + z^3 = 3xyz$ (với $x, y, z \ne 0$ và $x+y, y+z, z+x \ne 0$), xét 2 trường hợp:
  * **TH1:** $x + y + z = 0 \implies y + z = -x,\; z + x = -y,\; x + y = -z$.
    Khi đó $R = \dfrac{x}{-x} + \dfrac{y}{-y} + \dfrac{z}{-z} = (-1) + (-1) + (-1) = -3$.
  * **TH2:** $x = y = z \ne 0 \implies R = \dfrac{x}{2x} + \dfrac{x}{2x} + \dfrac{x}{2x} = \dfrac{1}{2} + \dfrac{1}{2} + \dfrac{1}{2} = \dfrac{3}{2}$.
  * **Kết luận:** $R = -3$ hoặc $R = \dfrac{3}{2}$.

---

## 📕 IV. LỜI GIẢI CHI TIẾT DẠNG 3: GIẢI PHƯƠNG TRÌNH BẬC 3

* **Bài 9:** $(x - 1)^3 + (x - 5)^3 + (6 - 2x)^3 = 0$.
  * Tổng ba cơ số: $(x - 1) + (x - 5) + (6 - 2x) = 0$.
  * PT $\iff 3(x - 1)(x - 5)(6 - 2x) = 0 \iff x \in \{1;\; 3;\; 5\}$.

* **Bài 10:** $(2x - 1)^3 + (x + 3)^3 = (3x + 2)^3 \iff (2x - 1)^3 + (x + 3)^3 + (-3x - 2)^3 = 0$.
  * Tổng ba cơ số bằng $0 \implies 3(2x - 1)(x + 3)(-3x - 2) = 0 \iff x \in \left\{-3;\; -\dfrac{2}{3};\; \dfrac{1}{2}\right\}$.

* **Bài 11:** $(x^2 - 3x)^3 + (2x - 2)^3 + (2 + x - x^2)^3 = 0$.
  * Tổng ba cơ số: $(x^2 - 3x) + (2x - 2) + (2 + x - x^2) = 0$.
  * PT $\iff 3(x^2 - 3x)(2x - 2)(2 + x - x^2) = 0$.
    * $x^2 - 3x = 0 \iff x(x - 3) = 0 \iff x \in \{0;\; 3\}$.
    * $2x - 2 = 0 \iff x = 1$.
    * $2 + x - x^2 = 0 \iff (2 - x)(1 + x) = 0 \iff x \in \{-1;\; 2\}$.
  * Tập nghiệm: $S = \{-1;\; 0;\; 1;\; 2;\; 3\}$.

* **Bài 12:** $(x - 3)^3 + (x - 5)^3 = (2x - 8)^3 \iff (x - 3)^3 + (x - 5)^3 + (8 - 2x)^3 = 0$.
  * Tổng ba cơ số bằng $0 \implies 3(x - 3)(x - 5)(8 - 2x) = 0 \iff x \in \{3;\; 4;\; 5\}$.

* **Bài 13:** $x^3 + 8 + (x - 2)^3 = 6x(x - 2) \iff x^3 + 2^3 + (x - 2)^3 = 3 \cdot x \cdot 2 \cdot (x - 2)$.
  * Áp dụng Hệ quả 2 ($a = x,\; b = 2,\; c = x - 2$):
    * **TH1:** $a + b + c = 0 \iff x + 2 + (x - 2) = 0 \iff 2x = 0 \iff x = 0$.
    * **TH2:** $a = b = c \iff x = 2 = x - 2$ (vô nghiệm vì $x \ne x - 2$).
  * Tập nghiệm: $S = \{0\}$.

* **Bài 14:** $(x + 1)^3 + (2x - 1)^3 + (5 - x)^3 = 3(x + 1)(2x - 1)(5 - x)$.
  * Áp dụng Hệ quả 2 ($a = x + 1,\; b = 2x - 1,\; c = 5 - x$):
    * **TH1:** $a + b + c = 0 \iff (x + 1) + (2x - 1) + (5 - x) = 0 \iff 2x + 5 = 0 \iff x = -\dfrac{5}{2}$.
    * **TH2:** $a = b = c \iff \begin{cases} x + 1 = 2x - 1 \\ x + 1 = 5 - x \end{cases} \iff \begin{cases} x = 2 \\ 2x = 4 \end{cases} \iff x = 2$.
  * Tập nghiệm: $S = \left\{-\dfrac{5}{2};\; 2\right\}$.

---

## 🏆 V. LỜI GIẢI CHI TIẾT DẠNG 4: CHỨNG MINH, SỐ HỌC & CỰC TRỊ (HSG 9+)

* **Bài 15 (Đẳng thức):**
  * Vì $a^3 + b^3 + c^3 = 3abc$ nên $(a + b + c) \cdot \dfrac{1}{2}\big[(a - b)^2 + (b - c)^2 + (c - a)^2\big] = 0$.
  * Do $a + b + c \ne 0$ nên $(a - b)^2 + (b - c)^2 + (c - a)^2 = 0 \iff a = b = c$.
  * Thay $b = c = a$ vào hai vế:
    * $\text{VT} = \left(\dfrac{a + a + a}{3}\right)^3 = a^3$.
    * $\text{VP} = \dfrac{a^3 + a^3 + a^3}{3} = a^3$.
  * Vậy $\text{VT} = \text{VP}$ (đpcm).

* **Bài 16 (Số học — Chia hết):**
  * Ta có hằng đẳng thức:
    $$a^3 + b^3 + c^3 = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) + 3abc.$$
  * Vì $a + b + c \vdots 6$ nên:
    1. Tích $(a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) \vdots 6$.
    2. Mặt khác $a + b + c$ là số chẵn nên trong ba số nguyên $a, b, c$ phải có ít nhất một số chẵn (nếu cả ba đều lẻ thì tổng ba số lẻ là số lẻ, vô lí).
       Suy ra $abc \vdots 2 \implies 3abc \vdots 6$.
  * Từ (1) và (2) suy ra $a^3 + b^3 + c^3$ chia hết cho $6$ (đpcm).

* **Bài 17 (Bất đẳng thức):**
  * Với $a, b, c > 0$, ta có $a + b + c > 0$ và $(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$.
  * Do đó:
    $$a^3 + b^3 + c^3 - 3abc = \dfrac{1}{2}(a + b + c)\big[(a - b)^2 + (b - c)^2 + (c - a)^2\big] \ge 0 \implies a^3 + b^3 + c^3 \ge 3abc.$$
    Dấu ``='' xảy ra $\iff a = b = c$.
  * Chia cả hai vế của bất đẳng thức trên cho $abc > 0$, ta được:
    $$\dfrac{a^3 + b^3 + c^3}{abc} \ge 3 \iff \dfrac{a^2}{bc} + \dfrac{b^2}{ca} + \dfrac{c^2}{ab} \ge 3 \quad \text{(đpcm)}.$$
    Dấu ``='' xảy ra $\iff a = b = c > 0$.

* **Bài 18 (Cực trị — Câu điểm 10 HSG):**
  * Với $x, y, z > 0$, áp dụng kết quả Bài 17:
    $$x^3 + y^3 + z^3 \ge 3xyz \qquad (1)$$
    (dấu ``='' xảy ra $\iff x = y = z$).
  * Suy ra:
    $$T = x^3 + y^3 + z^3 + \dfrac{3}{xyz} \ge 3xyz + \dfrac{3}{xyz} = 3\left(xyz + \dfrac{1}{xyz}\right).$$
  * Đặt $t = xyz > 0$. Ta có:
    $$t + \dfrac{1}{t} - 2 = \dfrac{t^2 - 2t + 1}{t} = \dfrac{(t - 1)^2}{t} \ge 0 \implies t + \dfrac{1}{t} \ge 2 \qquad (2)$$
    (dấu ``='' xảy ra $\iff t = 1 \iff xyz = 1$).
  * Do đó $T \ge 3 \cdot 2 = 6$.
  * Dấu ``='' xảy ra đồng thời ở $(1)$ và $(2)$ khi và chỉ khi:
    $$\begin{cases} x = y = z > 0 \\ xyz = 1 \end{cases} \iff x = y = z = 1.$$
  * **Kết luận:** Giá trị nhỏ nhất của $T$ là $6$, đạt được khi $x = y = z = 1$.
