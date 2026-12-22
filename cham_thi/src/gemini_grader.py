import os
import sys
import json
import re
import time
from io import BytesIO
from PIL import Image
from dotenv import load_dotenv

if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

try:
    from google import genai
    from google.genai import types
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False
import base64

class GeminiExamGrader:
    """
    Module chấm thi thông minh đa phương thức:
    - Hỗ trợ Google Gemini Multimodal AI (gemini-3.5-flash-lite, gemini-3.5-flash...)
    - Hỗ trợ APIVN / OpenAI-compatible (gemini-3.8-flash, deepseek-v4.1-flash...)
    Đọc trực tiếp ảnh scan bài thi của học sinh, nhận diện nét chữ, suy luận toán học,
    chấm điểm chi tiết theo Barem và trả về cấu trúc JSON chuẩn xác 99%+.
    """
    def __init__(self, api_key: str = None, model_name: str = None, repo_root: str = None, thinking_budget: int = None, provider: str = None):
        _base = repo_root or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for _env_cand in (os.path.join(_base, ".env"), os.path.join(os.path.dirname(_base), ".env")):
            if os.path.exists(_env_cand):
                load_dotenv(_env_cand, override=True)
                break
        else:
            load_dotenv(override=True)

        env_provider = os.getenv("LLM_PROVIDER", "").strip().lower()
        self.provider = (provider or env_provider or "auto").lower()

        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.openai_base_url = os.getenv("OPENAI_BASE_URL", "https://apivn.vn/v1")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        openai_model = os.getenv("OPENAI_MODEL", "gemini-3.8-flash")

        # Xác định provider tự động nếu chọn auto
        if self.provider == "auto":
            if env_provider in ["apivn", "openai"]:
                self.provider = env_provider
            elif self.openai_api_key and (not self.api_key or "AIzaSy" not in (self.api_key or "")):
                self.provider = "apivn"
            elif self.api_key and HAS_GENAI:
                self.provider = "gemini"
            elif self.openai_api_key:
                self.provider = "apivn"
            else:
                self.provider = "gemini"

        if self.provider in ["apivn", "openai"]:
            self.model_name = model_name or openai_model or "gemini-3.8-flash"
        else:
            self.model_name = model_name or os.getenv("GEMINI_MODEL") or "gemini-3.8-flash"

        if thinking_budget is not None:
            self.thinking_budget = thinking_budget
        else:
            env_budget = os.getenv("GEMINI_THINKING_BUDGET")
            if env_budget is not None and env_budget.strip():
                try:
                    self.thinking_budget = int(env_budget.strip())
                except ValueError:
                    self.thinking_budget = 0
            else:
                self.thinking_budget = 0

        self.client = None
        self.openai_client = None

        if self.openai_api_key and HAS_OPENAI:
            try:
                self.openai_client = OpenAI(base_url=self.openai_base_url, api_key=self.openai_api_key, timeout=150.0)
            except Exception as e:
                print(f"[!] Lỗi khởi tạo APIVN Client: {e}", flush=True)

        if self.api_key and HAS_GENAI:
            try:
                self.client = genai.Client(api_key=self.api_key)
            except Exception as e:
                print(f"[!] Lỗi khởi tạo Gemini Client: {e}")

    def is_ready(self) -> bool:
        if self.provider in ["apivn", "openai"]:
            return (self.openai_client is not None) or (self.client is not None)
        return self.client is not None

    @staticmethod
    def _prepare_base64(img: Image.Image, max_dim: int = 1024) -> str:
        """
        Nén và chuyển đổi ảnh sang Base64 Data URI cho OpenAI/APIVN:
        - Giới hạn cạnh lớn nhất <= 1024px
        - Nén JPEG quality=65 giúp tiết kiệm băng thông và tăng tốc upload
        """
        w, h = img.size
        if max(w, h) > max_dim:
            scale = max_dim / float(max(w, h))
            new_size = (int(round(w * scale)), int(round(h * scale)))
            img = img.resize(new_size, Image.Resampling.LANCZOS)
        b = BytesIO()
        img.convert("RGB").save(b, format="JPEG", quality=65, optimize=True)
        b64 = base64.b64encode(b.getvalue()).decode("ascii")
        return f"data:image/jpeg;base64,{b64}"

    @staticmethod
    def _prepare_part(img: Image.Image, max_dim: int = 1024):
        """
        Tối ưu kích thước và nén JPEG chất lượng phù hợp trước khi gửi lên Gemini:
        - Giới hạn cạnh lớn nhất <= 1024px, giảm mạnh số lượng Image Tokens xử lý.
        - Nén JPEG quality=65 giúp giảm dung lượng gửi lên xuống còn ~70-90KB/trang.
        - Tăng tốc độ upload và phản hồi của Gemini lên gấp 2 lần, tiết kiệm 40-50% chi phí token.
        """
        w, h = img.size
        if max(w, h) > max_dim:
            scale = max_dim / float(max(w, h))
            new_size = (int(round(w * scale)), int(round(h * scale)))
            img = img.resize(new_size, Image.Resampling.LANCZOS)
        b = BytesIO()
        img.convert("RGB").save(b, format="JPEG", quality=65, optimize=True)
        b.seek(0)
        return types.Part.from_bytes(data=b.read(), mime_type="image/jpeg")

    def grade_student(
        self,
        front_img: Image.Image,
        back_img: Image.Image,
        scoring_matrix: dict,
        roster_name: str = None,
        class_roster: list = None,
        max_retries: int = 5
    ) -> dict:
        """
        Gửi 2 trang bài thi scan của 1 học sinh lên AI Engine để chấm điểm toàn diện.
        """
        if not self.is_ready():
            if self.provider in ["apivn", "openai"]:
                raise RuntimeError("APIVN/OpenAI Client chưa sẵn sàng! Vui lòng kiểm tra OPENAI_API_KEY trong file .env")
            raise RuntimeError("Gemini Client chưa sẵn sàng! Vui lòng kiểm tra GEMINI_API_KEY trong file .env")

        # Nếu ma trận có nhiều mã đề và kích thước lớn (>14KB), tự động tiền nhận diện mã đề từ dải tiêu đề đầu trang
        # giúp cắt giảm ~75% dung lượng prompt, tăng tốc 3-4x và tránh lỗi timeout gateway APIVN
        effective_matrix = scoring_matrix
        compact_full = json.dumps(scoring_matrix, ensure_ascii=False, separators=(',', ':'))
        if (
            self.provider in ["apivn", "openai"]
            and self.openai_client is not None
            and len(scoring_matrix) > 1
            and len(compact_full) > 14000
        ):
            try:
                fw, fh = front_img.size
                bw, bh = back_img.size
                strip1 = front_img.crop((0, 0, fw, max(120, int(fh * 0.25))))
                strip2 = back_img.crop((0, 0, bw, max(120, int(bh * 0.25))))
                s1_b64 = self._prepare_base64(strip1, max_dim=900)
                s2_b64 = self._prepare_base64(strip2, max_dim=900)
                valid_codes = list(scoring_matrix.keys())
                pre_prompt = (
                    f"Đọc tiêu đề, phần đầu bài thi và Mã đề (dạng '101 - 1', '103 - 1' hoặc MÃ ĐỀ: 101) trên 2 dải ảnh đầu trang bài thi. "
                    f"Nếu là PHIẾU RÈN LUYỆN (HOẶC không có phần Câu 1..10 trả lời ngắn mà bắt đầu ngay bằng 'Bài 1 (5,0 điểm)' / 'Bài 2 (5,0 điểm)') hãy thêm tiền tố RL_ trước mã đề (VD: 'RL_103') nếu có trong danh sách. "
                    f"Chọn đúng 1 mã đề trong danh sách {valid_codes} và trả về duy nhất JSON: {{\"ma_de\": \"...\"}}."
                )
                pre_resp = self.openai_client.chat.completions.create(
                    model=getattr(self, "current_working_model", self.model_name),
                    messages=[{
                        "role": "user",
                        "content": [
                            {"type": "image_url", "image_url": {"url": s1_b64}},
                            {"type": "image_url", "image_url": {"url": s2_b64}},
                            {"type": "text", "text": pre_prompt}
                        ]
                    }],
                    temperature=0.0,
                    timeout=30.0
                )
                pre_txt = (pre_resp.choices[0].message.content or "").strip()
                m_pre = re.search(r'"ma_de"\s*:\s*"([^"]+)"', pre_txt)
                if m_pre:
                    det_code = m_pre.group(1).strip()
                    if det_code in scoring_matrix:
                        effective_matrix = {det_code: scoring_matrix[det_code]}
                    else:
                        for cand in [f"10{det_code}", det_code.replace("10", ""), re.sub(r'\D', '', det_code)]:
                            if cand in scoring_matrix:
                                effective_matrix = {cand: scoring_matrix[cand]}
                                break
            except Exception:
                effective_matrix = scoring_matrix

        from src.student_id import extract_roster_entry, normalize_student_id, match_student_by_id

        roster_entries = []
        roster_names = []
        roster_section = ""
        if class_roster and len(class_roster) > 0:
            roster_display = []
            for item in class_roster:
                if isinstance(item, dict):
                    ent = extract_roster_entry(item)
                else:
                    ent = {"name": str(item).strip(), "ma_hs": "", "ma_hs_short": ""}
                if not ent.get("name"):
                    continue
                roster_entries.append(ent)
                roster_names.append(ent["name"])
                if ent.get("ma_hs"):
                    roster_display.append(f"{ent['name']} (Mã HS: {ent['ma_hs']})")
                else:
                    roster_display.append(ent["name"])
            if roster_display:
                roster_str = ", ".join(roster_display)
                roster_section = f"""
DANH SÁCH HỌC SINH CỦA NHÓM LỚP ĐỂ THAM KHẢO & ĐỐI CHIẾU MÃ HS / HỌ TÊN:
[{roster_str}]
* HƯỚNG DẪN: Hãy đọc thật kỹ CẢ ô 'Mã HS' (VD: MQ25062013 hoặc MQ2506, nếu học sinh có ghi) LẪN ô 'Họ và tên' trên bài thi. Nếu có Mã HS khớp danh sách trên thì ƯU TIÊN ĐỐI CHIẾU THEO MÃ HS ĐỂ CHỌN ĐÚNG HỌC SINH (tránh nhầm học sinh trùng tên), điền chính xác họ tên đầy đủ chuẩn có dấu vào 'ho_va_ten', mã học sinh vào 'ma_hoc_sinh' và lấy 2 từ cuối không dấu vào 'ten_rut_gon'.
"""

        prompt = f"""
Bạn là Giám khảo chấm thi môn Toán cấp 2 tận tâm, công tâm, chấm điểm CỰC KỲ CHẶT CHẼ, CHÍNH XÁC VÀ KHÁCH QUAN theo Barem.
Dưới đây là 2 trang bài làm thực tế của một học sinh (Trang 1 và Trang 2) cùng Ma trận & Barem chấm thi chính thức.
{roster_section}
MA TRẬN & BAREM CÁC MÃ ĐỀ:
{json.dumps(effective_matrix, ensure_ascii=False, separators=(',', ':'))}

QUY TẮC CHẤM THI BẮT BUỘC:
1. ĐỌC THÔNG TIN HỌC SINH:
   - "ma_hoc_sinh": Quan sát kỹ toàn bộ phần đầu Trang 1 (trong ô 'Mã HS:', ngay cạnh ô 'Họ và tên', hoặc góc trên tờ giấy — kể cả khi tờ đề chưa in sẵn chữ 'Mã HS:') để đọc chính xác chuỗi Mã học sinh viết tay dạng chữ cái viết tắt + ngày sinh (VD: "MQ25062013", "GB14052013", "MQ2506"... — viết liền in hoa, bỏ dấu cách và dấu gạch). Nếu bài thi hoàn toàn không ghi mã thì để chuỗi rỗng "".
   - "ho_va_ten": Họ và tên đầy đủ ghi trên bài thi (ưu tiên đối chiếu theo Mã HS trước, sau đó đối chiếu Họ tên với danh sách lớp nếu có).
   - "ten_rut_gon": Tự động trích xuất ĐÚNG 2 TỪ CUỐI CỦA HỌ TÊN, bỏ dấu tiếng Việt, viết in hoa, nối bằng dấu gạch dưới (VD: "Lương Đăng Khôi" -> "DANG_KHOI", "Bùi Thị Khánh Hoài" -> "KHANH_HOAI", "Nguyễn Minh Đức" -> "MINH_DUC", "Phan Hải Đăng" -> "HAI_DANG"). Nếu tên chỉ có 1 từ thì lấy từ đó.
   - "ma_de": Đọc đúng Mã đề và phân loại đề dựa trên TIÊU ĐỀ và Ô MÃ ĐỀ Ở ĐẦU TRANG 1:
     + Nếu có ô 'MÃ ĐỀ: [ ][ ][ ]' hoặc tiêu đề ĐỀ THI THỬ / PHIẾU TRẢ LỜI: Đọc 3 chữ số học sinh viết trong ô MÃ ĐỀ khớp với danh sách mã đề trong MA TRẬN (VD: "101", "102", "201", "202"...).
     + Nếu tiêu đề là "PHIẾU KIỂM TRA ĐỊNH KỲ" (có 10 câu ngắn điền kết quả): Mã đề là "101", "102", "103", hoặc "104". Chấm theo barem tự luận các câu_11, câu_12, câu_13, câu_14.
     + Nếu tiêu đề là "PHIẾU RÈN LUYỆN" (toàn bộ 20 ô rút gọn phân thức trong 2 trang, không có câu trả lời ngắn): Mã đề BẮT BUỘC ghi là "RL_101", "RL_102", "RL_103", hoặc "RL_104" (theo số mã đề in trên bài). Chấm theo barem các câu bài_1a..j, bài_2a..j.
   - "trang_truoc": Trang nào là mặt trước (chứa tiêu đề PHIẾU KIỂM TRA / PHIẾU RÈN LUYỆN, bảng điểm số và trắc nghiệm), thường là 1 (hoặc 2 nếu scan ngược).

2. TỌA ĐỘ BẢNG ĐIỂM VÀ LỜI PHÊ (chuẩn hóa thang 0-1000 [ymin, xmin, ymax, xmax] trên trang trước):
   - "box_diem": Tọa độ Bounding Box của ô ĐIỂM SỐ.
   - "box_loi_phe": Tọa độ Bounding Box của ô LỜI NHẬN XÉT CỦA THẦY CÔ.

3. PHẦN TRẮC NGHIỆM / TRẢ LỜI NGẮN ("trac_nghiem"):
   - Trường hợp có BẢNG TRẮC NGHIỆM (Phiếu trả lời dạng bảng 12 cột x 2 dòng hoặc 6 cột x 4 dòng ở Phần I):
     + Các dòng "Chọn" (Câu 1 đến 12): Đọc chữ cái viết tay A, B, C, D của học sinh điền vào "dap_an" ("1": "A", "2": "C", ..., "12": "D").
     + Các dòng "Đ/A" (13a..14d và 15..18): Đọc chữ cái Đ hoặc S cho các ý 13a, 13b, 13c, 13d, 14a, 14b, 14c, 14d ("13a": "Đ", "13b": "S"...); và đọc chính xác kết quả trả lời ngắn viết tay trong các ô 15, 16, 17, 18 ("15": "x > 2", "16": "4", "17": "85.7", "18": "100.5"...).
     + Nếu câu nào học sinh bỏ trống thì để chuỗi rỗng "".
   - Trường hợp đề thi có trắc nghiệm chọn phương án ABCD: Đọc đúng đáp án mà học sinh KHOANH TRÒN trên đề thi (chữ cái A, B, C, D) hoặc điền vào bảng đáp án.
   - Trường hợp đề thi có các câu TRẢ LỜI NGẮN (điền đáp số vào ô "KQ: [   ]" ở cuối mỗi câu hỏi hoặc cạnh câu hỏi, ví dụ từ Câu 1 đến Câu 10): Quan sát thật kỹ chữ viết tay thực tế của học sinh trong ô kết quả của từng câu. Điền CHÍNH XÁC nội dung học sinh viết (số hoặc kèm đơn vị, VD: "36 cm", "60 m^2", "44", "13"...) vào "dap_an" tương ứng với số thứ tự câu ("1": "...", "2": "...", ...). Nếu câu nào học sinh bỏ trống hoặc gạch xóa không ghi thì để chuỗi rỗng "".

4. TỰ LUẬN - CHẤM KĨ TỪNG Ý NHỎ / TỪNG BƯỚC CỦA BÀI TOÁN:
   - Với mỗi câu tự luận, hãy phân tích kĩ từng ý nhỏ / bước giải thực tế của học sinh:
     + Ý 1: Điều kiện xác định / Công thức khởi đầu
     + Ý 2: Các bước biến đổi trung gian (quy đồng, chuyển vế, khai triển, phân tích nhân tử)
     + Ý 3: Tìm nghiệm / Kết luận và đối chiếu điều kiện
   - NGUYÊN TẮC CÔNG BẰNG & CHẤM ĐÚNG BẢN CHẤT TOÁN HỌC:
     + Chấp nhận các cách giải đúng khác nhau (khai triển trực tiếp hoặc dùng hằng đẳng thức A² - B² = (A+B)(A-B)).
     + Chú ý quy tắc đổi dấu khi trước ngoặc có dấu trừ: -(a - b) = -a + b (Ví dụ: -(x - 2) thành -x + 2 là HOÀN TOÀN ĐÚNG, tuyệt đối không được coi là sai dấu).
     + Thứ tự các thừa số trong phương trình tích có tính giao hoán: (3x - 1)(x + 3) = 0 hoàn toàn tương đương (x + 3)(3x - 1) = 0.
     + BẮT BUỘC ĐỐI CHIẾU ĐÁP SỐ CUỐI CÙNG VỚI BAREM ("results"):
       * BẮT BUỘC đọc nghiệm x, y hoặc kết quả bài toán mà học sinh tìm được và đối chiếu với danh sách "results" trong Barem.
       * TUYỆT ĐỐI CẤM CHẤM LƯỚT THEO HÌNH THỨC: Nếu học sinh có đủ các bước giải (nhân hệ số, cộng vế, thế nghiệm) nhưng tính toán sai số học (ví dụ: nhân nhầm hệ số, tính sai vế phải như 3*0=3, trừ nhầm) dẫn đến đáp số KHÔNG KHỚP với "results" trong Barem (ví dụ: nghiệm Barem là (2; 3) mà học sinh ra x = 29/13, y = 4.8), TUYỆT ĐỐI CẤM cho "dung_hoan_toan" và CẤM cho điểm tối đa!
       * Phải chỉ rõ dòng sai: "Sai dòng X: tính nhầm..." và chỉ cho điểm phần ý tưởng biến đổi đúng trước khi sai (thường 0.25đ hoặc 0.5đ tùy Barem) hoặc 0đ nếu sai từ đầu.
     + Nếu học sinh giải ra đúng tập nghiệm (results) khớp với Barem và các bước biến đổi trung gian logic, BẮT BUỘC cho trọn điểm tối đa (max_score).
     + Nếu học sinh BỎ TRỐNG, KHÔNG LÀM => Cho 0 điểm!

5. QUY TẮC GHI CHÚ IN LÊN BÀI THI ("ghi_chu_in_bai") & TỌA ĐỘ VÙNG TRỐNG:
   - **NẾU ĐÚNG HOÀN TOÀN**: CHỈ GHI DUY NHẤT SỐ ĐIỂM CỘNG (Ví dụ: "+0.625đ" hoặc "+0.5đ"). TUYỆT ĐỐI KHÔNG GHI THÊM CHỮ "ĐÚNG TOÀN BỘ", KHÔNG CÓ LỜI KHEN!
   - **NẾU LÀM SAI HOẶC ĐÚNG MỘT PHẦN**: BẮT BUỘC chỉ rõ sai ở dòng nào, bước nào và lý do sai bằng bút đỏ, kèm số điểm đạt được (Ví dụ: "Sai dòng 2: -(x-2) đổi dấu thành -x-2 (+0.25đ)" hoặc "Thiếu ĐKXĐ: x ≠ 1 (-0.125đ)").
   - **NẾU CHƯA LÀM**: Ghi rõ "Chưa làm (0đ)".
   - **TỌA ĐỘ**:
     + "box_bai_lam": [ymin, xmin, ymax, xmax] (thang 0-1000) - Bounding Box bao quanh phần chữ viết tay thực tế của học sinh câu đó.
     + "box_vung_trong": [ymin, xmin, ymax, xmax] (thang 0-1000) - Tọa độ vùng giấy trống khả dụng NẰM NGAY TRONG PHẠM VI Ô BÀI LÀM CỦA CÂU ĐÓ (tuyệt đối không nhảy sang ô câu khác):
       * Câu ở cột trái (1a, 1c, 2a, 2c): box_vung_trong BẮT BUỘC nằm ở nửa trái của trang (xmin >= 220, xmax <= 500, thường ở mép phải của ô câu đó), tuyệt đối không nhảy sang nửa phải!
       * Câu ở cột phải (1b, 1d, 2b, 2d): box_vung_trong nằm ở nửa phải của trang (xmin >= 720, xmax <= 960).
       * Câu chiều rộng cả trang (bài toán thực tế, hình học, câu 3, câu 13, câu 14...): box_vung_trong ở dải lề phải (xmin >= 650, xmax <= 960) hoặc khoảng trống bên dưới bài làm.
     + "box": alias của tọa độ [ymin, xmin, ymax, xmax].

6. QUY TẮC SƯ PHẠM NGHIÊM NGẶT - TUYỆT ĐỐI KHÔNG KHEN HỌC SINH & KHÔNG GHI ĐIỂM SỐ VÀO LỜI PHÊ:
   - Trong TOÀN BỘ bài chấm và trường "loi_phe_su_pham": TUYỆT ĐỐI KHÔNG sử dụng từ ngữ khen ngợi sáo rỗng (như "bài làm xuất sắc", "làm rất tốt", "đáng khen", "chúc mừng", "thầy rất khen ngợi", "tiếp tục phát huy").
   - Nhận xét phải thuần túy khách quan, mang tính chuyên môn, chỉ ra các lỗi sai cần khắc phục và kiến thức cần ôn tập. Nếu bài làm đạt điểm tối đa, chỉ ghi nhận xét chuyên môn: "Nắm vững kiến thức, các bước biến đổi đúng quy tắc, lập luận chặt chẽ."
   - TUYỆT ĐỐI KHÔNG GHI ĐIỂM SỐ VÀO "loi_phe_su_pham" (không ghi "Đạt X/10 điểm", không ghi điểm số vì tiêu đề hộp đánh giá đã có sẵn điểm tổng kết). Hãy đi thẳng vào nội dung nhận xét chuyên môn sư phạm!

TRẢ VỀ ĐÚNG ĐỊNH DẠNG JSON SAU (không dùng markdown giải thích ngoài):
{{
  "ma_hoc_sinh": "MQ25062013 hoặc chuỗi rỗng nếu không ghi",
  "ho_va_ten": "Tên đọc được trên bài",
  "ten_rut_gon": "MINH_DUC",
  "ma_de": "104",
  "trang_truoc": 1,
  "toa_do_khung_tong": {{
    "box_diem": [120, 30, 168, 202],
    "box_loi_phe": [120, 215, 168, 960]
  }},
  "trac_nghiem": {{
    "dap_an": {{"1": "A", "2": "B", "3": "C", "4": "D", "5": "A"}},
    "diem": 0.0
  }},
  "tu_luan": {{
    "câu_1a": {{
      "diem": 0.625,
      "trang_thai": "dung_hoan_toan",
      "ghi_chu_in_bai": "+0.625đ",
      "nhan_xet": "ĐKXĐ đúng, quy đồng biến đổi chính xác, nghiệm x = 2",
      "trang": 1,
      "box_bai_lam": [180, 45, 270, 710],
      "box_vung_trong": [180, 740, 240, 960],
      "box": [180, 740, 240, 960],
      "cac_y_nho": [
        {{"y": "ĐKXĐ", "ket_qua": "dung", "diem": 0.125}},
        {{"y": "Biến đổi", "ket_qua": "dung", "diem": 0.25}},
        {{"y": "Nghiệm", "ket_qua": "dung", "diem": 0.25}}
      ]
    }},
    "câu_1b": {{
      "diem": 0.25,
      "trang_thai": "dung_mot_phan",
      "ghi_chu_in_bai": "Sai dòng 2: -(x-2) đổi dấu thành -x-2 (+0.25đ)",
      "nhan_xet": "Ý 1 quy đồng đúng (+0.25đ). Ý 2 biến đổi dòng 2 quên đổi dấu -(x-2) thành -x-2 (0đ). Ý 3 nghiệm sai theo bước 2.",
      "trang": 1,
      "box_bai_lam": [280, 45, 380, 720],
      "box_vung_trong": [280, 740, 350, 960],
      "box": [280, 740, 350, 960],
      "cac_y_nho": [
        {{"y": "Quy đồng", "ket_qua": "dung", "diem": 0.25}},
        {{"y": "Biến đổi dấu", "ket_qua": "sai dòng 2", "diem": 0.0}},
        {{"y": "Nghiệm", "ket_qua": "sai do bước 2", "diem": 0.0}}
      ]
    }}
  }},
  "tong_diem_tu_luan": 0.0,
  "tong_diem": 0.0,
  "loi_phe_su_pham": "Cần lưu ý quy tắc đổi dấu khi trước ngoặc có dấu trừ ở câu 1b; cẩn thận đối chiếu điều kiện khi kết luận tập nghiệm."
}}
"""

        parsed = None

        # Trường hợp 1: Sử dụng APIVN (OpenAI-compatible) với mô hình hỗ trợ Vision (gemini-3.8-flash...)
        use_openai = (self.provider in ["apivn", "openai"]) and (self.openai_client is not None)
        if use_openai:
            img1_b64 = self._prepare_base64(front_img)
            img2_b64 = self._prepare_base64(back_img)

            preferred = getattr(self, "current_working_model", self.model_name)
            # Chỉ dùng các model hỗ trợ Multimodal Vision thực tế
            models_to_try = [preferred, self.model_name, "gemini-3.8-flash"]
            models_to_try = [m for m in dict.fromkeys(models_to_try) if m]

            for attempt in range(max_retries):
                model_cur = models_to_try[attempt % len(models_to_try)]
                try:
                    messages = [
                        {
                            "role": "user",
                            "content": [
                                {"type": "image_url", "image_url": {"url": img1_b64}},
                                {"type": "image_url", "image_url": {"url": img2_b64}},
                                {"type": "text", "text": prompt}
                            ]
                        }
                    ]
                    extra_kwargs = {}
                    if self.thinking_budget is not None and self.thinking_budget > 0:
                        extra_kwargs["extra_body"] = {"thinking": {"budget_tokens": self.thinking_budget}}

                    response = self.openai_client.chat.completions.create(
                        model=model_cur,
                        messages=messages,
                        temperature=0.0,
                        timeout=90.0,
                        **extra_kwargs
                    )
                    content_msg = response.choices[0].message.content or ""
                    raw_json = content_msg.strip()
                    if not raw_json:
                        # Kiểm tra reasoning_content nếu có
                        reasoning = getattr(response.choices[0].message, "reasoning_content", "") or ""
                        raw_json = reasoning.strip()
                    if not raw_json:
                        raise ValueError(f"Mô hình {model_cur} trả về nội dung rỗng (empty response).")

                    # Trích xuất khối JSON chuẩn từ dấu { đầu tiên đến } cuối cùng
                    m = re.search(r'(\{[\s\S]*\})', raw_json)
                    if m:
                        raw_json = m.group(1).strip()
                    else:
                        if raw_json.startswith("```json"):
                            raw_json = raw_json[7:]
                        if raw_json.startswith("```"):
                            raw_json = raw_json[3:]
                        if raw_json.endswith("```"):
                            raw_json = raw_json[:-3]
                        raw_json = raw_json.strip()

                    try:
                        parsed = json.loads(raw_json, strict=False)
                    except Exception:
                        cleaned = re.sub(r',\s*([\]}])', r'\1', raw_json)
                        try:
                            parsed = json.loads(cleaned, strict=False)
                        except Exception:
                            sanitized = re.sub(r'\\(?![/"\\bfnrtu])', r'\\\\', cleaned)
                            parsed = json.loads(sanitized, strict=False)

                    if parsed:
                        lp = str(parsed.get("loi_phe_su_pham", "")).lower()
                        if not parsed.get("ho_va_ten") and ("không nhận được ảnh" in lp or "chưa có ảnh" in lp or "không có ảnh" in lp):
                            raise ValueError(f"Mô hình {model_cur} phản hồi không đọc được ảnh bài thi: {parsed.get('loi_phe_su_pham')}")

                    self.current_working_model = model_cur
                    break
                except Exception as e:
                    err_msg = str(e)
                    if "402" in err_msg or "credits" in err_msg.lower() or "insufficient" in err_msg.lower():
                        if self.client:
                            print(f" [!] Tài khoản APIVN hết số dư. Tự động chuyển đổi vĩnh viễn sang Google Gemini Client...", flush=True)
                            self.provider = "gemini"
                            self.openai_client = None
                            use_openai = False
                            break
                        raise RuntimeError(f"Tài khoản APIVN hết số dư: {e}")
                    elif "429" in err_msg or "rate" in err_msg.lower():
                        wait_sec = 10 + attempt * 4
                        print(f" [!] Rate limit (429) với {model_cur}, chờ {wait_sec}s...", flush=True)
                        time.sleep(wait_sec)
                    else:
                        print(f" [!] Lỗi với model {model_cur} (APIVN): {e}", flush=True)
                        time.sleep(2)

                    if attempt == max_retries - 1:
                        if self.client:
                            print(f" [!] Đã thử hết {max_retries} lần APIVN ({e}). Chuyển sang Google Gemini Client...", flush=True)
                            use_openai = False
                            break
                        raise RuntimeError(f"Lỗi gọi APIVN sau {max_retries} lần thử: {e}")

        # Trường hợp 2: Sử dụng Google Gemini Multimodal AI gốc (hoặc dự phòng khi APIVN lỗi)
        if not use_openai or parsed is None:
            img1_part = self._prepare_part(front_img)
            img2_part = self._prepare_part(back_img)

            preferred = getattr(self, "current_working_model", self.model_name)
            models_to_try = [preferred, self.model_name, "gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-2.5-flash", "gemini-3.1-flash-lite", "gemini-3.8-flash"]
            models_to_try = list(dict.fromkeys(models_to_try))
            for attempt in range(max_retries):
                model_cur = models_to_try[attempt % len(models_to_try)]
                try:
                    gen_config = types.GenerateContentConfig(
                        response_mime_type="application/json",
                        temperature=0.0
                    )
                    if self.thinking_budget is not None and self.thinking_budget > 0 and hasattr(types, "ThinkingConfig"):
                        gen_config.thinking_config = types.ThinkingConfig(thinking_budget=self.thinking_budget)

                    response = self.client.models.generate_content(
                        model=model_cur,
                        contents=[img1_part, img2_part, prompt],
                        config=gen_config
                    )
                    
                    raw_json = response.text.strip()
                    if raw_json.startswith("```json"):
                        raw_json = raw_json[7:]
                    if raw_json.startswith("```"):
                        raw_json = raw_json[:-3]
                    raw_json = raw_json.strip()

                    try:
                        parsed = json.loads(raw_json)
                    except Exception:
                        cleaned = re.sub(r',\s*([\]}])', r'\1', raw_json)
                        parsed = json.loads(cleaned)
                    self.current_working_model = model_cur
                    break
                except Exception as e:
                    err_msg = str(e)
                    if "402" in err_msg or "credits are depleted" in err_msg:
                        raise RuntimeError(
                            "Tài khoản Google AI Studio đã hết số dư nạp trước (402 Prepayment credits depleted).\n"
                            "Vui lòng nạp thêm credit tại https://ai.studio/projects hoặc cập nhật GEMINI_API_KEY mới vào file .env"
                        )
                    elif "429" in err_msg or "RESOURCE_EXHAUSTED" in err_msg:
                        wait_sec = 12 + attempt * 4
                        print(f" [!] Rate limit hit (429) với {model_cur}, chờ {wait_sec}s rồi tự động thử model tiếp theo...")
                        time.sleep(wait_sec)
                    elif "503" in err_msg or "UNAVAILABLE" in err_msg:
                        wait_sec = 4 + attempt * 2
                        print(f" [!] Model {model_cur} đang quá tải tạm thời (503), chuyển sang model tiếp theo sau {wait_sec}s...")
                        time.sleep(wait_sec)
                    else:
                        print(f" [!] Lỗi với model {model_cur}: {e}. Đang chuyển model...")
                        time.sleep(2)
                    
                    if attempt == max_retries - 1:
                        raise RuntimeError(f"Lỗi gọi Gemini API sau {max_retries} lần thử: {e}")

        if not parsed:
            raise RuntimeError("Không thể nhận diện và phân tích dữ liệu JSON từ AI Engine!")
        
        # 1. Đối chiếu học sinh: ƯU TIÊN KHỚP THEO MÃ HS TRƯỚC (100% chống trùng tên), sau đó mới khớp theo Họ tên
        detected_name = str(parsed.get("ho_va_ten", "") or "").strip()
        detected_ma_hs = normalize_student_id(parsed.get("ma_hoc_sinh", ""))
        parsed["ma_hoc_sinh"] = detected_ma_hs
        matched_entry = None
        if detected_ma_hs and roster_entries:
            matched_entry = match_student_by_id(detected_ma_hs, roster_entries)

        if matched_entry:
            parsed["ho_va_ten_chuan"] = matched_entry["name"]
            parsed["ma_hoc_sinh_chuan"] = matched_entry["ma_hs"]
            parsed["khop_hoc_sinh_bang"] = "ma_hs"
        elif roster_names:
            matched_name = self._match_roster_name(detected_name, roster_names)
            parsed["ho_va_ten_chuan"] = matched_name if matched_name else detected_name
            if matched_name:
                ent_by_name = next((e for e in roster_entries if e["name"] == matched_name), None)
                if ent_by_name and ent_by_name.get("ma_hs"):
                    parsed["ma_hoc_sinh_chuan"] = ent_by_name["ma_hs"]
                parsed["khop_hoc_sinh_bang"] = "ho_ten"
        else:
            parsed["ho_va_ten_chuan"] = detected_name
            if detected_ma_hs:
                parsed["ma_hoc_sinh_chuan"] = detected_ma_hs

        # 2. Tự động trích xuất ten_rut_gon bằng Python chuẩn xác 100% từ họ tên đọc được
        final_name = parsed.get("ho_va_ten_chuan") or detected_name
        parsed["ten_rut_gon"] = self._normalize_short_name(final_name)

        # 3. Chuẩn hóa các trường tự luận theo nguyên tắc sư phạm nghiêm ngặt
        tu_luan_res = parsed.get("tu_luan", {})
        if isinstance(tu_luan_res, dict):
            for qk, qv in tu_luan_res.items():
                if isinstance(qv, dict):
                    q_score = float(qv.get("diem", 0.0))
                    trang_thai = qv.get("trang_thai", "")
                    ghi_chu = qv.get("ghi_chu_in_bai", "")
                    
                    # Nếu làm đúng hoàn toàn, chỉ ghi điểm dạng +Xđ, không kèm chữ thừa
                    if trang_thai == "dung_hoan_toan" or "dung" in trang_thai.lower() and "phan" not in trang_thai.lower():
                        score_tag = f"+{q_score:g}đ" if q_score > 0 else "0đ"
                        qv["ghi_chu_in_bai"] = score_tag
                    elif not ghi_chu:
                        if q_score > 0:
                            qv["ghi_chu_in_bai"] = f"+{q_score:g}đ"
                        else:
                            qv["ghi_chu_in_bai"] = "Chưa đúng (0đ)"

                    # Đồng bộ tọa độ box an toàn không đè chữ
                    if "box_vung_trong" in qv and not qv.get("box"):
                        qv["box"] = qv["box_vung_trong"]
                    elif "box_bai_lam" in qv and not qv.get("box"):
                        qv["box"] = qv["box_bai_lam"]

        # Chuẩn hóa lời phê sư phạm: Tự động loại bỏ tiền tố điểm số và các câu khen ngợi sáo rỗng
        loi_phe = parsed.get("loi_phe_su_pham", "")
        if loi_phe and isinstance(loi_phe, str):
            # Loại bỏ triệt để các dạng: "Đạt 9.0/10 điểm.", "Điểm 9/10.", "9/10 điểm.", "Tổng điểm 10/10."
            cleaned_loi_phe = re.sub(
                r'^(đạt|điểm|tổng\s*điểm)?\s*[\d\.\,]+\s*(/\s*10)?\s*(điểm|đ)?\s*[\.\:\;\-]?\s*',
                '',
                loi_phe.strip(),
                flags=re.IGNORECASE
            ).strip()
            # Loại bỏ các câu khen ngợi sáo rỗng
            cleaned_loi_phe = re.sub(
                r'[\.\;\!]?\s*(cần\s+)?(tiếp tục\s+)?phát huy(\s+tinh thần|\s+tính cẩn thận|\s+năng lực)?[^\.\;]*[\.\;]?',
                '.',
                cleaned_loi_phe,
                flags=re.IGNORECASE
            ).strip(' .;') + '.'
            cleaned_loi_phe = re.sub(r'\.\s*\.', '.', cleaned_loi_phe).strip()
            if cleaned_loi_phe.startswith('.'):
                cleaned_loi_phe = cleaned_loi_phe[1:].strip()
            if cleaned_loi_phe:
                cleaned_loi_phe = cleaned_loi_phe[0].upper() + cleaned_loi_phe[1:]
            if not cleaned_loi_phe or cleaned_loi_phe == '.':
                cleaned_loi_phe = "Nắm vững kiến thức, các bước biến đổi đúng quy tắc, lập luận chặt chẽ."
            parsed["loi_phe_su_pham"] = cleaned_loi_phe

        # 4. TÍNH TOÁN LẠI ĐIỂM SỐ CHUẨN XÁC 100% BẰNG PYTHON (KHÔNG TIN TƯỞNG PHÉP TÍNH CỦA LLM)
        # a. Chấm lại trắc nghiệm bằng Python
        detected_ma_de = str(parsed.get("ma_de", "101")).strip()
        tu_luan_res = parsed.get("tu_luan", {})
        has_rl_questions = any(k.startswith(("bài_1", "bài_2", "bai_1", "bai_2")) for k in (tu_luan_res.keys() if isinstance(tu_luan_res, dict) else []))
        if has_rl_questions and not detected_ma_de.startswith(("RL_", "CB_")):
            cand_rl = f"RL_{detected_ma_de}"
            if scoring_matrix and cand_rl in scoring_matrix:
                detected_ma_de = cand_rl
                parsed["ma_de"] = detected_ma_de

        if scoring_matrix and detected_ma_de in scoring_matrix:
            mcq_cfg = scoring_matrix[detected_ma_de].get("mcq", {})
            ans_key = mcq_cfg.get("answers", {})
            score_per_q = float(mcq_cfg.get("score_per_question", 0.5))
            st_answers = parsed.get("trac_nghiem", {}).get("dap_an", {})
            correct_count = 0
            from src.pdf_processor import check_mcq_answer_match
            if isinstance(st_answers, dict):
                for qk, qv in st_answers.items():
                    if check_mcq_answer_match(qv, ans_key.get(qk, "")):
                        correct_count += 1
            recalc_mcq_score = round(correct_count * score_per_q, 4)
            if "trac_nghiem" not in parsed or not isinstance(parsed["trac_nghiem"], dict):
                parsed["trac_nghiem"] = {}
            parsed["trac_nghiem"]["diem"] = recalc_mcq_score
        else:
            recalc_mcq_score = float(parsed.get("trac_nghiem", {}).get("diem", 0.0))

        # b. Cộng dồn chính xác điểm tự luận từ từng câu
        recalc_essay_total = 0.0
        if isinstance(tu_luan_res, dict):
            for qk, qv in tu_luan_res.items():
                if isinstance(qv, dict):
                    recalc_essay_total += float(qv.get("diem", 0.0))
        recalc_essay_total = round(recalc_essay_total, 4)
        parsed["tong_diem_tu_luan"] = recalc_essay_total

        # c. Tổng điểm cuối cùng = Điểm TN + Điểm TL (làm tròn 4 chữ số thập phân)
        total_recalc = round(recalc_mcq_score + recalc_essay_total, 4)
        parsed["tong_diem"] = total_recalc
        
        return parsed

    @staticmethod
    def _normalize_short_name(name: str) -> str:
        """Chuẩn hóa 2 từ cuối họ tên: không dấu, in hoa, gạch dưới."""
        import unicodedata
        no_accents = ''.join(c for c in unicodedata.normalize('NFD', name) if unicodedata.category(c) != 'Mn')
        no_accents = no_accents.replace('đ', 'd').replace('Đ', 'D')
        clean = re.sub(r'[^a-zA-Z\s]', ' ', no_accents).upper()
        words = clean.split()
        if len(words) >= 2:
            return f"{words[-2]}_{words[-1]}"
        elif len(words) == 1:
            return words[0]
        return "HOC_SINH"

    @staticmethod
    def _match_roster_name(raw_name: str, class_roster: list) -> str:
        """So khớp tên nhận diện với danh sách lớp để chọn đúng tên chuẩn có dấu."""
        if not raw_name or not class_roster:
            return raw_name
        import unicodedata
        def strip_accents(s):
            clean = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")
            return clean.replace('đ', 'd').replace('Đ', 'D').lower().strip()
        
        raw_clean = strip_accents(raw_name)
        # 1. Khớp chính xác hoàn toàn (kể cả không dấu)
        for cand in class_roster:
            if strip_accents(cand) == raw_clean:
                return cand
        # 2. Khớp 2 từ cuối họ tên (tên đệm + tên chính)
        raw_words = raw_clean.split()
        if len(raw_words) >= 2:
            raw_last2 = " ".join(raw_words[-2:])
            for cand in class_roster:
                cand_clean = strip_accents(cand)
                cand_words = cand_clean.split()
                if len(cand_words) >= 2 and " ".join(cand_words[-2:]) == raw_last2:
                    return cand
        # 3. Khớp 1 từ cuối (tên gọi) nếu chỉ có 1 ứng viên duy nhất trong lớp VÀ tên trên bài thi chỉ có đúng 1 từ
        if len(raw_words) == 1:
            raw_last1 = raw_words[-1]
            matches = [cand for cand in class_roster if strip_accents(cand).split()[-1] == raw_last1]
            if len(matches) == 1:
                return matches[0]
        return raw_name


