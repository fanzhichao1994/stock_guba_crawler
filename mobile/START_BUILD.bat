@echo off
chcp 65001 >nul
echo ============================================================
echo 东方财富股吧爬虫 - APK 打包工具
echo ============================================================
echo.
echo 即将开始打包 APK...
echo.
echo 注意事项：
echo   1. 第一次打包需要下载 Android SDK（约 2-3GB）
echo   2. 打包过程大约需要 30-60 分钟
echo   3. 请保持网络连接稳定
echo   4. 打包过程中请勿关闭此窗口
echo.
echo 打包完成后，APK 文件位置：
echo   mobile\bin\stockguba-1.0.0-debug.apk
echo.
pause

echo.
echo 正在启动 WSL 打包...
wsl bash /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile/build_apk.sh

echo.
echo ============================================================
echo 打包完成！
echo ============================================================
echo.
pause
