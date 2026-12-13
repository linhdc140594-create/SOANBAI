# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 09
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho nửa đường tròn $(O;R)$ đường kính $AB$. Tiếp tuyến tại điểm $M$ thuộc nửa đường tròn ($M$ khác $A, B$) cắt các tiếp tuyến tại $A$ và $B$ lần lượt tại các điểm $C, D$.
- **a)** Chứng minh rằng tứ giác $ACMO$ nội tiếp.
- **b)** Gọi $E$ là giao điểm của $OC$ và $AM$. Vẽ $MH$ vuông góc với $AB$ tại $H$. Gọi $I$ là giao điểm của $MH$ và $BC$. Chứng minh $E$ là trung điểm của $AM$ và $IE$ song song với $AB$.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,00 ĐIỂM)

### Hình vẽ (0,25 điểm)
- Vẽ đúng nửa đường tròn $(O;R)$ đường kính $AB$, các tiếp tuyến tại $A, B, M$ cắt nhau tại $C, D$, giao điểm $E = OC \cap AM$, đường cao $MH \perp AB$, giao điểm $I = MH \cap BC$ và điểm phụ $F = BM \cap AC$. **(0,25đ)**

---

### Câu a) Chứng minh tứ giác $ACMO$ nội tiếp (1,00 điểm)
1. Vì $CA$ là tiếp tuyến của $(O)$ tại $A$ nên $CA \perp OA \Rightarrow \widehat{CAO} = 90^\circ$. **(0,25đ)**
2. Vì $CM$ là tiếp tuyến của $(O)$ tại $M$ nên $CM \perp OM \Rightarrow \widehat{CMO} = 90^\circ$. **(0,25đ)**
3. Xét tứ giác $ACMO$ có $\widehat{CAO} + \widehat{CMO} = 90^\circ + 90^\circ = 180^\circ$. **(0,25đ)**
4. Vậy tứ giác $ACMO$ nội tiếp đường tròn (đường kính $OC$). **(0,25đ)**

---

### Câu b1) Chứng minh $E$ là trung điểm của $AM$ (0,50 điểm)
1. Ta có:
   - $CA = CM$ (tính chất hai tiếp tuyến cắt nhau tại $C$);
   - $OA = OM = R$ (bán kính đường tròn $(O;R)$).
   Suy ra hai điểm phân biệt $O$ và $C$ ($C \notin AB$ do $CA \perp OA$) cùng cách đều hai đầu mút $A$ và $M$, nên **$OC$ là đường trung trực của đoạn thẳng $AM$**. **(0,25đ)**
2. Do đó $OC \perp AM$ tại trung điểm của $AM$. Mà $E$ là giao điểm của $OC$ và $AM$ nên **$E$ là trung điểm của $AM$** (và $OC \perp AM$). **(0,25đ)**

---

### Câu b2) Chứng minh $IE \parallel AB$ (1,25 điểm)
1. Kéo dài tia $BM$ cắt tia tiếp tuyến $AC$ tại điểm $F$ *(giao điểm $F$ tồn tại vì $M \ne B$ nên $BM$ không song song với $AC$)*.
   Vì $M$ thuộc nửa đường tròn đường kính $AB$ nên $\widehat{AMB} = 90^\circ \Rightarrow BM \perp AM$ (hay $BF \perp AM$).
   Mà $OC \perp AM$ (theo ý b1), suy ra **$OC \parallel BF$**. **(0,25đ)**
2. Xét $\triangle ABF$ có $O$ là trung điểm của cạnh $AB$ và $OC \parallel BF$ ($C \in AF$), theo tính chất đường trung bình của tam giác suy ra $C$ là trung điểm của $AF$, tức là **$CA = CF$**. **(0,25đ)**
3. Vì $MH \perp AB$ và $AF \perp AB$ (tiếp tuyến tại $A$) nên **$MH \parallel AF$** (tức $IH \parallel CA$ và $IM \parallel CF$, với $I \in BC$, $H \in BA$, $M \in BF$).
   Áp dụng hệ quả định lí Ta-lét:
   - Trong $\triangle BCA$ có $IH \parallel CA \Rightarrow \dfrac{IH}{CA} = \dfrac{BI}{BC}$.
   - Trong $\triangle BCF$ có $IM \parallel CF \Rightarrow \dfrac{IM}{CF} = \dfrac{BI}{BC}$.
   Từ đó suy ra $\dfrac{IH}{CA} = \dfrac{IM}{CF}$. **(0,25đ)**
4. Kết hợp với $CA = CF$ (chứng minh trên), suy ra $IH = IM$. Vì $I$ thuộc đoạn $MH$ nên **$I$ là trung điểm của đoạn thẳng $MH$**. **(0,25đ)**
5. Xét $\triangle AMH$ (không suy biến do $M \ne A \Rightarrow H \ne A$) có:
   - $E$ là trung điểm của $AM$ (ý b1);
   - $I$ là trung điểm của $MH$ (chứng minh trên).
   Suy ra $IE$ là đường trung bình của $\triangle AMH$, do đó $IE \parallel AH$, tức là **$IE \parallel AB$** (đpcm). **(0,25đ)**
