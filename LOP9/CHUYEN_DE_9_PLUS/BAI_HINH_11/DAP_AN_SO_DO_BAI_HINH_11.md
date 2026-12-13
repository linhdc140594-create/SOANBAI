# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 11
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$. Các đường cao $BD$ và $CE$ cắt nhau tại $H$. Gọi $M, N$ lần lượt là trung điểm của $BC$ và $AH$.
- **1)** Chứng minh tứ giác $BCDE$ nội tiếp.
- **2)** Chứng minh $\widehat{NDM} = \widehat{NEM}$. Gọi $K, L$ lần lượt là giao điểm của hai đường thẳng $OM$ và $CE$, $MN$ và $BD$. Chứng minh $KL$ song song với $AC$.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,00 ĐIỂM)

### Câu 1) Chứng minh tứ giác $BCDE$ nội tiếp (1,00 điểm)
1. Vì $BD$ là đường cao của $\triangle ABC$ nên $BD \perp AC \Rightarrow \widehat{BDC} = 90^\circ$. **(0,25đ)**
2. Vì $CE$ là đường cao của $\triangle ABC$ nên $CE \perp AB \Rightarrow \widehat{BEC} = 90^\circ$. **(0,25đ)**
3. Hai điểm $D$ và $E$ cùng nhìn đoạn thẳng $BC$ dưới một góc vuông $90^\circ$ nên $D, E$ cùng thuộc đường tròn đường kính $BC$. **(0,25đ)**
4. Vậy bốn điểm $B, C, D, E$ cùng thuộc đường tròn đường kính $BC$, tức tứ giác **$BCDE$ nội tiếp**. **(0,25đ)**

---

### Câu 2a) Chứng minh $\widehat{NDM} = \widehat{NEM}$ (0,75 điểm)
1. Xét $\triangle ADH$ vuông tại $D$ và $\triangle AEH$ vuông tại $E$ có chung cạnh huyền $AH$, $N$ là trung điểm $AH \Rightarrow$ đường trung tuyến ứng với cạnh huyền:
   $$ND = NE = \dfrac{AH}{2}.$$ **(0,25đ)**
2. Xét $\triangle BDC$ vuông tại $D$ và $\triangle BEC$ vuông tại $E$ có chung cạnh huyền $BC$, $M$ là trung điểm $BC \Rightarrow$ đường trung tuyến ứng với cạnh huyền:
   $$MD = ME = \dfrac{BC}{2}.$$ **(0,25đ)**
3. Xét $\triangle NDM$ và $\triangle NEM$ có $ND = NE$, $MD = ME$ và cạnh $MN$ chung $\Rightarrow \triangle NDM = \triangle NEM$ (c-c-c) $\Rightarrow \mathbf{\widehat{NDM} = \widehat{NEM}}$ (đpcm).
   *(Đồng thời từ $ND = NE$ và $MD = ME$ suy ra **$MN$ là đường trung trực của $DE$**.)* **(0,25đ)**

---

### Câu 2b) Chứng minh $KL \parallel AC$ (1,25 điểm)
*(Xét cấu hình tiêu chuẩn trên hình vẽ với $\triangle ABC$ nhọn, $AB < AC$: $L$ thuộc đoạn $BD$, $K$ thuộc đoạn $CE$.)*
1. Vì $MN$ là đường trung trực của đoạn thẳng $DE$ (theo ý 2a) và $L \in MN$ nên $LD = LE \Rightarrow \triangle LED$ cân tại $L \Rightarrow \widehat{LED} = \widehat{LDE} = \widehat{BDE}$.
   Mặt khác, tứ giác $BCDE$ nội tiếp (câu 1) $\Rightarrow \widehat{BDE} = \widehat{BCE}$ (hai góc nội tiếp cùng chắn cung $BE$).
   Suy ra $\widehat{LED} = \widehat{LDE} = \widehat{BCE}$. **(0,25đ)**
2. Vì $L$ thuộc đoạn $BD$, theo tính chất góc ngoài của $\triangle LED$ tại đỉnh $L$:
   $$\widehat{BLE} = \widehat{LDE} + \widehat{LED} = 2\widehat{BCE}.$$ **(0,25đ)**
3. Vì $M$ là trung điểm của dây cung $BC$ nên $OM \perp BC$ tại $M$, tức $OM$ là đường trung trực của $BC$.
   Do $K \in OM$ nên $KB = KC \Rightarrow \triangle KBC$ cân tại $K \Rightarrow \widehat{KBC} = \widehat{KCB} = \widehat{BCE}$.
   Vì $K$ thuộc đoạn $CE$, theo tính chất góc ngoài của $\triangle KBC$ tại đỉnh $K$:
   $$\widehat{BKE} = \widehat{KBC} + \widehat{KCB} = 2\widehat{BCE}.$$ **(0,25đ)**
4. Từ (2) và (3) suy ra $\widehat{BLE} = \widehat{BKE}$ ($= 2\widehat{BCE}$). Hơn nữa $L \in$ đoạn $BD$, $K \in$ đoạn $CE$ (cùng phía với $D, C$ đối với đường thẳng $AB$) nên hai điểm $L, K$ nằm cùng phía đối với $BE$.
   Suy ra tứ giác **$BELK$ nội tiếp** *(chính là nằm trên đường tròn đường kính $BK$ đi qua $B, E, L, K, M$)*. **(0,25đ)**
5. Mà $\widehat{BEK} = 90^\circ$ ($CE \perp AB$) nên $BK$ là đường kính của đường tròn ngoại tiếp tứ giác $BELK$, suy ra $\widehat{BLK} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn), hay $KL \perp BD$.
   Lại có $AC \perp BD$ (đường cao $BD$). Vậy **$KL \parallel AC$** (đpcm). **(0,25đ)**
