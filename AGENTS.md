# HƯỚNG DẪN DỰ ÁN PHIẾU KIỂM TRA ĐỊNH KỲ THCS (AGENTS.MD)

Kho lưu trữ chuyên dụng biên soạn Phiếu Kiểm Tra Định Kỳ môn Toán THCS (Lớp 6, 7, 8, 9).

---

## 🔄 QUY TRÌNH 3 BƯỚC BIÊN SOẠN PHIẾU KIỂM TRA ĐỊNH KỲ (BẮT BUỘC TUÂN THỦ)

Mỗi khi nhận yêu cầu làm phiếu kiểm tra cho bất kỳ tuần/buổi nào, Agent **bắt buộc thực hiện tuần tự theo đúng 3 bước**, không đốt cháy giai đoạn:

### 📌 BƯỚC 1: TẠO KẾ HOẠCH BUỔI / TUẦN (PLANNING & APPROVAL)
1. Tạo thư mục làm việc: `LOP<K>/1_GHK_1/TUAN_<X>/buoi_<Y>/` (hoặc `LOP<K>/1_GHK_1/TUAN_<X>/`).
2. Sao chép `ex_test.sty` vào thư mục để phục vụ biên dịch.
3. Soạn file `KE_HOACH_TUAN_<X>_BUOI_<Y>.md`:
   - Xác định chủ đề SGK (Kết nối tri thức / Cánh diều).
   - Thiết lập ma trận đề chuẩn 10 điểm (10 câu trả lời ngắn + 4 câu tự luận).
   - Chi tiết hóa số liệu toán học chuẩn xác, nghiệm nguyên đẹp cho cả 4 mã đề tương đương ($101, 102, 103, 104$).
4. **Trình bản kế hoạch cho Thầy duyệt trước khi bắt đầu tạo code.**

### 📌 BƯỚC 2: TẠO ĐỀ & XUẤT FILE PDF (GENERATION & COMPILATION)
1. Sau khi Thầy duyệt kế hoạch, tạo script Python `generate_tuan<X>_buoi<Y>.py` để sinh file `.tex`.
2. Áp dụng chuẩn thiết kế tối ưu mới:
   - Header 1 dòng duy nhất (bỏ chủ đề, thời gian, khung họ tên riêng).
   - Bảng Điểm & Nhận xét cao `\rule{0pt}{1.8cm}`.
   - Bỏ toàn bộ phân cách: bỏ bảng điền đáp án, bỏ "Phần I/II", bỏ nhãn thể loại ("Bài toán thực tế", "Bài toán nâng cao").
   - 10 câu ngắn dùng `\shortans` với `\SAOPTN{widthSA=3.2,heightSA=0.62}`.
   - Ghép trực tiếp số câu + số điểm vào đầu khung đề bài (Câu 13, Câu 14).
3. Biên dịch bằng `pdflatex -interaction=nonstopmode` để kiểm tra cú pháp và xuất file PDF sơ bộ.

### 📌 BƯỚC 3: DÃN DÒNG ĐỂ KÍN TỜ GIẤY & HOÀN THIỆN ĐÁP ÁN (AUTO-FILL & POLISH)
1. **Dãn dòng làm bài sát đáy giấy:**
   - Dùng thông số dòng kẻ chuẩn: `\baselineskip=18.5pt`, `\vspace{1.0mm}` trước, `\vspace{0.6mm}` sau.
   - Trang 1: Tinh chỉnh Câu 11 đạt **`\oBaiTap[8]`** và giãn cách các câu ngắn để lấp kín sát lề dưới Trang 1.
   - Trang 2: Tinh chỉnh Câu 12 (**`\oBaiTap[5]`**), Câu 13 (**`\dongke{11}`**), Câu 14 (**`\dongke{7}`**) để lấp kín sát lề dưới Trang 2.
2. **Kiểm tra số trang tuyệt đối:**
   - Biên dịch lại và kiểm tra bằng `pypdf`: **Bắt buộc chính xác 8 trang PDF** cho 4 mã đề ($101, 102, 103, 104$). Tuyệt đối không để xảy ra tràn sang trang thứ 9 hoặc thiếu trang.
3. **Hoàn thiện file Đáp án & Thang điểm (`DAP_AN_VA_THANG_DIEM.md`):**
   - Bảng đáp án 10 câu trả lời ngắn của cả 4 mã đề.
   - Lời giải chi tiết từng bước cho Câu 11, 12, 13, 14 kèm barem điểm chia nhỏ đến $0{,}25$đ.

---

## 📐 BẢNG THAM CHIẾU QUY CHUẨN KỸ THUẬT LATEX

### 1. Header 3 Cột (`Họ & Tên:` | `Mã HS:` 4 ô | `<MÃ> - 1/2`) & Footer Đỉnh/Đáy Trang (Bắt Buộc Dùng Cho Cả Trang 1 & Trang 2)
* **Thiết lập trang & Footer (`fancyhdr`):** Dùng `\usepackage[top=0.6cm, bottom=1.05cm, footskip=0.52cm, left=0.6cm, right=0.6cm]{geometry}` và `\usepackage{fancyhdr}` để đưa dòng `TOÁN <K> - TUẦN <X> - BUỔI <Y>` vào **footer chính giữa đáy trang**:
  ```latex
  \pagestyle{fancy}
  \fancyhf{}
  \renewcommand{\headrulewidth}{0pt}
  \renewcommand{\footrulewidth}{0pt}
  \fancyfoot[C]{\small\textbf{TOÁN <K> - TUẦN <X> - BUỔI <Y>}}
  ```
