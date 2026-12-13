# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 13
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho nửa đường tròn tâm $O$ đường kính $AB = 2R$. Trên nửa mặt phẳng bờ $AB$, cùng phía với nửa đường tròn vẽ $Ax, By$ lần lượt là các tia tiếp tuyến của $(O)$ tại $A$ và $B$. Gọi $I$ là trung điểm của $AO$. Lấy hai điểm $P, Q$ nằm trên $Ax, By$ sao cho $\widehat{PIQ} = 90^\circ$. Gọi $H$ là hình chiếu vuông góc của $I$ lên $PQ$.
- **1)** Chứng minh tứ giác $APHI$ nội tiếp.
- **2)** Gọi $M, N$ lần lượt là giao điểm của $AH$ với $PI$ và $BH$ với $IQ$. Chứng minh $MN \parallel AB$.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,00 ĐIỂM)

### Câu 1) Chứng minh tứ giác $APHI$ nội tiếp (1,00 điểm)
1. Vì $Ax$ là tiếp tuyến của $(O)$ tại $A$ nên $Ax \perp AB \Rightarrow \widehat{PAI} = 90^\circ$. **(0,25đ)**
2. Vì $H$ là hình chiếu vuông góc của $I$ lên $PQ$ nên $IH \perp PQ$ tại $H \Rightarrow \widehat{PHI} = 90^\circ$. **(0,25đ)**
3. Hai điểm $A$ và $H$ cùng nhìn đoạn thẳng $PI$ dưới một góc vuông $90^\circ$ nên $A, H$ cùng thuộc đường tròn đường kính $PI$. **(0,25đ)**
4. Vậy tứ giác $APHI$ nội tiếp đường tròn đường kính $PI$. **(0,25đ)**

---

### Câu 2) Chứng minh $MN \parallel AB$ (2,00 điểm)
*(Chia 2 chặng mạch lạc khớp với 2 trang Vở Sơ Đồ Tư Duy)*

**Chặng 1 — Chứng minh $\widehat{AHB} = 90^\circ$ và tứ giác $IMHN$ nội tiếp (1,25 điểm):**
1. Tương tự câu 1), vì $By \perp AB$ ($\widehat{QBI} = 90^\circ$) và $IH \perp PQ$ ($\widehat{QHI} = 90^\circ$) nên $B, H$ cùng nhìn đoạn $IQ$ dưới góc vuông $\Rightarrow$ tứ giác **$BQHI$ nội tiếp** đường tròn đường kính $IQ$. **(0,25đ)**
2. Vì $\triangle PIQ$ vuông tại $I$, chân đường cao $H$ nằm trong đoạn $PQ$ nên $H, P, Q$ cùng phía đối với $AB$.
   - Từ tứ giác $APHI$ nội tiếp suy ra $\widehat{AHI} = \widehat{API}$ (cùng chắn cung $AI$).
   - Từ tứ giác $BQHI$ nội tiếp suy ra $\widehat{BHI} = \widehat{BQI}$ (cùng chắn cung $BI$). **(0,25đ)**
3. Vì $A, I, B$ thẳng hàng và $\widehat{PIQ} = 90^\circ$ nên $\widehat{AIP} + \widehat{BIQ} = 180^\circ - 90^\circ = 90^\circ$.
   Trong các tam giác vuông $\triangle PAI$ (tại $A$) và $\triangle QBI$ (tại $B$):
   $$\widehat{API} = 90^\circ - \widehat{AIP}, \qquad \widehat{BQI} = 90^\circ - \widehat{BIQ} = \widehat{AIP}.$$
   Do đó $\widehat{API} + \widehat{BQI} = \widehat{API} + \widehat{AIP} = 90^\circ$. **(0,25đ)**
4. Vì $I$ nằm trên đoạn $AB$ và $H \notin AB$ nên tia $HI$ nằm giữa hai tia $HA, HB$, suy ra:
   $$\widehat{AHB} = \widehat{AHI} + \widehat{BHI} = \widehat{API} + \widehat{BQI} = 90^\circ.$$ **(0,25đ)**
5. Trong tứ giác nội tiếp $APHI$ và $BQHI$, giao điểm hai đường chéo $M \in$ đoạn $PI, AH$ và $N \in$ đoạn $IQ, BH$.
   Xét tứ giác $IMHN$ có $\widehat{MIN} = \widehat{PIQ} = 90^\circ$ và $\widehat{MHN} = \widehat{AHB} = 90^\circ$, nên hai điểm $I, H$ cùng nhìn đoạn $MN$ dưới góc $90^\circ \Rightarrow$ tứ giác **$IMHN$ nội tiếp** đường tròn đường kính $MN$. **(0,25đ)**

**Chặng 2 — Suy ra cặp góc so le trong bằng nhau để kết luận $MN \parallel AB$ (0,75 điểm):**
6. Từ tứ giác $IMHN$ nội tiếp (với $M \in IP$, $H \in PQ$ cùng phía đường thẳng $IQ$) suy ra:
   $$\widehat{IMN} = \widehat{IHN} \quad \text{(hai góc nội tiếp cùng chắn cung $IN$)}.$$ **(0,25đ)**
7. Lại có:
   $$\widehat{IHN} = \widehat{IHB} = \widehat{IQB} \text{ (do $BQHI$ nội tiếp)} = \widehat{AIP} \text{ (chứng minh trên)} = \widehat{AIM}.$$ **(0,25đ)**
8. Từ (6) và (7) suy ra $\widehat{IMN} = \widehat{MIA}$.
   Vì $N \in$ đoạn $IQ$ (cùng phía với $Q$) còn $A$ nằm khác phía với $Q$ đối với đường thẳng $PI$, nên hai góc này ở vị trí **so le trong**.
   Vậy $MN \parallel AI$, tức là **$MN \parallel AB$** (đpcm). **(0,25đ)**
