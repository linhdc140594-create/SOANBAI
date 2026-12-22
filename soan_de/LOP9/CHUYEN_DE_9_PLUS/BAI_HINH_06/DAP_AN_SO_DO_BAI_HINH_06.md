# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 06
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$), đường tròn $(O)$ đường kính $BC$ cắt các cạnh $AB, AC$ lần lượt tại $E$ và $F$ ($E \ne B, F \ne C$). Gọi $H$ là giao điểm của $BF$ và $CE$, đoạn thẳng $AH$ cắt $BC$ tại $D$.
- **a)** Chứng minh tứ giác $AEHF$ nội tiếp đường tròn và xác định tâm $K$ của đường tròn đó.
- **b)** Chứng minh $KE$ và $KF$ là các tiếp tuyến của đường tròn $(O)$ đường kính $BC$.
- **c)** Chứng minh năm điểm $O, D, E, K, F$ cùng thuộc một đường tròn đường kính $OK$, và $OK$ là đường trung trực của đoạn thẳng $EF$.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,50 ĐIỂM)

### Hình vẽ (0,25 điểm)
- Vẽ đúng $\triangle ABC$ nhọn ($AB < AC$), đường tròn $(O)$ đường kính $BC$, các giao điểm $E, F$, trực tâm $H$, chân đường cao $D$, tâm $K$ là trung điểm $AH$. **(0,25đ)**

---

### Câu a) Chứng minh tứ giác $AEHF$ nội tiếp và xác định tâm $K$ (1,00 điểm)
1. Vì $E, F$ thuộc đường tròn $(O)$ đường kính $BC$ ($E \ne B, F \ne C$) nên:
   $$\widehat{BEC} = 90^\circ \quad \text{và} \quad \widehat{BFC} = 90^\circ \quad \text{(góc nội tiếp chắn nửa đường tròn)}.$$
   Suy ra $CE \perp AB$ tại $E$ và $BF \perp AC$ tại $F$. **(0,25đ)**
2. Trong $\triangle ABC$, hai đường cao $BF$ và $CE$ cắt nhau tại $H \Rightarrow H$ là trực tâm của $\triangle ABC \Rightarrow AH \perp BC$ tại $D$. **(0,25đ)**
3. Vì $\triangle ABC$ nhọn nên $H$ nằm trong tam giác ($H \ne E, H \ne F$), do đó:
   $$\widehat{AEH} = 90^\circ \quad \text{và} \quad \widehat{AFH} = 90^\circ.$$ **(0,25đ)**
4. Hai điểm $E, F$ cùng nhìn đoạn thẳng $AH$ dưới một góc vuông $90^\circ$ nên $E, F$ cùng thuộc đường tròn đường kính $AH$.
   Vậy bốn điểm $A, E, H, F$ cùng thuộc một đường tròn (tứ giác $AEHF$ nội tiếp) có tâm $K$ là **trung điểm của đoạn thẳng $AH$**. **(0,25đ)**

---

### Câu b) Chứng minh $KE$ và $KF$ là tiếp tuyến của $(O)$ (1,25 điểm)
1. Xét $\triangle AEH$ vuông tại $E$ có $K$ là trung điểm cạnh huyền $AH$, nên đường trung tuyến $KE = KA = \dfrac{AH}{2}$.
   Suy ra $\triangle KAE$ cân tại $K \Rightarrow \widehat{KEA} = \widehat{KAE} = \widehat{DAB}$ (do $K$ thuộc đoạn $AH$, $H$ nằm giữa $A$ và $D$). **(0,25đ)**
2. Xét $\triangle OBE$ có $OE = OB = R$ (bán kính của $(O)$) nên $\triangle OBE$ cân tại $O \Rightarrow \widehat{OEB} = \widehat{OBE} = \widehat{DBA}$ (do $\triangle ABC$ nhọn nên $D$ thuộc đoạn $BC$, tia $BO$ trùng tia $BD$). **(0,25đ)**
3. Vì $AD \perp BC$ tại $D$ nên $\triangle ABD$ vuông tại $D \Rightarrow \widehat{DAB} + \widehat{DBA} = 90^\circ$.
   Từ đó suy ra:
   $$\widehat{KEA} + \widehat{OEB} = \widehat{DAB} + \widehat{DBA} = 90^\circ.$$ **(0,25đ)**
