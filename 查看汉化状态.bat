@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 patch_tool.py status
) else (
    python patch_tool.py status
)
echo.
pause
