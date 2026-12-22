"""
================================================================================
EXCEL REVIEW & EXPORT ENGINE FOR OFFLINE EXAM GRADING SYSTEM
Quản lý xuất bảng so sánh OCR vs Barem và đọc dữ liệu phê duyệt từ giáo viên
================================================================================
"""

import os
import csv
import json
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

class ExcelReviewManager:
    """Quản lý tạo bảng đối chiếu OCR vs Barem và nạp kết quả sau duyệt từ file Excel."""

    def __init__(self):
        # Bộ màu sắc giao diện hiện đại (Modern Educational Theme)
        self.navy_header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid") # Info header
        self.green_header_fill = PatternFill(start_color="196F3D", end_color="196F3D", fill_type="solid") # TN header
        self.purple_header_fill = PatternFill(start_color="5B2C6F", end_color="5B2C6F", fill_type="solid") # TL header
        self.maroon_header_fill = PatternFill(start_color="78281F", end_color="78281F", fill_type="solid") # Summary header
        
        # Màu ô duyệt có thể chỉnh sửa
        self.edit_header_fill = PatternFill(start_color="B9770E", end_color="B9770E", fill_type="solid") # Cột cần duyệt
        self.edit_cell_fill = PatternFill(start_color="FEF9E7", end_color="FEF9E7", fill_type="solid") # Vàng nhạt dễ nhận biết

        self.zebra_even_fill = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")
        self.zebra_odd_fill = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")

        self.thin_border = Border(
            left=Side(style='thin', color='D0D3D4'),
            right=Side(style='thin', color='D0D3D4'),
            top=Side(style='thin', color='D0D3D4'),
            bottom=Side(style='thin', color='D0D3D4')
        )

        self.font_header = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
        self.font_title = Font(name="Segoe UI", size=15, bold=True, color="1F4E79")
        self.font_subtitle = Font(name="Segoe UI", size=10, italic=True, color="566573")
        self.font_data = Font(name="Segoe UI", size=10, color="17202A")
        self.font_bold = Font(name="Segoe UI", size=10, bold=True, color="17202A")
        self.font_highlight = Font(name="Segoe UI", size=11, bold=True, color="922B21")

    def export_review_excel(self, excel_path: str, exam_info: dict, scoring_matrix: dict, review_records: list):
        """
        Xuất file Excel đối chiếu chi tiết OCR vs Barem cho giáo viên duyệt.
        Bao gồm 3 sheet:
        1. BangDuyet_ChiTiet: Bảng so sánh từng câu OCR vs Barem + điểm đề xuất & điểm duyệt.
        2. Barem_Chuan: Bảng tra cứu đáp án trắc nghiệm và lời giải tự luận 4 mã đề.
        3. Huong_Dan_Duyet: Hướng dẫn các bước duyệt bài và lệnh xuất PDF.
        """
        wb = openpyxl.Workbook()
        
        # Thu thập tất cả các mã câu hỏi tự luận xuất hiện trong đề
        essay_keys = []
        for code, matrix in scoring_matrix.items():
            for ek in matrix.get("essay", {}).keys():
                if ek not in essay_keys:
                    essay_keys.append(ek)
        essay_keys.sort()

        # -------------------------------------------------------------
        # SHEET 1: BẢNG ĐỐI CHIẾU VÀ DUYỆT CHI TIẾT
        # -------------------------------------------------------------
        ws1 = wb.active
        ws1.title = "BangDuyet_ChiTiet"
        ws1.views.sheetView[0].showGridLines = True

        # Tiêu đề Header Banner
        subject = exam_info.get("subject", "Toán")
        period = exam_info.get("period", "")
        topic = exam_info.get("topic", "")
        ws1.merge_cells("A1:K1")
        ws1["A1"] = f"BẢNG ĐỐI CHIẾU OCR & DUYỆT ĐIỂM CHẤM BÀI - {subject.upper()} ({period})"
        ws1["A1"].font = self.font_title
        ws1["A1"].alignment = Alignment(vertical="center")

        ws1.merge_cells("A2:K2")
        now_str = datetime.now().strftime("%d/%m/%Y %H:%M")
        ws1["A2"] = f"Chủ đề: {topic} | Thời gian quét OCR: {now_str} | Giáo viên có thể sửa trực tiếp cột 'Họ và tên', 'Điểm Duyệt' và 'Lời Phê Duyệt'"
        ws1["A2"].font = self.font_subtitle
        ws1["A2"].alignment = Alignment(vertical="center")

        ws1.row_dimensions[1].height = 28
        ws1.row_dimensions[2].height = 20
        ws1.row_dimensions[4].height = 32

        # Định nghĩa các cột
        # Cột cố định thông tin
        cols_def = [
            ("STT", self.navy_header_fill, 6, "center"),
            ("Họ và tên", self.navy_header_fill, 24, "left"),
            ("Mã đề", self.navy_header_fill, 10, "center"),
            ("Trang trước", self.navy_header_fill, 12, "center"),
            ("Trang sau", self.navy_header_fill, 12, "center"),
            # Trắc nghiệm
            ("TN_Bài làm (OCR)", self.green_header_fill, 25, "left"),
            ("TN_Barem", self.green_header_fill, 25, "left"),
            ("TN_Chi tiết chấm", self.green_header_fill, 26, "left"),
            ("Điểm TN (Gợi ý)", self.green_header_fill, 15, "center"),
            ("Điểm TN (Duyệt)", self.edit_header_fill, 15, "center"),
        ]

        # Cột động cho từng câu tự luận
        for ek in essay_keys:
            name_clean = ek.replace("_", " ").upper()
            cols_def.append((f"[{name_clean}] OCR Bài Làm", self.purple_header_fill, 38, "left"))
            cols_def.append((f"[{name_clean}] Barem Đáp Án", self.purple_header_fill, 38, "left"))
            cols_def.append((f"[{name_clean}] Điểm Gợi Ý", self.purple_header_fill, 15, "center"))
            cols_def.append((f"[{name_clean}] Điểm Duyệt", self.edit_header_fill, 15, "center"))
            cols_def.append((f"[{name_clean}] Ghi Chú / Lỗi", self.purple_header_fill, 22, "left"))

        # Cột tổng kết và duyệt
        cols_def.extend([
            ("Tổng TL (Gợi ý)", self.maroon_header_fill, 15, "center"),
            ("Tổng TL (Duyệt)", self.edit_header_fill, 15, "center"),
            ("TỔNG ĐIỂM DỰ KIẾN (10)", self.maroon_header_fill, 20, "center"),
            ("TỔNG ĐIỂM DUYỆT (10)", self.edit_header_fill, 20, "center"),
            ("Lời phê đề xuất", self.maroon_header_fill, 35, "left"),
            ("Lời phê duyệt", self.edit_header_fill, 35, "left"),
            ("Ghi chú chung", self.maroon_header_fill, 25, "left"),
            ("Trạng thái", self.maroon_header_fill, 14, "center")
        ])

        # Ghi Header dòng 4
        header_row = 4
        col_name_to_idx = {}
        for c_idx, (col_name, fill_color, col_width, _) in enumerate(cols_def, start=1):
            cell = ws1.cell(row=header_row, column=c_idx, value=col_name)
            cell.font = self.font_header
            cell.fill = fill_color
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = self.thin_border
            ws1.column_dimensions[get_column_letter(c_idx)].width = col_width
            col_name_to_idx[col_name] = c_idx

        # Ghi dữ liệu học sinh bắt đầu từ dòng 5
        start_row = 5
        for r_idx, rec in enumerate(review_records, start=start_row):
            ws1.row_dimensions[r_idx].height = 55 # Chiều cao thoáng để xem chữ OCR
            row_fill = self.zebra_even_fill if (r_idx % 2 == 0) else self.zebra_odd_fill

            # 1. Cột thông tin cơ bản
            ws1.cell(row=r_idx, column=col_name_to_idx["STT"], value=rec.get("stt", r_idx - start_row + 1)).alignment = Alignment(horizontal="center", vertical="center")
            name_cell = ws1.cell(row=r_idx, column=col_name_to_idx["Họ và tên"], value=rec.get("name", ""))
            name_cell.font = self.font_bold
            name_cell.alignment = Alignment(horizontal="left", vertical="center")

            ws1.cell(row=r_idx, column=col_name_to_idx["Mã đề"], value=rec.get("ma_de", "")).alignment = Alignment(horizontal="center", vertical="center")
            ws1.cell(row=r_idx, column=col_name_to_idx["Trang trước"], value=rec.get("front_page", "")).alignment = Alignment(horizontal="center", vertical="center")
            ws1.cell(row=r_idx, column=col_name_to_idx["Trang sau"], value=rec.get("back_page", "")).alignment = Alignment(horizontal="center", vertical="center")

            # 2. Cột trắc nghiệm
            ws1.cell(row=r_idx, column=col_name_to_idx["TN_Bài làm (OCR)"], value=rec.get("tn_student_str", "")).alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            ws1.cell(row=r_idx, column=col_name_to_idx["TN_Barem"], value=rec.get("tn_rubric_str", "")).alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            ws1.cell(row=r_idx, column=col_name_to_idx["TN_Chi tiết chấm"], value=rec.get("tn_details_str", "")).alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

            mcq_sugg = rec.get("mcq_score", 0.0)
            c_tn_sugg = ws1.cell(row=r_idx, column=col_name_to_idx["Điểm TN (Gợi ý)"], value=mcq_sugg)
            c_tn_sugg.alignment = Alignment(horizontal="center", vertical="center")
            c_tn_sugg.number_format = "0.00"

            c_tn_duyet = ws1.cell(row=r_idx, column=col_name_to_idx["Điểm TN (Duyệt)"], value=rec.get("mcq_score_duyet", mcq_sugg))
            c_tn_duyet.alignment = Alignment(horizontal="center", vertical="center")
            c_tn_duyet.font = self.font_bold
            c_tn_duyet.fill = self.edit_cell_fill
            c_tn_duyet.number_format = "0.00"

            # 3. Cột tự luận động
            essay_duyet_col_letters = []
            essay_details = rec.get("essay_details", {})
            for ek in essay_keys:
                name_clean = ek.replace("_", " ").upper()
                edata = essay_details.get(ek, {})
                
                # Text OCR
                c_ocr = ws1.cell(row=r_idx, column=col_name_to_idx[f"[{name_clean}] OCR Bài Làm"], value=edata.get("ocr_text", ""))
                c_ocr.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

                # Barem
                c_bar = ws1.cell(row=r_idx, column=col_name_to_idx[f"[{name_clean}] Barem Đáp Án"], value=edata.get("rubric_str", ""))
                c_bar.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

                # Điểm gợi ý
                sugg_sc = edata.get("awarded_score", 0.0)
                c_sc_sugg = ws1.cell(row=r_idx, column=col_name_to_idx[f"[{name_clean}] Điểm Gợi Ý"], value=sugg_sc)
                c_sc_sugg.alignment = Alignment(horizontal="center", vertical="center")
                c_sc_sugg.number_format = "0.00"

                # Điểm duyệt
                duyet_sc = edata.get("duyet_score", sugg_sc)
                duyet_col_idx = col_name_to_idx[f"[{name_clean}] Điểm Duyệt"]
                c_sc_duyet = ws1.cell(row=r_idx, column=duyet_col_idx, value=duyet_sc)
                c_sc_duyet.alignment = Alignment(horizontal="center", vertical="center")
                c_sc_duyet.font = self.font_bold
                c_sc_duyet.fill = self.edit_cell_fill
                c_sc_duyet.number_format = "0.00"
                essay_duyet_col_letters.append(get_column_letter(duyet_col_idx) + str(r_idx))

                # Ghi chú
                c_note = ws1.cell(row=r_idx, column=col_name_to_idx[f"[{name_clean}] Ghi Chú / Lỗi"], value=edata.get("status", ""))
                c_note.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

            # 4. Cột tổng hợp & phê duyệt
            essay_total_sugg = rec.get("essay_total_score", 0.0)
            c_tl_sugg = ws1.cell(row=r_idx, column=col_name_to_idx["Tổng TL (Gợi ý)"], value=round(essay_total_sugg, 2))
            c_tl_sugg.alignment = Alignment(horizontal="center", vertical="center")
            c_tl_sugg.number_format = "0.00"

            # Tổng TL Duyệt (Dùng công thức SUM các ô điểm duyệt tự luận)
            c_tl_duyet = ws1.cell(row=r_idx, column=col_name_to_idx["Tổng TL (Duyệt)"])
            if essay_duyet_col_letters:
                c_tl_duyet.value = f"=SUM({','.join(essay_duyet_col_letters)})"
            else:
                c_tl_duyet.value = essay_total_sugg
            c_tl_duyet.alignment = Alignment(horizontal="center", vertical="center")
            c_tl_duyet.font = self.font_bold
            c_tl_duyet.fill = self.edit_cell_fill
            c_tl_duyet.number_format = "0.00"

            # Tổng điểm dự kiến (10)
            total_sugg = rec.get("total_score", 0.0)
            c_tot_sugg = ws1.cell(row=r_idx, column=col_name_to_idx["TỔNG ĐIỂM DỰ KIẾN (10)"], value=round(total_sugg, 2))
            c_tot_sugg.alignment = Alignment(horizontal="center", vertical="center")
            c_tot_sugg.font = self.font_bold
            c_tot_sugg.number_format = "0.00"

            # TỔNG ĐIỂM DUYỆT (10) (Công thức: =Điểm TN Duyệt + Tổng TL Duyệt)
            tn_duyet_addr = get_column_letter(col_name_to_idx["Điểm TN (Duyệt)"]) + str(r_idx)
            tl_duyet_addr = get_column_letter(col_name_to_idx["Tổng TL (Duyệt)"]) + str(r_idx)
            c_tot_duyet = ws1.cell(row=r_idx, column=col_name_to_idx["TỔNG ĐIỂM DUYỆT (10)"], value=f"={tn_duyet_addr}+{tl_duyet_addr}")
            c_tot_duyet.alignment = Alignment(horizontal="center", vertical="center")
            c_tot_duyet.font = self.font_highlight
            c_tot_duyet.fill = self.edit_cell_fill
            c_tot_duyet.number_format = "0.00"

            # Lời phê đề xuất
            sugg_comment = rec.get("comment", "")
            c_comm_sugg = ws1.cell(row=r_idx, column=col_name_to_idx["Lời phê đề xuất"], value=sugg_comment)
            c_comm_sugg.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

            # Lời phê duyệt
            c_comm_duyet = ws1.cell(row=r_idx, column=col_name_to_idx["Lời phê duyệt"], value=rec.get("comment_duyet", sugg_comment))
            c_comm_duyet.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            c_comm_duyet.fill = self.edit_cell_fill

            # Ghi chú chung
            c_err = ws1.cell(row=r_idx, column=col_name_to_idx["Ghi chú chung"], value=rec.get("note_str", ""))
            c_err.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

            # Trạng thái duyệt
            c_stat = ws1.cell(row=r_idx, column=col_name_to_idx["Trạng thái"], value=rec.get("status", "CHỜ DUYỆT"))
            c_stat.alignment = Alignment(horizontal="center", vertical="center")
            c_stat.font = self.font_bold

            # Định dạng border và font cho toàn bộ dòng dữ liệu
            for c_i in range(1, len(cols_def) + 1):
                cur_c = ws1.cell(row=r_idx, column=c_i)
                cur_c.border = self.thin_border
                if not cur_c.fill.start_color.rgb:
                    cur_c.fill = row_fill
                if not cur_c.font.name:
                    cur_c.font = self.font_data

        # Cố định hàng Header (Freeze Panes) tại dòng 5, cột C
        ws1.freeze_panes = "C5"

        # -------------------------------------------------------------
        # SHEET 2: BẢNG BAREM ĐÁP ÁN CHUẨN (TRA CỨU NHANH)
        # -------------------------------------------------------------
        ws2 = wb.create_sheet(title="Barem_Chuan")
        ws2.views.sheetView[0].showGridLines = True

        ws2.merge_cells("A1:G1")
        ws2["A1"] = f"BAREM ĐÁP ÁN & THANG ĐIỂM CHUẨN - {subject.upper()}"
        ws2["A1"].font = self.font_title
        ws2["A1"].alignment = Alignment(vertical="center")

        ws2.cell(row=3, column=1, value="I. ĐÁP ÁN TRẮC NGHIỆM (4 MÃ ĐỀ)").font = self.font_highlight

        # Bảng trắc nghiệm 4 mã đề
        mcq_headers = ["Câu hỏi"] + [f"Mã đề {code}" for code in sorted(scoring_matrix.keys())] + ["Điểm/câu"]
        for c_i, h_name in enumerate(mcq_headers, start=1):
            cell = ws2.cell(row=4, column=c_i, value=h_name)
            cell.font = self.font_header
            cell.fill = self.green_header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = self.thin_border
            ws2.column_dimensions[get_column_letter(c_i)].width = 14

        sample_code = list(scoring_matrix.keys())[0] if scoring_matrix else ""
        num_mcq = len(scoring_matrix.get(sample_code, {}).get("mcq", {}).get("answers", {}))
        cur_r = 5
        for q_i in range(1, num_mcq + 1):
            ws2.cell(row=cur_r, column=1, value=f"Câu {q_i}").alignment = Alignment(horizontal="center", vertical="center")
            for c_i, code in enumerate(sorted(scoring_matrix.keys()), start=2):
                ans = scoring_matrix.get(code, {}).get("mcq", {}).get("answers", {}).get(str(q_i), "")
                c = ws2.cell(row=cur_r, column=c_i, value=ans)
                c.alignment = Alignment(horizontal="center", vertical="center")
                c.font = self.font_bold
            score_per_q = scoring_matrix.get(sample_code, {}).get("mcq", {}).get("score_per_question", 0.5)
            ws2.cell(row=cur_r, column=len(mcq_headers), value=score_per_q).alignment = Alignment(horizontal="center", vertical="center")
            for col_x in range(1, len(mcq_headers) + 1):
                ws2.cell(row=cur_r, column=col_x).border = self.thin_border
            cur_r += 1

        cur_r += 2
        ws2.cell(row=cur_r, column=1, value="II. HƯỚNG DẪN CHẤM & ĐÁP ÁN TỰ LUẬN").font = self.font_highlight
        cur_r += 1

        tl_headers = ["Mã đề", "Câu hỏi", "Điểm tối đa", "Kết quả / Đáp số", "Hướng dẫn giải chi tiết"]
        tl_widths = [12, 14, 14, 30, 65]
        for c_i, (h_name, w) in enumerate(zip(tl_headers, tl_widths), start=1):
            cell = ws2.cell(row=cur_r, column=c_i, value=h_name)
            cell.font = self.font_header
            cell.fill = self.purple_header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = self.thin_border
            ws2.column_dimensions[get_column_letter(c_i)].width = w

        cur_r += 1
        for code in sorted(scoring_matrix.keys()):
            essay_rubric = scoring_matrix.get(code, {}).get("essay", {})
            for ek, ed in essay_rubric.items():
                ws2.row_dimensions[cur_r].height = 36
                res_val = ed.get("result") or ed.get("results") or ""
                if isinstance(res_val, list):
                    res_str = "; ".join(str(x) for x in res_val)
                else:
                    res_str = str(res_val)

                ws2.cell(row=cur_r, column=1, value=code).alignment = Alignment(horizontal="center", vertical="center")
                ws2.cell(row=cur_r, column=2, value=ek.replace("_", " ").upper()).alignment = Alignment(horizontal="center", vertical="center")
                ws2.cell(row=cur_r, column=3, value=ed.get("max_score", 0.0)).alignment = Alignment(horizontal="center", vertical="center")
                c_res = ws2.cell(row=cur_r, column=4, value=res_str)
                c_res.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
                c_res.font = self.font_bold
                c_desc = ws2.cell(row=cur_r, column=5, value=ed.get("description", ""))
                c_desc.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)

                for col_x in range(1, 6):
                    ws2.cell(row=cur_r, column=col_x).border = self.thin_border
                cur_r += 1

        # -------------------------------------------------------------
        # SHEET 3: HƯỚNG DẪN QUY TRÌNH DUYỆT
        # -------------------------------------------------------------
        ws3 = wb.create_sheet(title="Huong_Dan_Duyet")
        ws3.views.sheetView[0].showGridLines = True
        ws3.column_dimensions["A"].width = 6
        ws3.column_dimensions["B"].width = 80

        ws3.merge_cells("A1:B1")
        ws3["A1"] = "HƯỚNG DẪN DUYỆT BÀI THI & XUẤT FILE PDF CHÍNH THỨC"
        ws3["A1"].font = self.font_title
        ws3["A1"].alignment = Alignment(vertical="center")

        instructions = [
            ("Bước 1", "Mở Sheet 'BangDuyet_ChiTiet' để kiểm tra kết quả nhận diện chữ viết tay OCR của học sinh."),
            ("Bước 2", "So sánh đối chiếu cột '[CÂU...] OCR Bài Làm' với cột '[CÂU...] Barem Đáp Án' ngay bên cạnh."),
            ("Bước 3", "Nếu muốn chấm lại hoặc cho điểm linh hoạt theo bài làm thực tế, thầy/cô sửa số điểm ở các cột màu vàng: '[CÂU...] Điểm Duyệt' hoặc 'Điểm TN (Duyệt)'."),
            ("Bước 4", "Thầy/cô có thể sửa lại Họ và tên học sinh (nếu ảnh chụp bị mờ quét nhầm tên) hoặc sửa Lời phê duyệt."),
            ("Bước 5", "Nhấn phím Ctrl + S trên bàn phím để lưu file Excel này."),
            ("Bước 6", "Chạy lệnh sau tại cửa sổ dòng lệnh để hệ thống tiến hành dập điểm đỏ và xuất toàn bộ file PDF:"),
            ("Lệnh chạy", f"python cham_thi_offline.py --buoi \"{os.path.dirname(os.path.dirname(excel_path))}\" --apply")
        ]

        for i, (step, desc) in enumerate(instructions, start=3):
            ws3.row_dimensions[i].height = 28
            c_step = ws3.cell(row=i, column=1, value=step)
            c_step.font = self.font_bold
            c_step.alignment = Alignment(horizontal="center", vertical="center")
            c_step.border = self.thin_border
            if "Lệnh" in step:
                c_step.fill = self.maroon_header_fill
                c_step.font = self.font_header

            c_desc = ws3.cell(row=i, column=2, value=desc)
            c_desc.font = self.font_data
            c_desc.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            c_desc.border = self.thin_border
            if "Lệnh" in step:
                c_desc.fill = self.edit_cell_fill
                c_desc.font = Font(name="Consolas", size=11, bold=True, color="922B21")

        # Lưu file Excel
        os.makedirs(os.path.dirname(excel_path), exist_ok=True)
        wb.save(excel_path)
        wb.close()
        return excel_path

    def export_review_csv(self, csv_path: str, review_records: list, essay_keys: list):
        """Xuất bản sao CSV chuẩn UTF-8 with BOM dự phòng cho giáo viên."""
        headers = [
            "STT", "Họ và tên", "Mã đề", "Trang trước", "Trang sau",
            "TN_Bài làm", "TN_Barem", "Điểm TN Gợi ý", "Điểm TN Duyệt"
        ]
        for ek in essay_keys:
            name_clean = ek.replace("_", " ").upper()
            headers.extend([
                f"[{name_clean}] OCR",
                f"[{name_clean}] Barem",
                f"[{name_clean}] Điểm Gợi Ý",
                f"[{name_clean}] Điểm Duyệt"
            ])
        headers.extend([
            "Tổng TL Gợi ý", "Tổng TL Duyệt",
            "TỔNG ĐIỂM DỰ KIẾN", "TỔNG ĐIỂM DUYỆT",
            "Lời phê đề xuất", "Lời phê duyệt", "Ghi chú", "Trạng thái"
        ])

        rows = []
        for rec in review_records:
            row = [
                rec.get("stt", ""),
                rec.get("name", ""),
                rec.get("ma_de", ""),
                rec.get("front_page", ""),
                rec.get("back_page", ""),
                rec.get("tn_student_str", ""),
                rec.get("tn_rubric_str", ""),
                rec.get("mcq_score", 0.0),
                rec.get("mcq_score_duyet", rec.get("mcq_score", 0.0))
            ]
            ed = rec.get("essay_details", {})
            for ek in essay_keys:
                eq_info = ed.get(ek, {})
                sugg = eq_info.get("awarded_score", 0.0)
                row.extend([
                    eq_info.get("ocr_text", "").replace("\n", " "),
                    eq_info.get("rubric_str", "").replace("\n", " "),
                    sugg,
                    eq_info.get("duyet_score", sugg)
                ])
            row.extend([
                rec.get("essay_total_score", 0.0),
                rec.get("essay_total_score_duyet", rec.get("essay_total_score", 0.0)),
                rec.get("total_score", 0.0),
                rec.get("total_score_duyet", rec.get("total_score", 0.0)),
                rec.get("comment", ""),
                rec.get("comment_duyet", rec.get("comment", "")),
                rec.get("note_str", ""),
                rec.get("status", "CHỜ DUYỆT")
            ])
            rows.append(row)

        os.makedirs(os.path.dirname(csv_path), exist_ok=True)
        with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)
        return csv_path

    def load_reviewed_data(self, excel_path: str, fallback_csv_path: str = None) -> list:
        """
        Nạp dữ liệu đã được giáo viên phê duyệt từ file Excel (hoặc CSV dự phòng).
        Trả về danh sách các bản ghi học sinh đã được chốt: Họ tên, Mã đề, Trang, Tổng điểm duyệt, Lời phê duyệt.
        """
        approved_records = []
        # Tự động phát hiện file nào được giáo viên chỉnh sửa sau cùng
        use_csv = False
        if fallback_csv_path and os.path.exists(fallback_csv_path):
            if not os.path.exists(excel_path):
                use_csv = True
            elif os.path.getmtime(fallback_csv_path) > os.path.getmtime(excel_path) + 1.0:
                use_csv = True

        if not use_csv and os.path.exists(excel_path):
            # Mở với data_only=True để lấy giá trị đã tính toán của công thức (nếu Excel đã lưu)
            # Mở thêm wb_formulas để đọc công thức hoặc giá trị gốc nếu chưa tính
            wb_data = openpyxl.load_workbook(excel_path, data_only=True)
            wb_formulas = openpyxl.load_workbook(excel_path, data_only=False)

            ws_data = wb_data["BangDuyet_ChiTiet"] if "BangDuyet_ChiTiet" in wb_data.sheetnames else wb_data.active
            ws_formulas = wb_formulas["BangDuyet_ChiTiet"] if "BangDuyet_ChiTiet" in wb_formulas.sheetnames else wb_formulas.active

            # Tìm dòng header (thường là dòng 4)
            header_row = 4
            headers = {}
            for col_idx in range(1, ws_data.max_column + 1):
                val = ws_data.cell(row=header_row, column=col_idx).value
                if val:
                    headers[str(val).strip()] = col_idx

            for row_idx in range(header_row + 1, ws_data.max_row + 1):
                name_val = ws_data.cell(row=row_idx, column=headers.get("Họ và tên", 2)).value
                if not name_val:
                    continue

                stt_val = ws_data.cell(row=row_idx, column=headers.get("STT", 1)).value
                ma_de_val = str(ws_data.cell(row=row_idx, column=headers.get("Mã đề", 3)).value or "").strip()
                front_p = ws_data.cell(row=row_idx, column=headers.get("Trang trước", 4)).value
                back_p = ws_data.cell(row=row_idx, column=headers.get("Trang sau", 5)).value

                # Điểm TN Duyệt
                tn_col = headers.get("Điểm TN (Duyệt)") or headers.get("Điểm TN (Gợi ý)")
                tn_val = ws_data.cell(row=row_idx, column=tn_col).value if tn_col else 0.0
                try:
                    tn_score = float(tn_val)
                except (ValueError, TypeError):
                    tn_score = 0.0

                # Duyệt qua các cột điểm tự luận duyệt
                essay_duyet_sum = 0.0
                for h_name, c_idx in headers.items():
                    if "Điểm Duyệt" in h_name and "TN" not in h_name and "TỔNG" not in h_name:
                        val = ws_data.cell(row=row_idx, column=c_idx).value
                        try:
                            essay_duyet_sum += float(val)
                        except (ValueError, TypeError):
                            pass

                # Tổng điểm duyệt cuối cùng
                tot_col = headers.get("TỔNG ĐIỂM DUYỆT (10)")
                final_score = None
                if tot_col:
                    raw_val = ws_data.cell(row=row_idx, column=tot_col).value
                    if raw_val is not None:
                        try:
                            final_score = float(raw_val)
                        except (ValueError, TypeError):
                            pass

                # Nếu ô tổng điểm duyệt là công thức chưa được Excel tính (None), tự động tính bằng TN + Tổng TL
                if final_score is None:
                    final_score = round(tn_score + essay_duyet_sum, 2)
                    if final_score == 0.0:
                        # Fallback về điểm dự kiến
                        pred_col = headers.get("TỔNG ĐIỂM DỰ KIẾN (10)")
                        if pred_col:
                            try:
                                final_score = float(ws_data.cell(row=row_idx, column=pred_col).value or 0.0)
                            except (ValueError, TypeError):
                                pass

                final_score = min(10.0, max(0.0, round(final_score, 2)))

                # Lời phê duyệt
                comm_col = headers.get("Lời phê duyệt") or headers.get("Lời phê đề xuất")
                comment_val = str(ws_data.cell(row=row_idx, column=comm_col).value or "").strip()
                if not comment_val:
                    comm_col_sugg = headers.get("Lời phê đề xuất")
                    comment_val = str(ws_data.cell(row=row_idx, column=comm_col_sugg).value or "").strip()

                note_col = headers.get("Ghi chú chung")
                note_val = str(ws_data.cell(row=row_idx, column=note_col).value or "").strip() if note_col else ""

                approved_records.append({
                    "stt": int(stt_val or len(approved_records) + 1),
                    "name": str(name_val).strip(),
                    "ma_de": ma_de_val,
                    "front_page": int(front_p or 1),
                    "back_page": int(back_p or 2),
                    "mcq_score": tn_score,
                    "essay_score": round(essay_duyet_sum, 2),
                    "final_score": final_score,
                    "comment": comment_val,
                    "notes": note_val
                })

            wb_data.close()
            wb_formulas.close()

        elif fallback_csv_path and os.path.exists(fallback_csv_path):
            with open(fallback_csv_path, "r", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    name_val = r.get("Họ và tên")
                    if not name_val:
                        continue
                    tot_val = r.get("TỔNG ĐIỂM DUYỆT") or r.get("TỔNG ĐIỂM DỰ KIẾN") or "0.0"
                    try:
                        sc = float(tot_val)
                    except ValueError:
                        sc = 0.0
                    comm = r.get("Lời phê duyệt") or r.get("Lời phê đề xuất") or ""
                    approved_records.append({
                        "stt": int(r.get("STT", len(approved_records) + 1)),
                        "name": name_val.strip(),
                        "ma_de": str(r.get("Mã đề", "")).strip(),
                        "front_page": int(r.get("Trang trước", 1)),
                        "back_page": int(r.get("Trang sau", 2)),
                        "final_score": round(sc, 2),
                        "comment": comm.strip(),
                        "notes": r.get("Ghi chú", "")
                    })

        return approved_records
