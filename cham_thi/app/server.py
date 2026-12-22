"""
CHAMTHI DESKTOP APP - BACKEND SERVER (aiohttp)
Cung cấp REST API & WebSocket cho giao diện Desktop Web GUI
"""

import os
import sys
import json
import time
import asyncio
import subprocess
import threading
from typing import Dict, Any, List
from aiohttp import web, WSMsgType

# Thêm thư mục gốc vào path để nạp pipeline
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from cham_thi_offline import OfflineGradingPipeline
from src.pdf_processor import sanitize_filename, format_student_filename
from src.latex_overlay import LaTeXOverlayEngine

STATIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
QUAN_LY_DIR = os.path.join(REPO_ROOT, "QuanLyChamThi")

class AppState:
    def __init__(self):
        self.ws_clients: List[web.WebSocketResponse] = []
        self.is_grading: bool = False
        self.current_pipeline: Any = None
        self.active_session: str = ""
        self.active_scan: str = ""

state = AppState()

async def broadcast_ws(event_type: str, data: Any):
    msg = json.dumps({"type": event_type, "data": data}, ensure_ascii=False)
    for ws in list(state.ws_clients):
        if not ws.closed:
            try:
                await ws.send_str(msg)
            except Exception:
                pass

def sync_broadcast(event_type: str, data: Any, loop):
    if loop and loop.is_running():
        asyncio.run_coroutine_threadsafe(broadcast_ws(event_type, data), loop)

# ----------------- REST API HANDLERS -----------------

async def api_status(request):
    """Kiểm tra trạng thái môi trường (XeLaTeX, API Keys)"""
    latex_engine = LaTeXOverlayEngine()
    has_latex = latex_engine.is_available()
    
    # Kiểm tra API Keys từ file .env (ưu tiên trong cham_thi/, fallback sang thư mục gốc SOAN_VA_CHAM_THI/)
    env_file = os.path.join(REPO_ROOT, ".env")
    if not os.path.exists(env_file):
        env_file = os.path.join(os.path.dirname(REPO_ROOT), ".env")
    has_apivn = False
    has_gemini = False
    model_name = "gemini-3.8-flash"
    
    if os.path.exists(env_file):
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if (line.startswith("APIVN_API_KEY=") or line.startswith("OPENAI_API_KEY=")) and len(line.split("=", 1)[1].strip()) > 5:
                    has_apivn = True
                if line.startswith("GEMINI_API_KEY=") and len(line.split("=", 1)[1].strip()) > 5:
                    has_gemini = True
                if line.startswith("OPENAI_MODEL=") or line.startswith("GEMINI_MODEL="):
                    model_name = line.split("=", 1)[1].strip().strip('"').strip("'")
    
    return web.json_response({
        "status": "ok",
        "has_latex": has_latex,
        "has_apivn": has_apivn,
        "has_gemini": has_gemini,
        "default_model": model_name,
        "repo_root": REPO_ROOT
    })

async def api_sessions(request):
    """Liệt kê danh sách các khối lớp, tuần, buổi và file scan"""
    sessions = []
    if os.path.exists(QUAN_LY_DIR):
        for root, dirs, files in os.walk(QUAN_LY_DIR):
            if os.path.basename(root) == "file_scan":
                session_dir = os.path.dirname(root)
                rel_buoi = os.path.relpath(session_dir, REPO_ROOT).replace("\\", "/")
                pdfs = [f for f in files if f.endswith(".pdf")]
                if pdfs:
                    # Kiểm tra xem đã có thư mục kết quả chưa
                    has_result = os.path.exists(os.path.join(session_dir, "ket_qua"))
                    sessions.append({
                        "buoi_dir": rel_buoi,
                        "buoi_name": os.path.basename(session_dir),
                        "tuan_name": os.path.basename(os.path.dirname(session_dir)),
                        "lop_name": os.path.basename(os.path.dirname(os.path.dirname(session_dir))),
                        "scan_files": pdfs,
                        "has_result": has_result
                    })
    
    # Sắp xếp theo khối lớp và tuần
    sessions.sort(key=lambda s: (s["lop_name"], s["tuan_name"], s["buoi_name"]))
    return web.json_response({"sessions": sessions})

