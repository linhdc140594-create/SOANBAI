# ĐÁP ÁN CHUẨN MỰC & PHÂN TÍCH TƯ DUY — BÀI HÌNH 04
## CHUYÊN ĐỀ HÌNH HỌC 9+ (PHƯƠNG PHÁP SƠ ĐỒ PHÂN TÍCH ĐI LÊN)
### Nguồn: Đề 04 - Tuyển tập 55 Đề Thi Tuyển Sinh Vào Lớp 10
### Đã thẩm định tọa độ hình học & phản biện chuyên gia API (`claude-sonnet-5-5`)

---

## 📌 ĐỀ BÀI
Cho tam giác $ABC$ có ba góc nhọn ($AB < AC$). Ba đường cao $AI, BK, CL$ cắt nhau tại trực tâm $H$.
- **a)** Chứng minh các tứ giác $BIHL$ và $CIHK$ nội tiếp đường tròn.
- **b)** Chứng minh $\widehat{AKL} = \widehat{IKC}$ và suy ra $KB$ là tia phân giác của $\widehat{LKI}$.
- **c)** Chứng minh trực tâm $H$ là tâm của đường tròn nội tiếp tam giác trực tâm $IKL$.

---

## 📝 LỜI GIẢI XUÔI CHUẨN MỰC & BAREM ĐIỂM

### Ý a) Chứng minh các tứ giác $BIHL$ và $CIHK$ nội tiếp đường tròn. *(1,0 điểm — Mức cơ bản)*
* Vì $AI, BK, CL$ là ba đường cao của $\triangle ABC$ nhọn nên $AI \perp BC$ tại $I \in BC$, $BK \perp AC$ tại $K \in AC$, $CL \perp AB$ tại $L \in AB$, và trực tâm $H$ nằm trong $\triangle ABC$ (nằm giữa $A$ và $I$, giữa $B$ và $K$, giữa $C$ và $L$).
* **Xét tứ giác $BIHL$:**
  Ta có $\widehat{HIB} = 90^\circ$ ($AI \perp BC$) và $\widehat{HLB} = 90^\circ$ ($CL \perp AB$).
  Suy ra $\widehat{HIB} + \widehat{HLB} = 90^\circ + 90^\circ = 180^\circ$ (hoặc: hai đỉnh $I, L$ cùng nhìn đoạn $BH$ dưới góc $90^\circ$ nên $B, I, H, L$ cùng thuộc đường tròn đường kính $BH$).
  Vậy tứ giác $BIHL$ nội tiếp đường tròn đường kính $BH$. *(0,5 đ)*
* **Xét tứ giác $CIHK$:**
  Ta có $\widehat{HIC} = 90^\circ$ ($AI \perp BC$) và $\widehat{HKC} = 90^\circ$ ($BK \perp AC$).
  Suy ra $\widehat{HIC} + \widehat{HKC} = 90^\circ + 90^\circ = 180^\circ$.
  Vậy tứ giác $CIHK$ nội tiếp đường tròn đường kính $CH$. *(0,5 đ)*

---

### Ý b) Chứng minh $\widehat{AKL} = \widehat{IKC}$ và suy ra $KB$ là tia phân giác của $\widehat{LKI}$. *(1,0 điểm)*
* **Ý 1 (Chứng minh $\widehat{AKL} = \widehat{IKC}$):**
  * Xét tứ giác $AKHL$ có $\widehat{AKH} = 90^\circ$ ($BK \perp AC$) và $\widehat{ALH} = 90^\circ$ ($CL \perp AB$) $\implies \widehat{AKH} + \widehat{ALH} = 180^\circ$.
    Do đó tứ giác $AKHL$ nội tiếp đường tròn đường kính $AH$.
    Suy ra $\widehat{AKL} = \widehat{AHL}$ (hai góc nội tiếp cùng chắn cung $AL$). *(0,25 đ)*
  * Trong tứ giác nội tiếp $CIHK$ (chứng minh câu a), ta có:
    $$\widehat{IKC} = \widehat{IHC} \quad (\text{hai góc nội tiếp cùng chắn cung } IC).$$ *(0,25 đ)*
  * Mà $\widehat{AHL} = \widehat{IHC}$ (hai góc đối đỉnh vì $AI$ và $CL$ cắt nhau tại $H$, với $H$ nằm giữa $A, I$ và giữa $C, L$).
    Từ đó suy ra $\widehat{AKL} = \widehat{IKC}$. *(0,25 đ)*