* **Macro 4 ô `Mã HS:`** (`2,6 cm | 1,1 cm | 1,1 cm | 1,8 cm`, cao `7,8 mm`, tương ứng `TLTT | 14 | 05 | 2013`):
  ```latex
  \newcommand{\oMaHS}{%
    \begin{tikzpicture}[baseline=-0.35em]
      \draw[line width=0.65pt] (0,-0.36) rectangle (6.6,0.42);
      \draw[line width=0.55pt] (2.6,-0.36) -- (2.6,0.42);
      \draw[line width=0.55pt] (3.7,-0.36) -- (3.7,0.42);
      \draw[line width=0.55pt] (4.8,-0.36) -- (4.8,0.42);
    \end{tikzpicture}%
  }
  ```
* **Header đỉnh trang (`|X|c|c|`, cao `\rule[-4.2mm]{0pt}{11.4mm}`):** Cột 1 rộng rãi cho `Họ & Tên:`, cột 2 ép `Mã HS:` + 4 ô sát cột 3, cột 3 **bỏ chữ "Mã đề"** chỉ ghi số `<MÃ> - 1` (Trang 1) và `<MÃ> - 2` (Trang 2):
  ```latex
  % Trang 1:
  \noindent
  \begin{tabularx}{\linewidth}{|X|c|c|}
  \hline
  \rule[-4.2mm]{0pt}{11.4mm}\textbf{Họ \& Tên:} & \textbf{Mã HS:}\;\oMaHS & \textbf{<MÃ> - 1} \\
  \hline
  \end{tabularx}

  % Trang 2:
  \noindent
  \begin{tabularx}{\linewidth}{|X|c|c|}
  \hline
  \rule[-4.2mm]{0pt}{11.4mm}\textbf{Họ \& Tên:} & \textbf{Mã HS:}\;\oMaHS & \textbf{<MÃ> - 2} \\
  \hline
  \end{tabularx}
  ```

### 2. Kích thước Ô Điểm số & Lời nhận xét
* Bắt buộc dùng `\rule{0pt}{1.8cm}`.

### 3. Ghép Tiêu Đề Câu Trực Tiếp Trong Khung Box
```latex
\noindent
\begin{tabularx}{\linewidth}{|X|}
\hline
\vspace{0.5mm}
\textbf{Câu 13 (2,5 điểm).} Bác An có một mảnh vườn...\par
\textbf{a) (1,25 điểm)} Tính chu vi và diện tích...\par
\textbf{b) (1,25 điểm)} Bác An dự định làm hàng rào...\par
\vspace{0.4mm}
\noindent\textit{Bài giải:}\dongke{11}
\\ \hline
\end{tabularx}
```

### 4. Thông Số Dòng Kẻ Chấm Mờ Chuẩn Viết Tay
```latex
\newcommand{\dongke}[1]{%
  \begingroup%
  \setlength{\parskip}{0pt}%
  \baselineskip=18.5pt%
  \vspace{1.0mm}%
  \foreach \i in {1,...,#1}{%
    \noindent{\color{gray!60}\dotfill}\par%
  }%
  \vspace{0.6mm}%
  \endgroup%
}
\newcommand{\oBaiTap}[3][6]{%
  \vspace{1.0mm}%
  \noindent\textbf{#2} #3\par%
  \dongke{#1}%
}
```

---

## 🤖 QUY TẮC BỔ SUNG: CHỮA CÂU HÌNH VÀ CÂU BẤT ĐẲNG THỨC BẰNG API
* Khi nhận bất kỳ đề thi nào cần soạn đề và lời giải:
  - Đối với các câu **Hình học** và **Bất đẳng thức / Cực trị phân hóa (câu điểm 9+ / 10)**:
  - **Bắt buộc sử dụng API** (qua các script gọi `APIVN_BASE_URL`, `APIVN_API_KEY` từ `.env`, model `claude-sonnet-5-5`) để tham vấn, phản biện, giải chi tiết từng bước, kiểm chứng chặt chẽ các trường hợp/điều kiện dấu bằng và xây dựng barem điểm tối ưu trước khi đưa vào bản PDF Lời giải chính thức.

---

## 🔁 QUY TẮC BẮT BUỘC: LUÔN TỰ ĐỘNG ĐỒNG BỘ GIT (`PULL` & `PUSH`)
Áp dụng cho **mọi tác vụ có tạo mới, chỉnh sửa hoặc biên dịch file** trong kho lưu trữ này (không cần chờ Thầy nhắc):
1. **Trước khi bắt đầu chỉnh sửa:** Chạy `git pull --rebase` (hoặc `git stash` $\to$ `git pull --rebase` $\to$ `git stash pop` nếu đang có thay đổi chưa commit) để luôn lấy bản mới nhất từ GitHub.
2. **Ngay sau khi hoàn thành công việc** (đã kiểm tra số trang PDF chuẩn, không lỗi biên dịch, đã dọn file tạm `.aux`/`.log`):
   - Kiểm tra nhanh `git status` đảm bảo không có file bí mật (`.env`) hoặc file tạm rác.
   - Tự động chạy tuần tự: `git add -A` $\to$ `git commit -m "<mô tả ngắn gọn, rõ ràng việc vừa hoàn thành>"` $\to$ `git pull --rebase` $\to$ `git push`.
   - Báo ngắn gọn trong câu trả lời cuối cùng (kèm mã commit ngắn) là đã đồng bộ lên GitHub thành công.
3. **Khi gặp sự cố** (xung đột merge/rebase, mất mạng hoặc file PDF bị khóa chưa ghi đè được): Dừng `push`, giữ nguyên an toàn dữ liệu và báo rõ nguyên nhân để Thầy xử lý.


