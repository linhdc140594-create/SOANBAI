"""
================================================================================
CHAMTHI PRO - TRÌNH KHỞI ĐỘNG ỨNG DỤNG DESKTOP WINDOWS (NATIVE APP LAUNCHER)
- Khởi chạy API Server (aiohttp) ngầm
- Khởi chạy cửa sổ ứng dụng Windows không thanh địa chỉ (Chromeless Native Window)
================================================================================
"""

import os
import sys
import time
import subprocess
import webbrowser
import threading

# Đảm bảo in tiếng Việt chuẩn trên Windows console
if sys.stdout:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass
if sys.stderr:
    try:
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8765
APP_URL = f"http://127.0.0.1:{PORT}"

def kill_existing_on_port(port):
    """Giải phóng cổng nếu bị chiếm dụng trước đó"""
    try:
        out = subprocess.check_output(f'netstat -ano | findstr :{port}', shell=True, text=True)
        for line in out.strip().splitlines():
            parts = line.split()
            if len(parts) >= 5 and parts[1].endswith(f":{port}"):
                pid = parts[-1]
                subprocess.run(f"taskkill /F /PID {pid}", shell=True, capture_output=True)
    except Exception:
        pass

def find_app_browser():
    """Tìm trình duyệt hỗ trợ chế độ App Window (Edge hoặc Chrome)"""
    candidates = [
        # Microsoft Edge (Mặc định có trên mọi máy Windows 10/11)
        os.path.expandvars(r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
        os.path.expandvars(r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"),
        # Google Chrome
        os.path.expandvars(r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"),
        os.path.expandvars(r"%LocalAppData%\Google\Chrome\Application\chrome.exe"),
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    return None

def run_server():
    """Chạy aiohttp server ngầm"""
    from app.server import create_app
    from aiohttp import web
    app = create_app()
    web.run_app(app, host="127.0.0.1", port=PORT, print=False)

def main():
    kill_existing_on_port(PORT)
    print("=" * 65)
    print(" [*] KHỞI ĐỘNG ỨNG DỤNG CHAMTHI PRO DESKTOP...")
    print(f" [*] Địa chỉ nội bộ: {APP_URL}")
    print("=" * 65)

    # 1. Thread phụ mở cửa sổ trình duyệt sau khi server khởi động
    def launch_window():
        time.sleep(0.8)
        browser_exe = find_app_browser()
        if browser_exe:
            print(f"[*] Mở cửa sổ ứng dụng: {os.path.basename(browser_exe)}")
            cmd = [
                browser_exe,
                f"--app={APP_URL}",
                "--window-size=1440,900",
                "--window-position=50,50"
            ]
            subprocess.Popen(cmd)
        else:
            print("[*] Mở trên trình duyệt mặc định...")
            webbrowser.open(APP_URL)

    threading.Thread(target=launch_window, daemon=True).start()

    # 2. Chạy server chính trên Main Thread (vững chắc, không bao giờ tự tắt)
    from app.server import create_app
    from aiohttp import web
    app = create_app()
    print(f"[*] Cửa sổ ứng dụng đang sẵn sàng tại {APP_URL}")
    print("[*] (Nhấn Ctrl+C hoặc đóng cửa sổ lệnh để dừng ứng dụng)")
    try:
        web.run_app(app, host="127.0.0.1", port=PORT, print=False)
    except KeyboardInterrupt:
        pass
    print("[*] Đã đóng ứng dụng CHAMTHI Pro.")

if __name__ == "__main__":
    main()
