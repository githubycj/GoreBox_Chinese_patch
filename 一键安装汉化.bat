@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   GoreBox 简体中文汉化 - 安装
echo ============================================
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 patch_tool.py apply
) else (
    python patch_tool.py apply
)
echo.
pause
