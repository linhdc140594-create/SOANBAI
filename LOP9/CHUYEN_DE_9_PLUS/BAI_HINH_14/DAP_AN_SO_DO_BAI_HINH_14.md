# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 14
*(Đã kiểm chứng tọa độ, tối ưu số học bằng Python và phản biện chặt chẽ thứ tự đỉnh qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho đường tròn tâm $O$ đường kính $AB = 2R$, trên đoạn $OA$ lấy điểm $I$ ($I \ne A; I \ne O$). Vẽ tia $Ix \perp AB$ cắt $(O)$ tại $C$. Lấy điểm $E$ trên cung nhỏ $BC$ ($E \ne B; E \ne C$), $AE$ cắt $CI$ tại $F$, gọi $D$ là giao điểm của $BC$ với tiếp tuyến tại $A$ của $(O;R)$.
- **a)** Chứng minh rằng tứ giác $BEFI$ là tứ giác nội tiếp.
- **b)** Chứng minh rằng $AE \cdot AF = CB \cdot CD$. Biết rằng $AB = 2AC$, tia $Iy$ là tia đối của tia $Ix$ cắt đường tròn $(O)$ tại điểm $M$. Tìm giá trị lớn nhất của biểu thức $S = 2025 \cdot EB \cdot EC$.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,50 ĐIỂM)

### Câu a) Chứng minh tứ giác $BEFI$ nội tiếp (1,00 điểm)
1. Vì $E \in (O)$ đường kính $AB$ ($E \ne A, B$) nên $\widehat{AEB} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn).
   Do $F \in$ đoạn $AE$ nên $\widehat{BEF} = 90^\circ$. **(0,25đ)**
2. Vì tia $Ix \perp AB$ tại $I$ và $F \in CI$ nên $\widehat{BIF} = 90^\circ$. **(0,25đ)**
3. Xét tứ giác $BEFI$ có $\widehat{BEF} + \widehat{BIF} = 90^\circ + 90^\circ = 180^\circ$. **(0,25đ)**
4. Hai góc đối nhau của tứ giác $BEFI$ có tổng bằng $180^\circ$ nên tứ giác **$BEFI$ nội tiếp** đường tròn đường kính $BF$. **(0,25đ)**

---

### Câu b1) Chứng minh $AE \cdot AF = CB \cdot CD$ (1,00 điểm)
1. Xét $\triangle AIF$ và $\triangle AEB$ có $\widehat{AIF} = \widehat{AEB} = 90^\circ$ và $\widehat{EAB}$ chung, suy ra $\triangle AIF \backsim \triangle AEB$ (g-g) $\Rightarrow \dfrac{AI}{AE} = \dfrac{AF}{AB} \Rightarrow \mathbf{AE \cdot AF = AI \cdot AB}$. **(0,25đ)**
2. Vì $C \in (O)$ đường kính $AB$ nên $\widehat{ACB} = 90^\circ$. Xét $\triangle AIC$ và $\triangle ACB$ có $\widehat{AIC} = \widehat{ACB} = 90^\circ$ và $\widehat{CAB}$ chung, suy ra $\triangle AIC \backsim \triangle ACB$ (g-g) $\Rightarrow \dfrac{AI}{AC} = \dfrac{AC}{AB} \Rightarrow \mathbf{AC^2 = AI \cdot AB}$. **(0,25đ)**
3. Vì $AD$ là tiếp tuyến của $(O)$ tại $A$ nên $\widehat{DAB} = 90^\circ$. Xét $\triangle CAD$ và $\triangle CBA$ có:
   - $\widehat{ACD} = \widehat{BCA} = 90^\circ$;
   - $\widehat{CAD} = \widehat{CBA}$ (cùng phụ với $\widehat{CAB}$).
   Suy ra $\triangle CAD \backsim \triangle CBA$ (g-g) $\Rightarrow \dfrac{CA}{CB} = \dfrac{CD}{CA} \Rightarrow \mathbf{AC^2 = CB \cdot CD}$. **(0,25đ)**
