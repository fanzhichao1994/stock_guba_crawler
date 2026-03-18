@echo off
chcp 65001 >nul
echo ============================================================
echo 东方财富股吧爬虫 - 移动端 API 服务启动器
echo ============================================================
echo.

cd /d %~dp0

echo 正在启动 Flask API 服务...
echo.

python app_mobile_api.py

pause
