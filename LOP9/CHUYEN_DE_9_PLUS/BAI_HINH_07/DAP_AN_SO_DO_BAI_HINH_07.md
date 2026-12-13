# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 07
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ qua API `claude-sonnet-5-5` — đặc biệt xử lý chuẩn xác góc bù và kỹ thuật gọi ngược trung điểm $E$)*

---

## ĐỀ BÀI
Cho tam giác nhọn $ABC$ nội tiếp trong đường tròn $(O)$ có $AB < AC$. Trên cung nhỏ $AC$ lấy điểm $M$ khác $A$ thỏa mãn $MA < MC$. Vẽ đường kính $MN$ của đường tròn $(O)$. Gọi $H$ và $K$ lần lượt là hình chiếu vuông góc của điểm $A$ trên các đường thẳng $MB$ và $MN$.
- **a)** Chứng minh bốn điểm $A, H, K, M$ cùng thuộc một đường tròn đường kính $AM$.
- **b)** Chứng minh $\triangle AHK \backsim \triangle ABN$ và $AH \cdot AN = AK \cdot AB$.
- **c)** Chứng minh đường thẳng $HK$ cắt đoạn thẳng $AB$ tại đúng trung điểm của $AB$.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,50 ĐIỂM)

### Hình vẽ (0,25 điểm)
- Vẽ đúng $\triangle ABC$ nhọn nội tiếp $(O)$ với $AB < AC$, điểm $M$ thuộc cung nhỏ $AC$ ($MA < MC$), đường kính $MN$, hai hình chiếu $H \in MB$, $K \in MN$. **(0,25đ)**

---

### Câu a) Chứng minh bốn điểm $A, H, K, M$ cùng thuộc đường tròn đường kính $AM$ (1,00 điểm)
1. Vì $H$ là hình chiếu vuông góc của $A$ trên $MB$ nên $AH \perp MB$ tại $H \Rightarrow \widehat{AHM} = 90^\circ$. **(0,25đ)**
2. Vì $K$ là hình chiếu vuông góc của $A$ trên $MN$ nên $AK \perp MN$ tại $K \Rightarrow \widehat{AKM} = 90^\circ$. **(0,25đ)**
3. Hai điểm $H$ và $K$ cùng nhìn đoạn thẳng $AM$ dưới một góc vuông $90^\circ$ nên $H$ và $K$ cùng thuộc đường tròn đường kính $AM$. **(0,25đ)**
4. Vậy bốn điểm $A, H, K, M$ cùng thuộc một đường tròn đường kính $AM$. **(0,25đ)**

---

### Câu b) Chứng minh $\triangle AHK \backsim \triangle ABN$ và $AH \cdot AN = AK \cdot AB$ (1,25 điểm)
*(Xét cấu hình tiêu chuẩn trên hình vẽ có thứ tự các điểm trên $(O)$ là $A - M - N - B$ và trên đường tròn đường kính $AM$ là $A - H - K - M$.)*
1. Vì $\triangle ABC$ nhọn nên $\widehat{AMB} = \widehat{ACB} < 90^\circ$ và $\widehat{ABM} < 90^\circ \Rightarrow H$ nằm giữa $M$ và $B$ ($\widehat{AMH} = \widehat{AMB}$). Tương tự $K$ nằm giữa $M$ và $N$ ($\widehat{AMK} = \widehat{AMN}$). **(0,25đ)**
2. Trong đường tròn đường kính $AM$ ngoại tiếp tứ giác $AHKM$:
   - $\widehat{AHK} = 180^\circ - \widehat{AMK} = 180^\circ - \widehat{AMN}$ (hai góc đối của tứ giác nội tiếp $AHKM$).
   - Trong $(O)$, tứ giác $AMNB$ nội tiếp nên $\widehat{ABN} = 180^\circ - \widehat{AMN}$ (hai góc đối).
   Suy ra **$\widehat{AHK} = \widehat{ABN}$** (cùng bù với $\widehat{AMN}$). **(0,25đ)**