4. Do $\triangle ABC$ nhọn nên chân đường cao $E$ nằm giữa $A$ và $B$, đồng thời hai điểm $K$ và $O$ nằm cùng phía đối với đường thẳng $AB$ (cùng phía với điểm $C$). Khi đó:
   $$\widehat{KEA} + \widehat{KEO} + \widehat{OEB} = 180^\circ \Rightarrow \widehat{KEO} = 180^\circ - 90^\circ = 90^\circ.$$
   Suy ra $KE \perp OE$ tại $E \in (O)$, do đó **$KE$ là tiếp tuyến của đường tròn $(O)$**. **(0,25đ)**
5. Chứng minh hoàn toàn tương tự với $\triangle AFH$ vuông tại $F$ ($KF = KA$), $\triangle OCF$ cân tại $O$ ($OF = OC$) và $\triangle ACD$ vuông tại $D$ ($F$ nằm giữa $A$ và $C$; $K, O$ cùng phía $AC$), ta được $\widehat{KFO} = 90^\circ \Rightarrow$ **$KF$ là tiếp tuyến của đường tròn $(O)$**. **(0,25đ)**

---

### Câu c) Chứng minh 5 điểm $O, D, E, K, F$ cùng thuộc đường tròn đường kính $OK$ và $OK$ là trung trực của $EF$ (1,00 điểm)
1. Theo câu b), $KE$ và $KF$ là tiếp tuyến của $(O)$ tại $E$ và $F$ nên:
   $$\widehat{OEK} = 90^\circ \quad \text{và} \quad \widehat{OFK} = 90^\circ.$$ **(0,25đ)**
2. Vì $AB < AC$ và $\triangle ABC$ nhọn nên $BD = AB\cos B < AC\cos C = DC$ (hay $BD < DC$), suy ra $D \ne O$. Mặt khác $K$ là trung điểm $AH$ và $H$ nằm trong $\triangle ABC$ nên $K \ne D$ và $K \ne O$.
   Vì $K \in AD$ và $AD \perp BC$ tại $D$ nên $KD \perp OD \Rightarrow \widehat{ODK} = 90^\circ$. **(0,25đ)**
3. Ba điểm $E, F, D$ cùng nhìn đoạn thẳng $OK$ dưới góc vuông $90^\circ$ nên $E, F, D$ cùng thuộc đường tròn đường kính $OK$.
   Vậy **năm điểm $O, D, E, K, F$ cùng thuộc đường tròn đường kính $OK$**. **(0,25đ)**
4. Ta có $OE = OF = R$ (bán kính của $(O)$) và $KE = KF$ (cùng bằng $\dfrac{AH}{2}$, hoặc theo tính chất hai tiếp tuyến cắt nhau tại $K$).
   Suy ra hai điểm phân biệt $O$ và $K$ cùng cách đều hai đầu mút $E, F$.
   Vậy **$OK$ là đường trung trực của đoạn thẳng $EF$** (đpcm). **(0,25đ)**

---

### Lưu ý chấm bài & điểm rơi hay mất điểm
- Ở câu b): Học sinh hay viết thẳng $\widehat{KEO} = 180^\circ - (\widehat{KEA} + \widehat{OEB})$ mà quên chỉ ra **$E$ nằm giữa $A, B$ và $K, O$ cùng phía với $AB$** (lưu ý nhắc học sinh trình bày để giữ trọn điểm tuyệt đối).
- Ở câu c): Học sinh dễ bỏ sót vai trò giả thiết $AB < AC \Rightarrow D \ne O$ để góc $\widehat{ODK}$ xác định.
