@echo off
chcp 65001 >nul
echo ============================================================
echo 东方财富股吧爬虫 - APK 打包进度监控
echo ============================================================
echo.
echo 正在查看打包进度...
echo.

:loop
cls
echo ============================================================
echo 东方财富股吧爬虫 - APK 打包进度（实时刷新）
echo ============================================================
echo.
echo 最新日志（最近 50 行）：
echo ------------------------------------------------------------
wsl bash -c "tail -50 /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile/build_output.log 2>nul"
echo.
echo ------------------------------------------------------------
echo.
echo 按 Ctrl+C 停止监控
echo 每 5 秒自动刷新...
echo.
timeout /t 5 /nobreak >nul
goto loop
