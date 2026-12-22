# ĐÁP ÁN & BAREM CHI TIẾT -- VỞ SƠ ĐỒ TƯ DUY BÀI HÌNH 05 (TOÁN 9+)

> **Đề bài:** Cho đường tròn $(O)$ và dây cung $AB$ không đi qua tâm. Gọi $H$ là trung điểm của $AB$, đường thẳng $HO$ cắt đường tròn $(O)$ tại hai điểm $C$ và $D$ ($C$ thuộc cung nhỏ $AB$). Lấy điểm $M$ thuộc đoạn $AH$ ($M$ khác $A$ và $H$), tia $CM$ cắt đường tròn $(O)$ tại điểm thứ hai là $N$.
> - **a)** Chứng minh bốn điểm $D, N, M, H$ cùng thuộc một đường tròn.
> - **b)** Gọi $I$ là giao điểm của hai đường thẳng $DN$ và $AB$, $K$ là giao điểm của hai đường thẳng $CI$ và $DM$. Chứng minh $CM \cdot CN = CK \cdot CI$.
> - **c)** Chứng minh điểm $M$ là tâm của đường tròn nội tiếp tam giác $HKN$.

---

## 0. Nhận xét vị trí hình học (đảm bảo tính chặt chẽ tuyệt đối)
* Đường kính $CD$ đi qua trung điểm $H$ của dây $AB$ (không qua tâm) nên $CD \perp AB$ tại $H$, và $H$ nằm giữa $C, D$.
* Vì $M$ nằm trên đoạn $AH$ (bên trong đường tròn $(O)$) nên tia $CM$ cắt đường tròn tại $N$ khác phía $C$ đối với $AB$ (cùng phía $D$ đối với $AB$). Do đó $N$ nằm giữa $D$ và $I$.
* Các góc $\widehat{ICD}, \widehat{IDC}$ đều nhọn (thuộc các tam giác vuông $\triangle IHC, \triangle IHD$), và $\widehat{CID} = \widehat{CIN}$ nhọn (thuộc tam giác vuông $\triangle CNI$). Vậy $\triangle CDI$ là **tam giác nhọn**, ba chân đường cao $H, N, K$ lần lượt thuộc các đoạn $CD, DI, CI$ và trực tâm $M$ nằm **bên trong** $\triangle CDI$ (nên $K, N$ nằm về hai phía của $HI$; $H, N$ nằm về hai phía của $DK$).

---

## a) Chứng minh bốn điểm $D, N, M, H$ cùng thuộc một đường tròn *(1,0 điểm)*
* Vì đường thẳng $HO$ cắt $(O)$ tại $C, D$ nên $CD$ là đường kính của $(O)$.
* Điểm $N \in (O)$ ($N \neq C, D$) nên $\widehat{CND} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn), suy ra $\widehat{DNM} = 90^\circ$ *(0,25đ)*.
* Vì $H$ là trung điểm dây cung $AB$ không đi qua tâm $O$ nên $OH \perp AB \Rightarrow CD \perp AB$ tại $H$, suy ra $\widehat{DHM} = 90^\circ$ *(0,25đ)*.
* Xét hai tam giác vuông $\triangle DNM$ (vuông tại $N$) và $\triangle DHM$ (vuông tại $H$) có chung cạnh huyền $DM$ *(0,25đ)*.
* Suy ra bốn điểm $D, N, M, H$ cùng thuộc đường tròn đường kính $DM$ (hay tứ giác $DNMH$ nội tiếp đường tròn đường kính $DM$) *(0,25đ)*.

---

## b) Chứng minh $CM \cdot CN = CK \cdot CI$ *(1,0 điểm)*
* **Bước 1 (Chứng minh $M$ là trực tâm $\triangle CDI$, suy ra $DM \perp CI$ tại $K$):** *(0,5đ)*
  * Xét $\triangle CDI$ có:
    - $IH \perp CD$ tại $H$ (do $CD \perp AB$ tại $H$ và $I \in AB$).
    - $CN \perp DI$ tại $N$ (do $\widehat{CND} = 90^\circ$ và $I \in DN$).
  * Hai đường cao $IH$ và $CN$ cắt nhau tại $M$ nên $M$ là trực tâm của $\triangle CDI$.
  * Suy ra đường thẳng $DM$ là đường cao thứ ba của $\triangle CDI$, do đó $DM \perp CI$ tại $K \implies \widehat{CKM} = 90^\circ$.
