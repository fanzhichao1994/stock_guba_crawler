@echo off
chcp 65001 >nul
echo ============================================================
echo 使用 WSL 打包 APK - 自动化脚本
echo ============================================================
echo.

echo 正在 WSL 中安装依赖...
wsl ubuntu --exec bash -c "
sudo apt-get update &&
sudo apt-get install -y python3-pip python3-venv git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev libgstreamer1.0-dev gstreamer1.0-plugins-base gstreamer1.0-plugins-good openjdk-11-jdk autoconf automake build-essential ccache cmake libtool pkg-config
"

echo.
echo 依赖安装完成！
echo.
echo 正在安装 Buildozer...
wsl ubuntu --exec bash -c "
pip3 install buildozer
"

echo.
echo ============================================================
echo 安装完成！现在可以运行打包命令
echo ============================================================
echo.
echo 打包命令:
echo   cd mobile
echo   wsl ubuntu --exec bash -c "buildozer -v android debug"
echo.
echo APK 输出位置:
echo   bin\stockguba-1.0.0-debug.apk
echo.
pause
