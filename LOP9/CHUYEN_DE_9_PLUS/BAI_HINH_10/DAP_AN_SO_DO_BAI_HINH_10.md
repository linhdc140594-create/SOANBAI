# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 10
*(Đã kiểm chứng tọa độ, tối ưu số học bằng Python và phản biện chặt chẽ cực trị qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho đường tròn $(O;R)$ và đường thẳng $d$ không đi qua $O$ cắt $(O)$ tại hai điểm $A, B$. Trên tia đối của tia $BA$ lấy điểm $M$; qua $M$ kẻ hai tiếp tuyến $MC, MD$ với đường tròn $(O)$ ($C, D$ là các tiếp điểm). Gọi $H$ là trung điểm của $AB$.
- **a)** Chứng minh tứ giác $OMCH$ nội tiếp.
- **b)** $OM$ cắt $CD$ tại $K$. Đường thẳng qua $O$ vuông góc với $OM$, cắt tia $MC$ và $MD$ lần lượt tại $P$ và $Q$. Chứng minh $OK \cdot OM = R^2$ và tính độ dài $OM$ theo $R$ sao cho diện tích tam giác $MPQ$ nhỏ nhất.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,50 ĐIỂM)

### Hình vẽ (0,25 điểm)
- Vẽ đúng đường tròn $(O;R)$, cát tuyến $d$ không qua $O$ cắt $(O)$ tại $A, B$, trung điểm $H$, điểm $M$ thuộc tia đối của tia $BA$, hai tiếp tuyến $MC, MD$, giao điểm $K = OM \cap CD$, đường thẳng qua $O$ vuông góc $OM$ cắt tia $MC, MD$ tại $P, Q$. **(0,25đ)**

---

### Câu a) Chứng minh tứ giác $OMCH$ nội tiếp (1,00 điểm)
1. Vì $MC$ là tiếp tuyến của $(O)$ tại $C$ nên $OC \perp MC \Rightarrow \widehat{OCM} = 90^\circ$. **(0,25đ)**
2. Vì $H$ là trung điểm của dây cung $AB$ không đi qua tâm $O$ ($H \ne O$) nên $OH \perp AB$ (quan hệ đường kính và dây cung) $\Rightarrow \widehat{OHM} = 90^\circ$. **(0,25đ)**
3. Hai điểm $H$ và $C$ cùng nhìn đoạn thẳng $OM$ dưới một góc vuông $90^\circ$ nên $H, C$ cùng thuộc đường tròn đường kính $OM$. **(0,25đ)**
4. Vậy tứ giác $OMCH$ nội tiếp đường tròn đường kính $OM$. **(0,25đ)**

---

### Câu b1) Chứng minh $OK \cdot OM = R^2$ (0,75 điểm)
1. Ta có $MC = MD$ (tính chất hai tiếp tuyến cắt nhau tại $M$) và $OC = OD = R$, nên $OM$ là đường trung trực của đoạn thẳng $CD$.
   Suy ra $OM \perp CD$ tại $K \Rightarrow \widehat{OKC} = 90^\circ$. **(0,25đ)**
2. Xét $\triangle OKC$ và $\triangle OCM$ có:
   - $\widehat{OKC} = \widehat{OCM} = 90^\circ$;
   - $\widehat{COM}$ chung.
   Suy ra $\triangle OKC \backsim \triangle OCM$ (g-g). **(0,25đ)**
3. Từ tỉ số đồng dạng suy ra:
   $$\dfrac{OK}{OC} = \dfrac{OC}{OM} \implies OK \cdot OM = OC^2 = R^2 \quad \text{(đpcm)}.$$ **(0,25đ)**

---

### Câu b2) Tính độ dài $OM$ theo $R$ sao cho $S_{\triangle MPQ}$ nhỏ nhất (1,50 điểm)
1. Theo tính chất hai tiếp tuyến cắt nhau tại $M$, $MO$ là tia phân giác của $\widehat{CMD}$ (tức $\widehat{PMQ}$).
   Trong $\triangle MPQ$, $MO$ vừa là đường phân giác vừa là đường cao ($MO \perp PQ$ tại $O$), nên $\triangle MPQ$ cân tại $M$ và $O$ là trung điểm của $PQ$.
   Vì $MC$ là tiếp tuyến tại $C$ và $P \in$ tia $MC$ nên $OC \perp MP$ tại $C$. Do đó:
   $$S_{\triangle MPQ} = 2 S_{\triangle MOP} = 2 \cdot \dfrac{1}{2} OC \cdot MP = R \cdot MP.$$ **(0,25đ)**
2. Trong $\triangle MOP$ vuông tại $O$ có đường cao $OC \perp MP$, chân đường cao $C$ nằm giữa $M$ và $P$ nên:
   $$MP = MC + CP.$$ **(0,25đ)**
3. Xét hai tam giác vuông $\triangle MCO$ (vuông tại $C$) và $\triangle OCP$ (vuông tại $C$) có $\widehat{CMO} = \widehat{COP}$ (vì cùng phụ với $\widehat{COM}$).
   Suy ra $\triangle MCO \backsim \triangle OCP$ (g-g), dẫn đến:
   $$\dfrac{MC}{OC} = \dfrac{OC}{CP} \implies MC \cdot CP = OC^2 = R^2.$$ **(0,50đ)**
4. Với hai số dương $MC, CP$, áp dụng bất đẳng thức $(a + b)^2 \ge 4ab$ (tương đương $(a - b)^2 \ge 0$):
   $$MP^2 = (MC + CP)^2 \ge 4 \cdot MC \cdot CP = 4R^2 \implies MP \ge 2R.$$
   Suy ra:
   $$S_{\triangle MPQ} = R \cdot MP \ge 2R^2.$$ **(0,25đ)**
5. **Điều kiện dấu ``$=$'' và sự tồn tại điểm $M$:**
   - Dấu ``$=$'' xảy ra $\Longleftrightarrow MC = CP$. Kết hợp $MC \cdot CP = R^2$ suy ra $MC = CP = R$.
   - Áp dụng định lí Py-ta-go cho $\triangle MCO$ vuông tại $C$:
     $$OM = \sqrt{OC^2 + MC^2} = \sqrt{R^2 + R^2} = R\sqrt{2}.$$
   - *Kiểm tra sự tồn tại duy nhất:* Khi $M$ chạy trên tia đối của tia $BA$, ta có $OM^2 = OH^2 + HM^2$ với $HM$ tăng liên tục và nghiêm ngặt từ $HB$ đến $+\infty$, nên $OM$ nhận mọi giá trị trong $(R; +\infty)$ đúng một lần. Vì $R\sqrt{2} > R$, tồn tại duy nhất điểm $M$ thỏa mãn $OM = R\sqrt{2}$.
   - **Kết luận:** Diện tích $\triangle MPQ$ đạt giá trị nhỏ nhất bằng $2R^2$ khi **$OM = R\sqrt{2}$**. **(0,25đ)**
