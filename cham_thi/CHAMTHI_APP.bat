@echo off
chcp 65001 >nul
title CHAMTHI Pro - He Thong Cham Thi AI va XeLaTeX

cd /d "%~dp0"

echo ======================================================================
echo           CHAMTHI PRO - TRỢ LÝ CHẤM THI TOÁN THCS (VLM AI)
echo ======================================================================
echo.
echo [*] Dang khoi dong ung dung Desktop...
python CHAMTHI_APP.py

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [!] Gap loi khi khoi dong ung dung. Nhan phim bat ky de thoat...
    pause >nul
)