async def api_session_data(request):
    """Nạp dữ liệu chi tiết của 1 buổi thi và 1 file scan cụ thể"""
    buoi_rel = request.query.get("buoi", "")
    scan_file = request.query.get("scan", "")
    
    if not buoi_rel:
        return web.json_response({"error": "Thiếu tham số buoi"}, status=400)
    
    buoi_dir = os.path.join(REPO_ROOT, buoi_rel)
    scan_base = os.path.splitext(scan_file)[0] if scan_file else ""
    
    # Tìm file scan nếu chưa chỉ định
    scan_dir = os.path.join(buoi_dir, "file_scan")
    if not scan_file and os.path.exists(scan_dir):
        pdfs = [f for f in os.listdir(scan_dir) if f.endswith(".pdf")]
        if pdfs:
            scan_file = pdfs[0]
            scan_base = os.path.splitext(scan_file)[0]
            
    # Tìm file cache kết quả
    ket_qua_base = os.path.join(buoi_dir, "ket_qua")
    scan_ket_qua_dir = os.path.join(ket_qua_base, scan_base) if scan_base else ket_qua_base
    
    cache_file = os.path.join(scan_ket_qua_dir, f"gemini_cache_{scan_base}.json")
    if not os.path.exists(cache_file):
        cache_file = os.path.join(ket_qua_base, f"gemini_cache_{scan_base}.json")
        
    cache_data = {}
    if os.path.exists(cache_file):
        try:
            with open(cache_file, "r", encoding="utf-8") as f:
                cache_data = json.load(f)
        except Exception as e:
            print("Lỗi đọc cache:", e)

    # Nạp danh sách lớp chuẩn (roster)
    roster_list = []
    lop_dir = os.path.dirname(os.path.dirname(buoi_dir))
    roster_cand = []
    if os.path.exists(os.path.join(buoi_dir, "de_goc")):
        for f in os.listdir(os.path.join(buoi_dir, "de_goc")):
            if f.endswith(".csv"):
                roster_cand.append(os.path.join(buoi_dir, "de_goc", f))
    if os.path.exists(lop_dir):
        for f in os.listdir(lop_dir):
            if f.endswith(".csv"):
                roster_cand.append(os.path.join(lop_dir, f))
                
    for r_path in roster_cand:
        try:
            import csv
            with open(r_path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    name = row.get("Họ và tên") or row.get("ho_ten") or row.get("Ten")
                    if name and name not in roster_list:
                        roster_list.append(name.strip())
        except Exception:
            pass

    # Quét danh sách file PDF bài thi đã xuất
    pdf_dir = os.path.join(scan_ket_qua_dir, "hoc_sinh", "pdf")
    pdf_files = []
    if os.path.exists(pdf_dir):
        pdf_files = [f for f in os.listdir(pdf_dir) if f.endswith(".pdf")]

    # Ghép dữ liệu học sinh thành danh sách
    students = []
    for k, v in cache_data.items():
        if isinstance(v, dict):
            # Tính toán tên file PDF tương ứng
            s_name = v.get("ho_va_ten_chuan") or v.get("ho_va_ten", f"Học sinh {int(k)+1}")
            s_score = v.get("tong_diem", 0.0)
            ten_rut_gon = v.get("ten_rut_gon") or ""
            
            # Khớp file PDF thực tế trong thư mục
            matched_pdf = ""
            for pf in pdf_files:
                if ten_rut_gon and ten_rut_gon in pf:
                    matched_pdf = pf
                    break
            if not matched_pdf and pdf_files:
                # Tìm theo điểm
                s_str = str(int(s_score)) if s_score == int(s_score) else str(s_score)
                for pf in pdf_files:
                    if s_str in pf:
                        matched_pdf = pf
                        break
                        
            students.append({
                "key": k,
                "ho_va_ten": v.get("ho_va_ten", ""),
                "ho_va_ten_chuan": v.get("ho_va_ten_chuan", ""),
                "ten_rut_gon": ten_rut_gon,
                "ma_de": v.get("ma_de", ""),
                "tong_diem": s_score,
                "loi_phe": v.get("loi_phe_su_pham", ""),
                "trac_nghiem": v.get("trac_nghiem", {}),
                "tu_luan": v.get("tu_luan", {}),
                "trang_truoc": v.get("trang_truoc", 1),
                "pdf_file": matched_pdf,
                "pdf_rel_path": f"/api/view_pdf?buoi={buoi_rel}&scan={scan_base}&file={matched_pdf}" if matched_pdf else ""
            })

    # Sắp xếp học sinh theo điểm giảm dần
    students.sort(key=lambda s: float(s.get("tong_diem", 0)), reverse=True)

    return web.json_response({
        "buoi": buoi_rel,
        "scan": scan_file,
        "scan_base": scan_base,
        "students": students,
        "roster": roster_list,
        "total_count": len(students),
        "pdf_folder": pdf_dir if os.path.exists(pdf_dir) else ""
    })

async def api_update_student(request):
    """Cập nhật tên học sinh / mã đề và dập lại ngay file PDF"""
    try:
        data = await request.json()
        buoi_rel = data.get("buoi")
        scan_base = data.get("scan")
        key = str(data.get("key"))
        new_name = data.get("ho_va_ten", "").strip()
        new_short_name = data.get("ten_rut_gon", "").strip()
        new_made = data.get("ma_de", "").strip()

        if not buoi_rel or not scan_base or not key or not new_name:
            return web.json_response({"error": "Dữ liệu không hợp lệ"}, status=400)

        buoi_dir = os.path.join(REPO_ROOT, buoi_rel)
        ket_qua_dir = os.path.join(buoi_dir, "ket_qua", scan_base)
        cache_file = os.path.join(ket_qua_dir, f"gemini_cache_{scan_base}.json")

        if not os.path.exists(cache_file):
            return web.json_response({"error": "Không tìm thấy file cache"}, status=404)

        with open(cache_file, "r", encoding="utf-8") as f:
            cache = json.load(f)

        if key not in cache:
            return web.json_response({"error": f"Không tìm thấy học sinh mã {key}"}, status=404)

        old_short_name = cache[key].get("ten_rut_gon", "")
        old_score = cache[key].get("tong_diem", 0.0)

        # Cập nhật thông tin mới
        cache[key]["ho_va_ten"] = new_name
        cache[key]["ho_va_ten_chuan"] = new_name
        if new_short_name:
            cache[key]["ten_rut_gon"] = new_short_name
        if new_made:
            cache[key]["ma_de"] = new_made

        with open(cache_file, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)

        # Xóa file PDF/TeX cũ của học sinh này nếu đổi tên
        pdf_dir = os.path.join(ket_qua_dir, "hoc_sinh", "pdf")
        tex_dir = os.path.join(ket_qua_dir, "hoc_sinh", "tex")
        score_str = str(int(old_score)) if old_score == int(old_score) else str(old_score)
        if old_short_name:
            old_pdf = os.path.join(pdf_dir, f"{old_short_name}_{score_str}.pdf")
            old_tex = os.path.join(tex_dir, f"{old_short_name}_{score_str}.tex")
            if os.path.exists(old_pdf): os.remove(old_pdf)
            if os.path.exists(old_tex): os.remove(old_tex)

        # Chạy dập lại XeLaTeX thông qua action apply
        def run_reapply():
            scan_pdf_path = os.path.join(buoi_dir, "file_scan", f"{scan_base}.pdf")
            cmd = [
                sys.executable,
                os.path.join(REPO_ROOT, "cham_thi_offline.py"),
                "--scan", scan_pdf_path,
                "--action", "apply"
            ]
            subprocess.run(cmd, cwd=REPO_ROOT, capture_output=True)

        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, run_reapply)

        return web.json_response({"status": "ok", "message": f"Đã cập nhật học sinh {new_name} và dập lại bài thi thành công."})
    except Exception as e:
        return web.json_response({"error": str(e)}, status=500)

