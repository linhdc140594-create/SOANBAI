# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 12
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ thứ tự $A\text{--}G\text{--}F\text{--}C$ qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho $\triangle ABC$ có ba góc nhọn nội tiếp đường tròn $(O;R)$. Các đường cao $AD, BF, CE$ của $\triangle ABC$ cắt nhau tại $H$.
- **a)** Chứng minh tứ giác $BEHD$ nội tiếp một đường tròn.
- **b)** Kéo dài $AD$ cắt đường tròn $(O)$ tại điểm thứ hai $K$. Kéo dài $KE$ cắt đường tròn $(O)$ tại điểm thứ hai $I$. Kẻ $OM \perp BC$ tại $M$. Gọi $P$ là tâm đường tròn ngoại tiếp $\triangle AEF$. Gọi $N$ là giao điểm của $CI$ và $EF$. Chứng minh $CE^2 = CN \cdot CI$ và ba điểm $M, N, P$ thẳng hàng.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,50 ĐIỂM)

### Câu a) Chứng minh tứ giác $BEHD$ nội tiếp (1,00 điểm)
1. Vì $CE$ là đường cao của $\triangle ABC$ nên $CE \perp AB \Rightarrow \widehat{BEH} = 90^\circ$. **(0,25đ)**
2. Vì $AD$ là đường cao của $\triangle ABC$ nên $AD \perp BC \Rightarrow \widehat{BDH} = 90^\circ$. **(0,25đ)**
3. Xét tứ giác $BEHD$ có $\widehat{BEH} + \widehat{BDH} = 90^\circ + 90^\circ = 180^\circ$. **(0,25đ)**
4. Hai góc đối nhau có tổng bằng $180^\circ$ nên tứ giác **$BEHD$ nội tiếp** đường tròn đường kính $BH$. **(0,25đ)**

---

### Câu b1) Chứng minh $CE^2 = CN \cdot CI$ (1,00 điểm)
1. Xét tứ giác $AEHF$ có $\widehat{AEH} + \widehat{AFH} = 90^\circ + 90^\circ = 180^\circ \Rightarrow$ tứ giác $AEHF$ nội tiếp đường tròn đường kính $AH$ (tâm là trung điểm $P$ của $AH$). **(0,25đ)**
2. Trong đường tròn ngoại tiếp tứ giác $AEHF$, ta có $\widehat{FEH} = \widehat{FAH}$ (hai góc nội tiếp cùng chắn cung $FH$), hay $\widehat{CEN} = \widehat{KAC}$ *(do $N \in$ đoạn $EF$ theo hình vẽ)*. **(0,25đ)**
3. Trong đường tròn $(O)$, ta có $\widehat{KAC} = \widehat{KIC}$ (hai góc nội tiếp cùng chắn cung $KC$), hay $\widehat{KAC} = \widehat{EIC}$ *(vì $E$ nằm giữa $K$ và $I$)*.
   Từ đó suy ra **$\widehat{CEN} = \widehat{EIC}$**. **(0,25đ)**
4. Xét $\triangle CEN$ và $\triangle CIE$ có $\widehat{ECI}$ chung và $\widehat{CEN} = \widehat{EIC}$, suy ra $\triangle CEN \backsim \triangle CIE$ (g-g) $\Rightarrow \dfrac{CE}{CI} = \dfrac{CN}{CE} \Rightarrow \mathbf{CE^2 = CN \cdot CI}$ (đpcm). **(0,25đ)**

---

### Câu b2) Chứng minh ba điểm $M, N, P$ thẳng hàng (1,50 điểm)
1. Vì $OM \perp BC$ tại $M$ nên $M$ là trung điểm dây $BC$ (quan hệ đường kính và dây cung).
   Trong hai tam giác vuông $\triangle EBC$ (vuông tại $E$) và $\triangle FBC$ (vuông tại $F$), các đường trung tuyến ứng với cạnh huyền $BC$ là $ME = MF = \dfrac{BC}{2}$.
   Mặt khác, $P$ là tâm đường tròn ngoại tiếp $\triangle AEF$ (chính là trung điểm $AH$) nên $PE = PF$, và $M \ne P$.
   Suy ra **$MP$ là đường trung trực của đoạn thẳng $EF$**. **(0,25đ)**
2. Kẻ $EG \perp AC$ tại $G$ ($G \in$ đoạn $AC$; do $\triangle ABC$ nhọn nên các điểm nằm theo thứ tự $A - G - F - C$).
   Xét $\triangle CGE$ và $\triangle CEA$ có $\widehat{CGE} = \widehat{CEA} = 90^\circ$ và $\widehat{ACE}$ chung $\Rightarrow \triangle CGE \backsim \triangle CEA$ (g-g) $\Rightarrow \dfrac{CG}{CE} = \dfrac{CE}{CA} \Rightarrow CE^2 = CG \cdot CA$. **(0,25đ)**
3. Kết hợp với câu b1) ($CE^2 = CN \cdot CI$), ta có:
   $$CG \cdot CA = CN \cdot CI \implies \dfrac{CG}{CI} = \dfrac{CN}{CA}.$$
   Xét $\triangle CGN$ và $\triangle CIA$ có $\dfrac{CG}{CI} = \dfrac{CN}{CA}$ và $\widehat{ACI}$ chung $\Rightarrow \triangle CGN \backsim \triangle CIA$ (c-g-c) $\Rightarrow \widehat{CGN} = \widehat{CIA}$, hay **$\widehat{NGF} = \widehat{CIA}$** (vì thứ tự $A - G - F - C$). **(0,25đ)**
4. Trong đường tròn $(O)$: $\widehat{CIA} = \widehat{CBA}$ (hai góc nội tiếp cùng chắn cung $AC$).
   Lại có tứ giác $BEFC$ nội tiếp đường tròn đường kính $BC$ ($\widehat{BEC} = \widehat{BFC} = 90^\circ$) $\Rightarrow \widehat{EBC} + \widehat{EFC} = 180^\circ$.
   Mà $\widehat{AFE} + \widehat{EFC} = 180^\circ$ (hai góc kề bù) $\Rightarrow \widehat{AFE} = \widehat{EBC}$, tức là **$\widehat{NFG} = \widehat{CBA}$**. **(0,25đ)**
5. Từ (3) và (4) suy ra $\widehat{NGF} = \widehat{NFG} \Rightarrow \triangle NGF$ cân tại $N \Rightarrow NG = NF$.
   Trong $\triangle EGF$ vuông tại $G$:
   $$\widehat{NGE} = 90^\circ - \widehat{NGF} = 90^\circ - \widehat{NFG} = \widehat{NEG} \implies \triangle NGE \text{ cân tại } N \implies NG = NE.$$ **(0,25đ)**
6. Suy ra $NE = NF$ (cùng bằng $NG$), hay **$N$ là trung điểm của đoạn thẳng $EF$**.
   Do đó $N$ thuộc đường trung trực $MP$ của $EF$. Vậy **ba điểm $M, N, P$ thẳng hàng** (đpcm). **(0,25đ)**