4. Từ (1), (2), (3) suy ra **$AE \cdot AF = AI \cdot AB = AC^2 = CB \cdot CD$** (đpcm). **(0,25đ)**

---

### Câu b2) Tìm giá trị lớn nhất của $S = 2025 \cdot EB \cdot EC$ khi $AB = 2AC$ (1,50 điểm)
1. Ta có $AB = 2R$ và $AB = 2AC \Rightarrow AC = R = OA = OC \Rightarrow \triangle OAC$ đều $\Rightarrow \widehat{CAO} = 60^\circ$.
   Trong $\triangle ABC$ vuông tại $C$: $\widehat{ABC} = 90^\circ - 60^\circ = 30^\circ$. **(0,25đ)**
2. Vì đường kính $AB \perp CM$ tại $I$ nên $I$ là trung điểm $CM$, tức $AB$ là đường trung trực của $CM$.
   Suy ra $BM = BC$ và $\widehat{CBM} = 2\widehat{CBA} = 60^\circ \Rightarrow \mathbf{\triangle BCM}$ **đều** ($BC = CM = BM = R\sqrt{3}$). **(0,25đ)**
3. Trên đường tròn $(O)$, các điểm nằm theo thứ tự $B - E - C - A - M$. Do $E$ và $B$ cùng phía đối với dây $CM$ nên:
   $$\widehat{CEM} = \widehat{CBM} = 60^\circ \quad \text{(hai góc nội tiếp cùng chắn cung $CM$)}.$$
   Lấy điểm $J$ trên đoạn thẳng $EM$ sao cho $EJ = EC$ *(tồn tại vì trong $\triangle ECM$ có $\widehat{EMC} = \widehat{EBC} < \widehat{MBC} = 60^\circ < \widehat{ECM} \Rightarrow EC < EM$)*.
   Suy ra $\triangle ECJ$ cân tại $E$ có $\widehat{CEJ} = 60^\circ \Rightarrow \mathbf{\triangle ECJ}$ **đều** ($CJ = CE = EJ$ và $\widehat{ECJ} = 60^\circ$). **(0,25đ)**
4. Tia $CB$ nằm giữa hai tia $CE, CM$ và tia $CJ$ nằm giữa hai tia $CE, CM$, nên:
   $$\widehat{JCM} = \widehat{ECM} - \widehat{ECJ} = \widehat{ECM} - 60^\circ = \widehat{ECM} - \widehat{BCM} = \widehat{ECB}.$$ **(0,25đ)**
5. Xét $\triangle CJM$ và $\triangle CEB$ *(đúng thứ tự đỉnh $C \to C,\; J \to E,\; M \to B$)* có:
   - $CJ = CE$ ($\triangle ECJ$ đều);
   - $\widehat{JCM} = \widehat{ECB}$ (chứng minh trên);
   - $CM = CB$ ($\triangle BCM$ đều).
   Suy ra $\triangle CJM = \triangle CEB$ (c-g-c) $\Rightarrow JM = EB$.
   Do $J$ nằm giữa $E$ và $M$ nên:
   $$\mathbf{EB + EC = JM + EJ = EM}.$$ **(0,25đ)**
6. Áp dụng bất đẳng thức $xy \le \dfrac{(x + y)^2}{4}$ và tính chất dây cung $EM \le 2R$:
   $$EB \cdot EC \le \dfrac{(EB + EC)^2}{4} = \dfrac{EM^2}{4} \le \dfrac{(2R)^2}{4} = R^2 \implies S = 2025 \cdot EB \cdot EC \le 2025 R^2.$$
   Dấu ``$=$'' xảy ra $\Longleftrightarrow \begin{cases} EB = EC \\ EM = 2R \end{cases} \Longleftrightarrow E$ đối xứng với $M$ qua $O$, tức là **$E$ là điểm chính giữa cung nhỏ $BC$**.
   Vậy **$\max S = 2025 R^2$**, đạt được khi $E$ là điểm chính giữa cung nhỏ $BC$. **(0,25đ)**
