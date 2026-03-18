#!/bin/bash

echo "============================================================"
echo "东方财富股吧爬虫 - APK 打包脚本"
echo "============================================================"
echo ""

# 进入项目目录
cd /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile

echo "步骤 1/5: 创建虚拟环境..."
python3 -m venv venv
source venv/bin/activate

echo "步骤 2/5: 安装 Buildozer..."
pip install buildozer

echo "步骤 3/5: 安装系统依赖..."
sudo apt-get update
sudo apt-get install -y git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev openjdk-11-jdk autoconf automake build-essential ccache cmake libtool pkg-config

echo "步骤 4/5: 初始化 Buildozer..."
buildozer init

echo "步骤 5/5: 开始打包 APK..."
echo "注意：第一次打包需要下载 Android SDK（约 2-3GB），可能需要 30-60 分钟"
buildozer -v android debug

echo ""
echo "============================================================"
echo "打包完成！"
echo "============================================================"
echo ""
echo "APK 文件位置："
echo "  bin/stockguba-1.0.0-debug.apk"
echo ""
echo "完整路径："
echo "  /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile/bin/stockguba-1.0.0-debug.apk"
echo ""
echo "Windows 路径："
echo "  c:\\Users\\13728\\Documents\\trae_projects\\AI\\stock_guba_crawler\\mobile\\bin\\stockguba-1.0.0-debug.apk"
echo ""
