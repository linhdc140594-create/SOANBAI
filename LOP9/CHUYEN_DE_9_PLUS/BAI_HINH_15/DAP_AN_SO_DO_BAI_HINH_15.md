# ĐÁP ÁN CHI TIẾT & BAREM ĐIỂM — BÀI HÌNH 15
*(Đã kiểm chứng tọa độ chính xác bằng Python và phản biện chặt chẽ qua API `claude-sonnet-5-5`)*

---

## ĐỀ BÀI
Cho $\triangle PQR$ nhọn, đường tròn tâm $O$ có đường kính $QR$ cắt $PQ, PR$ lần lượt ở $D$ và $E$. Gọi $H$ là giao điểm của $QE$ và $DR$.
- **1)** Tính số đo $\widehat{QDR}$ và $\widehat{QER}$.
- **2a)** Gọi $I$ là trung điểm của $PH$. Chứng minh $ID$ là tiếp tuyến của đường tròn $(O)$.
- **2b)** Gọi $M$ là trung điểm của $HR$. Chứng minh $IM \perp OM$.

---

## LỜI GIẢI XUÔI CHUẨN & BAREM ĐIỂM (TỔNG 3,50 ĐIỂM)

### Câu 1) Tính số đo $\widehat{QDR}$ và $\widehat{QER}$ (0,50 điểm)
1. Vì $D$ thuộc đường tròn $(O)$ đường kính $QR$ ($D \ne Q, R$) nên **$\widehat{QDR} = 90^\circ$** (góc nội tiếp chắn nửa đường tròn). **(0,25đ)**
2. Tương tự, $E$ thuộc đường tròn $(O)$ đường kính $QR$ ($E \ne Q, R$) nên **$\widehat{QER} = 90^\circ$**. **(0,25đ)**

---

### Câu 2a) Chứng minh $ID$ là tiếp tuyến của $(O)$ (1,75 điểm)
1. Từ câu 1) có $\widehat{QER} = 90^\circ \Rightarrow QE \perp PR$ và $\widehat{QDR} = 90^\circ \Rightarrow RD \perp PQ$.
   Trong $\triangle PQR$, hai đường cao $QE$ và $RD$ cắt nhau tại $H \Rightarrow H$ là **trực tâm** của $\triangle PQR$. **(0,25đ)**
2. Gọi $F$ là giao điểm của $PH$ và $QR$. Khi đó $PF \perp QR$ tại $F$.
   Vì $\triangle PQR$ nhọn nên $D$ nằm giữa $P, Q$; $F$ nằm giữa $Q, R$ và $H$ nằm giữa $P, F$. **(0,25đ)**
3. Vì $RD \perp PQ$ và $H \in RD$ nên $\triangle PDH$ vuông tại $D$, có $I$ là trung điểm cạnh huyền $PH \Rightarrow$ đường trung tuyến $ID = IP = \dfrac{PH}{2}$. **(0,25đ)**
4. Suy ra $\triangle IDP$ cân tại $I \Rightarrow \widehat{IDP} = \widehat{IPD} = \widehat{QPF}$ (do $I \in PH$, $H$ nằm giữa $P, F$). **(0,25đ)**
5. Ta có $OD = OQ = R$ (bán kính của $(O)$) $\Rightarrow \triangle ODQ$ cân tại $O \Rightarrow \widehat{ODQ} = \widehat{OQD} = \widehat{PQF}$ (do $F$ thuộc đoạn $QR$, tia $QO$ trùng tia $QF$). **(0,25đ)**
6. Xét $\triangle PQF$ vuông tại $F$ có $\widehat{QPF} + \widehat{PQF} = 90^\circ \Rightarrow \widehat{IDP} + \widehat{ODQ} = 90^\circ$. **(0,25đ)**
7. Vì $D$ nằm giữa $P, Q$ và hai điểm $I, O$ nằm **cùng phía đối với đường thẳng $PQ$** (cùng phía với điểm $R$) nên:
   $$\widehat{IDP} + \widehat{IDO} + \widehat{ODQ} = 180^\circ \implies \widehat{IDO} = 180^\circ - 90^\circ = 90^\circ.$$
   Suy ra $ID \perp OD$ tại $D \in (O)$, do đó **$ID$ là tiếp tuyến của đường tròn $(O)$** (đpcm). **(0,25đ)**

---

### Câu 2b) Chứng minh $IM \perp OM$ (1,25 điểm)
*(Ý 2b độc lập với ý 2a.)*
1. Xét $\triangle HPR$ có $I$ là trung điểm của $PH$ và $M$ là trung điểm của $HR$, suy ra $IM$ là đường trung bình của $\triangle HPR \Rightarrow \mathbf{IM \parallel PR}$. **(0,25đ)**
2. Xét $\triangle RQH$ có $O$ là trung điểm của $QR$ và $M$ là trung điểm của $HR$, suy ra $OM$ là đường trung bình của $\triangle RQH \Rightarrow OM \parallel QH$. **(0,25đ)**
3. Vì $H \in QE$ nên đường thẳng $QH$ trùng với đường thẳng $QE \Rightarrow \mathbf{OM \parallel QE}$. **(0,25đ)**
4. Theo câu 1), ta có $\widehat{QER} = 90^\circ \Rightarrow \mathbf{QE \perp PR}$. **(0,25đ)**
5. Từ $IM \parallel PR$, $OM \parallel QE$ và $QE \perp PR$, suy ra **$\mathbf{IM \perp OM}$** (đpcm). **(0,25đ)**
