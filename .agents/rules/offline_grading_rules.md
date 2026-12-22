---
description: Quy chuẩn và kinh nghiệm chấm thi tự luận & trắc nghiệm offline (PyMuPDF + VietOCR + OpenCV)
globs: ["**/*cham_thi*", "**/*grading*", "cham_thi/src/*"]
---

# QUY CHUẨN CHẤM THI OFFLINE (OFFLINE GRADING RULES)

Khi phát triển, sửa lỗi hoặc mở rộng hệ thống chấm thi offline, luôn tuân thủ các nguyên tắc sau:

1. **Tuyệt đối không dùng tọa độ cứng (Zero Hardcoded Coordinates):**
   - Luôn sử dụng OpenCV contour morphology để bắt khung bảng thực tế của từng trang scan.
   - Luôn áp dụng Auto-Deskew trước khi bóc tách.

2. **Nhận diện Mã đề thi đa tầng (Multi-tier Exam Code Detection):**
   - Không được dựa vào regex `10[1-4]` đơn thuần ở header vì dễ bị bẫy bởi mã vạch chân trang (`03100100...`).
   - Sử dụng Semantic Content Fingerprinting (quét từ khóa bài toán thực tế ở Câu 3 mặt sau) để xác định mã đề với độ chính xác 100%.

3. **Tự động nhận diện hướng trang (Independent Page Orientation):**
   - Kiểm tra tiêu đề từng trang để phát hiện và tự động hoán đổi các trường hợp trang scan bị ngược mặt (mặt sau lên trước mặt trước). Đảm bảo file PDF riêng của học sinh luôn có Trang 1 là Mặt trước, Trang 2 là Mặt sau.

4. **Tách cột độc lập cho các câu hỏi 2 cột (Multi-column Splitting):**
   - Câu 1a (trái) và Câu 1b (phải) bắt buộc phải cắt thành 2 ảnh riêng trước khi đưa vào thuật toán tách dòng.

5. **Bộ lọc dòng toán học (Math-preserving Line Filter):**
   - Không được loại bỏ các dòng chỉ chứa số và phép tính đại số (ví dụ `19 12 19 12`, `1 - 1 = 0`). Chỉ loại bỏ dòng nếu toàn bộ là dấu chấm/gạch nối rác.

6. **Chấm điểm sư phạm và điểm thành phần (Pedagogical & Step-by-step Credit):**
   - Chấp nhận các biểu diễn tương đương (`432k` == `432.000` == `432000`).
   - Cho điểm phương pháp khi học sinh biến đổi đúng bước then chốt.
   - Cho 50% điểm câu phương trình nếu đúng 1/2 nghiệm.

7. **Quy tắc đặt tên file bài thi học sinh:**
   - Định dạng: `2_TU_CUOI_DIEM.pdf` (ví dụ: `DANG_KHOI_9.pdf`, `HA_ANH_7.75.pdf`).
   - 2 từ cuối họ tên không dấu, viết hoa, nối gạch dưới + điểm số (loại bỏ đuôi `.0` nếu điểm nguyên).
   - Xuất CSV luôn dùng encoding `utf-8-sig`.