3. Mặt khác:
   - Trong đường tròn đường kính $AM$: $\widehat{AKH} = \widehat{AMH} = \widehat{AMB}$ (hai góc nội tiếp cùng chắn cung $AH$).
   - Trong đường tròn $(O)$: $\widehat{AMB} = \widehat{ANB}$ (hai góc nội tiếp cùng chắn cung $AB$).
   Suy ra **$\widehat{AKH} = \widehat{ANB}$**. **(0,25đ)**
4. Xét $\triangle AHK$ và $\triangle ABN$ có $\widehat{AHK} = \widehat{ABN}$ và $\widehat{AKH} = \widehat{ANB}$, suy ra **$\triangle AHK \backsim \triangle ABN$ (g-g)**. **(0,25đ)**
5. Từ tỉ số đồng dạng suy ra $\dfrac{AH}{AB} = \dfrac{AK}{AN} \Rightarrow \mathbf{AH \cdot AN = AK \cdot AB}$ (đpcm). **(0,25đ)**

> **Nhận xét nâng cao (trường hợp cấu hình còn lại):** Nếu $\text{sđ}\wideparen{MA} + \text{sđ}\wideparen{AB} > 180^\circ$ thì thứ tự trên $(O)$ là $A - M - B - N$ và trên $(AM)$ là $A - K - H - M$. Khi đó $\widehat{AHK} = \widehat{AMK} = \widehat{AMN} = \widehat{ABN}$ (cùng chắn cung $AK$ và cung $AN$), còn $\widehat{AKH} = 180^\circ - \widehat{AMH} = 180^\circ - \widehat{AMB} = \widehat{ANB}$ (cùng bù). Kết luận $\triangle AHK \backsim \triangle ABN$ hoàn toàn không đổi!

---

### Câu c) Chứng minh đường thẳng $HK$ cắt đoạn thẳng $AB$ tại đúng trung điểm của $AB$ (1,00 điểm)
*(Sử dụng kỹ thuật **gọi ngược trung điểm** để không bao giờ bị lỗi ngộ nhận vị trí giao điểm trước khi chứng minh.)*
1. Gọi $E$ là **trung điểm của đoạn thẳng $AB$**. Ta sẽ chứng minh ba điểm $E, H, K$ thẳng hàng.
   Xét $\triangle AHB$ vuông tại $H$ có $HE$ là đường trung tuyến ứng với cạnh huyền $AB$, suy ra:
   $$EA = EH = EB = \dfrac{AB}{2} \implies \triangle EAH \text{ cân tại } E \implies \widehat{EHA} = \widehat{EAH}.$$ **(0,25đ)**
2. Vì $MN$ là đường kính của $(O)$ và $B \in (O)$ nên $\widehat{MBN} = 90^\circ \Rightarrow BN \perp MB$.
   Mà $AH \perp MB$ (giả thiết), suy ra **$AH \parallel BN$**. **(0,25đ)**
3. Trên hình vẽ (thứ tự $A - M - N - B$), hai điểm $H$ và $N$ cùng phía đối với đường thẳng $AB$ nên hai góc trong cùng phía bù nhau:
   $$\widehat{EAH} + \widehat{NBA} = 180^\circ \implies \widehat{EHA} = \widehat{EAH} = 180^\circ - \widehat{NBA}.$$ **(0,25đ)**
4. Mặt khác, theo câu b) ta có $\widehat{AHK} = \widehat{ABN} = \widehat{NBA}$. Do đó:
   $$\widehat{EHA} + \widehat{AHK} = (180^\circ - \widehat{NBA}) + \widehat{NBA} = 180^\circ.$$
   Vì $E \in AB$ và $K \in MN$ nằm khác phía đối với đường thẳng $AH$, suy ra **ba điểm $E, H, K$ thẳng hàng**.
   Vậy đường thẳng $HK$ cắt đoạn thẳng $AB$ tại đúng trung điểm $E$ của $AB$ (đpcm). **(0,25đ)**
   *(Trong cấu hình còn lại $A - M - B - N$, ta có $\widehat{EAH} = \widehat{NBA}$ (so le trong) $\Rightarrow \widehat{EHA} = \widehat{AHK}$ với $E, K$ cùng phía đối với $AH$, nên tia $HE$ trùng tia $HK$, ba điểm $E, H, K$ vẫn thẳng hàng.)*
