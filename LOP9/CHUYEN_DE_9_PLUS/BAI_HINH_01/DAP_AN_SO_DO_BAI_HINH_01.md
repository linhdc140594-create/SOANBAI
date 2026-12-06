# ĐÁP ÁN CHUẨN MỰC & PHÂN TÍCH TƯ DUY — BÀI HÌNH 01
## CHUYÊN ĐỀ HÌNH HỌC 9+ (PHƯƠNG PHÁP SƠ ĐỒ PHÂN TÍCH ĐI LÊN)
### Nguồn: Đề 01 - Tuyển tập 55 Đề Thi Tuyển Sinh Vào Lớp 10
### Đã thẩm định tọa độ hình học & phản biện chuyên gia API (`claude-sonnet-5-5`)

---

## 📌 ĐỀ BÀI
Cho tam giác $ABC$ vuông tại $A$. Vẽ đường tròn tâm $C$, bán kính $CA$. Từ điểm $B$ kẻ tiếp tuyến $BM$ với đường tròn $(C; CA)$ ($M$ là tiếp điểm, $M$ và $A$ nằm khác phía đối với đường thẳng $BC$).
- **a)** Chứng minh tứ giác $ACMB$ nội tiếp một đường tròn.
- **b)** Lấy điểm $N$ thuộc đoạn thẳng $AB$ ($N \ne A, N \ne B$). Lấy điểm $P$ thuộc tia đối của tia $MB$ sao cho $MP = AN$.
  - **1)** Chứng minh tam giác $CPN$ là tam giác cân tại $C$.
  - **2)** Chứng minh đường thẳng $AM$ đi qua trung điểm của đoạn thẳng $NP$.

---

## 📝 LỜI GIẢI XUÔI CHUẨN MỰC & BAREM ĐIỂM

### Ý a) Chứng minh tứ giác $ACMB$ nội tiếp một đường tròn. *(1,0 điểm)*
* Vì $\triangle ABC$ vuông tại $A$ nên $\widehat{CAB} = 90^\circ$. *(0,25 đ)*
* Vì $BM$ là tiếp tuyến của đường tròn $(C; CA)$ tại tiếp điểm $M$ nên $BM \perp CM \implies \widehat{CMB} = 90^\circ$. *(0,25 đ)*
* Xét tứ giác $ACMB$ có:
  $$\widehat{CAB} + \widehat{CMB} = 90^\circ + 90^\circ = 180^\circ.$$ *(0,25 đ)*
* Mà hai góc $\widehat{CAB}$ và $\widehat{CMB}$ ở vị trí đối nhau (do $M$ và $A$ nằm khác phía đối với đường thẳng $BC$), suy ra tứ giác $ACMB$ nội tiếp đường tròn đường kính $BC$. *(0,25 đ)*

*(Cách 2 chấm tương đương: Gọi $O$ là trung điểm $BC$, dùng đường trung tuyến ứng với cạnh huyền trong hai tam giác vuông $\triangle CAB$ và $\triangle CMB$ suy ra $OA = OM = OB = OC = \dfrac{BC}{2}$).*

---

### Ý b1) Chứng minh tam giác $CPN$ là tam giác cân tại $C$. *(0,75 điểm)*
* Vì $P$ thuộc tia đối của tia $MB$ nên $M$ nằm giữa $B$ và $P$, suy ra $\widehat{CMB}$ và $\widehat{CMP}$ là hai góc kề bù:
  $$\widehat{CMP} = 180^\circ - \widehat{CMB} = 180^\circ - 90^\circ = 90^\circ.$$ *(0,25 đ)*
* Xét $\triangle CAN$ và $\triangle CMP$ có:
  * $CA = CM$ (cùng là bán kính của đường tròn $(C; CA)$);
  * $\widehat{CAN} = \widehat{CMP} = 90^\circ$;
  * $AN = MP$ (giả thiết).
  $\implies \triangle CAN = \triangle CMP$ (c-g-c). *(0,25 đ)*