async def api_start_grading(request):
    """Kích hoạt tiến trình chấm thi 1-chạm hoặc dập lại"""
    try:
        data = await request.json()
        buoi_rel = data.get("buoi")
        scan_file = data.get("scan")
        action = data.get("action", "full")  # "full" hoặc "apply"

        if not buoi_rel or not scan_file:
            return web.json_response({"error": "Cần chọn buổi thi và file scan"}, status=400)

        if state.is_grading:
            return web.json_response({"error": "Tiến trình chấm đang chạy, vui lòng đợi hoàn tất"}, status=400)

        state.is_grading = True
        state.active_session = buoi_rel
        state.active_scan = scan_file
        scan_pdf_path = os.path.join(REPO_ROOT, buoi_rel, "file_scan", scan_file)

        loop = asyncio.get_event_loop()

        def grading_thread_target():
            try:
                sync_broadcast("log", f"[*] Bắt đầu tiến trình chấm: {scan_file} (Hành động: {action.upper()})", loop)
                sync_broadcast("status", {"state": "running", "action": action, "scan": scan_file}, loop)
                
                cmd = [
                    sys.executable, "-u",
                    os.path.join(REPO_ROOT, "cham_thi_offline.py"),
                    "--scan", scan_pdf_path,
                    "--action", action
                ]
                
                proc = subprocess.Popen(
                    cmd,
                    cwd=REPO_ROOT,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    encoding="utf-8",
                    errors="replace"
                )
                
                for line in proc.stdout:
                    line_str = line.strip()
                    if line_str:
                        sync_broadcast("log", line_str, loop)
                        # Bắt các sự kiện học sinh hoàn tất để cập nhật progress
                        if "AI hoàn tất:" in line_str or "Đã xuất bản XeLaTeX:" in line_str:
                            sync_broadcast("progress_step", line_str, loop)

                proc.wait()
                if proc.returncode == 0:
                    sync_broadcast("log", "[✓] Hoàn tất toàn bộ tiến trình chấm và dập điểm thành công!", loop)
                    sync_broadcast("status", {"state": "completed", "scan": scan_file}, loop)
                else:
                    sync_broadcast("log", f"[!] Tiến trình kết thúc với lỗi (Mã: {proc.returncode})", loop)
                    sync_broadcast("status", {"state": "error", "code": proc.returncode}, loop)
            except Exception as ex:
                sync_broadcast("log", f"[!] Ngoại lệ tiến trình: {ex}", loop)
                sync_broadcast("status", {"state": "error", "msg": str(ex)}, loop)
            finally:
                state.is_grading = False

        threading.Thread(target=grading_thread_target, daemon=True).start()

        return web.json_response({"status": "started", "message": "Đã khởi động tiến trình chấm."})
    except Exception as e:
        state.is_grading = False
        return web.json_response({"error": str(e)}, status=500)