* **Ý 2 (Suy ra $KB$ là tia phân giác của $\widehat{LKI}$):**
  * Vì $\triangle ABC$ nhọn nên $L \in AB, I \in BC, K \in AC$; hai tia $KL, KI$ cùng thuộc một nửa mặt phẳng bờ $AC$ (chứa $B$), tia $KL$ nằm trong $\widehat{AKB}$, tia $KI$ nằm trong $\widehat{BKC}$ nên tia $KB$ nằm giữa hai tia $KL$ và $KI$.
  * Do $BK \perp AC$ tại $K$ nên $\widehat{AKB} = \widehat{BKC} = 90^\circ$, suy ra:
    $$\widehat{LKB} = 90^\circ - \widehat{AKL}, \qquad \widehat{IKB} = 90^\circ - \widehat{IKC}.$$
  * Vì $\widehat{AKL} = \widehat{IKC}$ (chứng minh trên) nên $\widehat{LKB} = \widehat{IKB}$.
  * Vậy $KB$ (tức tia $KH$) là tia phân giác trong của góc $\widehat{LKI}$. *(0,25 đ)*

---

### Ý c) Chứng minh trực tâm $H$ là tâm của đường tròn nội tiếp tam giác trực tâm $IKL$. *(1,0 điểm — Phân hóa 9+)*
* **Cách tối ưu nhất (tận dụng trực tiếp cả hai tứ giác nội tiếp $BIHL, CIHK$ ở câu a):**
  * Theo câu b), tia $KH$ (tia $KB$) là tia phân giác trong của $\widehat{LKI}$ trong $\triangle IKL$. *(0,25 đ)*
  * Trong tứ giác nội tiếp $BIHL$ (câu a), ta có $\widehat{LIH} = \widehat{LBH}$ (hai góc nội tiếp cùng chắn cung $LH$).
    Xét $\triangle ABK$ vuông tại $K$ có $\widehat{LBH} = \widehat{ABK} = 90^\circ - \widehat{BAC}$.
    Suy ra $\widehat{LIH} = 90^\circ - \widehat{BAC}$. *(0,25 đ)*
  * Trong tứ giác nội tiếp $CIHK$ (câu a), ta có $\widehat{KIH} = \widehat{KCH}$ (hai góc nội tiếp cùng chắn cung $KH$).
    Xét $\triangle ACL$ vuông tại $L$ có $\widehat{KCH} = \widehat{ACL} = 90^\circ - \widehat{BAC}$.
    Suy ra $\widehat{KIH} = 90^\circ - \widehat{BAC}$. *(0,25 đ)*
  * Từ hai kết quả trên suy ra $\widehat{LIH} = \widehat{KIH}$.
    Hơn nữa, vì $\triangle ABC$ nhọn nên $I$ nằm giữa $B$ và $C$; $L \in AB, K \in AC$ nên $L$ và $K$ nằm về hai phía của đường thẳng $AI$ (tức $IH$), đồng thời hai góc $\widehat{LIH}, \widehat{KIH}$ đều nhọn $\implies$ tia $IH$ nằm giữa hai tia $IL$ và $IK$.
    Do đó $IH$ là tia phân giác trong của $\widehat{LIK}$ trong $\triangle IKL$.
  * Xét $\triangle IKL$ có $H$ là giao điểm của hai đường phân giác trong $KH$ và $IH$.
    Vậy trực tâm $H$ là tâm của đường tròn nội tiếp tam giác trực tâm $IKL$ (đpcm). *(0,25 đ)*

---

## ⚠️ LỖI SAI TRONG TỆP `de_bai.tex` CŨ ĐÃ ĐƯỢC PHÁT HIỆN & SỬA TRIỆT ĐỂ
* Trong tệp `de_bai.tex` cũ của câu c), lời giải viết *"tứ giác $BIHL$ có $\widehat{BLI} = \widehat{BHI}$ và tứ giác $CIHK$ có $\widehat{CHI} = \widehat{CKI}$, kết hợp với các góc đối đỉnh..."* — đây là nhầm lẫn vì hai góc $\widehat{BHI}$ và $\widehat{CHI}$ **không đối đỉnh** ($B, H, C$ không thẳng hàng; đường thẳng đi qua $H$ là $BK$ và $CL$, nên cặp góc đối đỉnh đúng nếu làm theo cách tương tự câu b phải là $\widehat{BHL} = \widehat{CHK}$).
* Bản Vở Sơ đồ tư duy mới đã sửa triệt để bằng cách quy trực tiếp $\widehat{LIH} = \widehat{LBH} = 90^\circ - \widehat{BAC} = \widehat{KCH} = \widehat{KIH}$: vừa **chính xác 100%**, vừa **ngắn gọn nhất**, đồng thời giúp học sinh thấy rõ vai trò đối xứng của cả hai tứ giác $BIHL, CIHK$ đã chứng minh ở câu a)!