* **Bước 2 (Chứng minh tam giác đồng dạng & hệ thức tích):** *(0,5đ)*
  * Xét $\triangle CMK$ và $\triangle CIN$ có:
    - $\widehat{CKM} = \widehat{CNI} = 90^\circ$;
    - $\widehat{ICN}$ là góc chung.
  * Suy ra $\triangle CMK \backsim \triangle CIN$ (g-g) *(0,25đ)*.
  * Do đó $\dfrac{CM}{CI} = \dfrac{CK}{CN} \implies CM \cdot CN = CK \cdot CI$ (đpcm) *(0,25đ)*.

---

## c) Chứng minh $M$ là tâm đường tròn nội tiếp tam giác $HKN$ *(1,0 điểm)*
* **Bước 1 (Chứng minh $HM$ là tia phân giác trong của $\widehat{KHN}$):** *(0,4đ)*
  * Tứ giác $DNMH$ nội tiếp (theo câu a) $\implies \widehat{MHN} = \widehat{MDN}$ (hai góc nội tiếp cùng chắn cung $MN$).
  * Xét tứ giác $CKMH$ có $\widehat{CKM} = \widehat{CHM} = 90^\circ$ (hai đỉnh $K, H$ đối nhau có tổng $180^\circ$) $\implies$ tứ giác $CKMH$ nội tiếp đường tròn đường kính $CM$.
  * Suy ra $\widehat{MHK} = \widehat{MCK}$ (hai góc nội tiếp cùng chắn cung $MK$).
  * Mặt khác, trong hai tam giác vuông $\triangle DKI$ (vuông tại $K$) và $\triangle CNI$ (vuông tại $N$), ta có $\widehat{MDN} = \widehat{KDI} = 90^\circ - \widehat{CID}$ và $\widehat{MCK} = \widehat{NCI} = 90^\circ - \widehat{CID}$, suy ra $\widehat{MDN} = \widehat{MCK}$.
  * Từ đó $\widehat{MHN} = \widehat{MHK}$. Kết hợp $K, N$ nằm về hai phía của đường thẳng $HI$ (vì $\triangle CDI$ nhọn) nên tia $HM$ là tia phân giác trong của $\widehat{KHN}$.

* **Bước 2 (Chứng minh $KM$ là tia phân giác trong của $\widehat{HKN}$):** *(0,4đ)*
  * Trong tứ giác nội tiếp $CKMH$ (đã chứng minh ở trên): $\widehat{MKH} = \widehat{MCH}$ (hai góc nội tiếp cùng chắn cung $MH$).
  * Xét tứ giác $INMK$ có $\widehat{INM} = \widehat{IKM} = 90^\circ$ $\implies$ tứ giác $INMK$ nội tiếp đường tròn đường kính $IM$.
  * Suy ra $\widehat{MKN} = \widehat{MIN}$ (hai góc nội tiếp cùng chắn cung $MN$).
  * Mặt khác, trong hai tam giác vuông $\triangle CND$ (vuông tại $N$) và $\triangle IHD$ (vuông tại $H$), ta có $\widehat{MCH} = \widehat{NCD} = 90^\circ - \widehat{CDI}$ và $\widehat{MIN} = \widehat{HID} = 90^\circ - \widehat{CDI}$, suy ra $\widehat{MCH} = \widehat{MIN}$.
  * Từ đó $\widehat{MKH} = \widehat{MKN}$. Kết hợp $H, N$ nằm về hai phía của đường thẳng $DK$ nên tia $KM$ là tia phân giác trong của $\widehat{HKN}$.

* **Bước 3 (Kết luận):** *(0,2đ)*
  * Trong $\triangle HKN$, hai đường phân giác trong $HM$ và $KM$ cắt nhau tại $M$.
  * Vậy $M$ là tâm của đường tròn nội tiếp $\triangle HKN$ (đpcm).