async def api_view_pdf(request):
    """Phục vụ file PDF bài chấm để hiển thị trực tiếp trên trình duyệt"""
    buoi_rel = request.query.get("buoi", "")
    scan_base = request.query.get("scan", "")
    pdf_filename = request.query.get("file", "")

    if not buoi_rel or not pdf_filename:
        return web.Response(text="Thiếu tham số", status=400)

    pdf_path = os.path.join(REPO_ROOT, buoi_rel, "ket_qua", scan_base, "hoc_sinh", "pdf", pdf_filename)
    if not os.path.exists(pdf_path):
        return web.Response(text="Không tìm thấy file PDF", status=404)

    return web.FileResponse(pdf_path, headers={"Content-Type": "application/pdf"})

async def api_open_folder(request):
    """Mở thư mục kết quả trong File Explorer của Windows"""
    try:
        data = await request.json()
        buoi_rel = data.get("buoi")
        scan_base = data.get("scan")
        target_dir = os.path.join(REPO_ROOT, buoi_rel, "ket_qua", scan_base, "hoc_sinh", "pdf")
        if not os.path.exists(target_dir):
            target_dir = os.path.join(REPO_ROOT, buoi_rel, "ket_qua", scan_base)
        if not os.path.exists(target_dir):
            target_dir = os.path.join(REPO_ROOT, buoi_rel)

        if sys.platform == "win32":
            os.startfile(target_dir)
        return web.json_response({"status": "ok", "opened": target_dir})
    except Exception as e:
        return web.json_response({"error": str(e)}, status=500)

async def websocket_handler(request):
    """Kênh WebSocket truyền log và tiến độ thời gian thực về giao diện"""
    ws = web.WebSocketResponse()
    await ws.prepare(request)
    state.ws_clients.append(ws)
    
    # Gửi trạng thái ban đầu
    await ws.send_str(json.dumps({
        "type": "init",
        "data": {
            "is_grading": state.is_grading,
            "active_session": state.active_session,
            "active_scan": state.active_scan
        }
    }))

    try:
        async for msg in ws:
            if msg.type == WSMsgType.TEXT:
                pass
            elif msg.type == WSMsgType.ERROR:
                pass
    finally:
        if ws in state.ws_clients:
            state.ws_clients.remove(ws)
    return ws

def create_app():
    app = web.Application()
    # Các API REST
    app.router.add_get("/api/status", api_status)
    app.router.add_get("/api/sessions", api_sessions)
    app.router.add_get("/api/session_data", api_session_data)
    app.router.add_post("/api/update_student", api_update_student)
    app.router.add_post("/api/start_grading", api_start_grading)
    app.router.add_get("/api/view_pdf", api_view_pdf)
    app.router.add_post("/api/open_folder", api_open_folder)
    app.router.add_get("/ws", websocket_handler)

    # Static assets
    app.router.add_static("/static/", STATIC_DIR)
    
    # Route trang chủ
    async def index(request):
        return web.FileResponse(os.path.join(STATIC_DIR, "index.html"))
    app.router.add_get("/", index)

    return app

if __name__ == "__main__":
    port = 8765
    print(f"[*] Khởi động CHAMTHI App Server tại http://127.0.0.1:{port}")
    app = create_app()
    web.run_app(app, host="127.0.0.1", port=port)