* Suy ra $CN = CP$ (hai cạnh tương ứng). Vậy tam giác $CPN$ cân tại $C$. *(0,25 đ)*

---

### Ý b2) Chứng minh đường thẳng $AM$ đi qua trung điểm của đoạn thẳng $NP$. *(1,25 điểm)*
* **Phương pháp đường phụ song song — Hình bình hành (Ngắn gọn & chặt chẽ tuyệt đối):**
  * Gọi $I$ là trung điểm của đoạn thẳng $NP$. Qua $N$ kẻ đường thẳng song song với $BM$, cắt đoạn thẳng $AM$ tại $K$. *(0,25 đ)*
  * Ta có $BA \perp CA$ tại $A \in (C; CA)$ nên $BA$ là tiếp tuyến của đường tròn $(C; CA)$ tại $A$.
    Kết hợp $BM$ là tiếp tuyến tại $M$, theo tính chất hai tiếp tuyến cắt nhau ta được:
    $$BA = BM \implies \triangle BAM \text{ cân tại } B \implies \widehat{BAM} = \widehat{BMA}.$$ *(0,25 đ)*
  * Vì $NK \parallel BM$ nên $\widehat{AKN} = \widehat{BMA}$ (hai góc đồng vị).
    Suy ra $\widehat{KAN} = \widehat{AKN} \implies \triangle ANK$ cân tại $N \implies NK = NA$. *(0,25 đ)*
  * Mặt khác $NA = MP$ (theo giả thiết) nên $NK = MP$.
    Đồng thời $NK \parallel MP$ (vì $NK \parallel BM$, $P$ thuộc tia đối tia $MB$ và $K$ thuộc đoạn $AM$ nên hai đoạn thẳng $NK, MP$ song song và nằm cùng phía tạo thành tứ giác lồi $NKPM$).
    Suy ra tứ giác $NKPM$ là hình bình hành. *(0,25 đ)*
  * Trong hình bình hành $NKPM$, hai đường chéo $NP$ và $KM$ cắt nhau tại trung điểm của mỗi đường.
    Vì $I$ là trung điểm của $NP$ nên $I$ cũng là trung điểm của $KM$, suy ra $I \in KM$, hay $I \in AM$.
    Vậy đường thẳng $AM$ đi qua trung điểm $I$ của đoạn thẳng $NP$ (đpcm). *(0,25 đ)*

---

## ⚠️ LƯU Ý CHUYÊN MÔN QUAN TRỌNG (ĐÃ KIỂM CHỨNG TỌA ĐỘ)
* Nếu giải ý **b2)** bằng cách dùng tứ giác nội tiếp (không kẻ $NK \parallel BM$), học sinh rất dễ mắc lỗi **nhầm vị trí cùng phía/khác phía**:
  * Với đường tròn đường kính $CN$: điểm $A$ và điểm $I$ nằm **khác phía** đối với $CN$ $\implies$ tứ giác nội tiếp lồi là **$CANI$** ($\widehat{CAN} + \widehat{CIN} = 180^\circ$).
  * Với đường tròn đường kính $CP$: điểm $M$ và điểm $I$ nằm **cùng phía** đối với $CP$ $\implies$ tứ giác nội tiếp lồi là **$CIMP$** (chứng minh qua hai đỉnh kề $I, M$ cùng nhìn cạnh $CP$ dưới góc $90^\circ$, **tuyệt đối không viết** $\widehat{CMP} + \widehat{CIP} = 180^\circ$).
* Vì vậy, phương pháp **kẻ đường phụ $NK \parallel BM$ tạo hình bình hành $NKPM$** đưa vào sơ đồ phân tích đi lên ở Trang 2 là tối ưu nhất: **an toàn tuyệt đối, không bị trừ điểm xét vị trí, tư duy đẹp và chỉ dài 6–8 dòng trình bày!**
