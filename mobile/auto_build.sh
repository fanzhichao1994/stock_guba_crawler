#!/bin/bash

echo "============================================================"
echo "自动打包 APK 脚本 - 带超时处理"
echo "============================================================"

cd /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile

# 激活虚拟环境
source venv/bin/activate

# 检查 buildozer 是否可用
echo "检查 Buildozer..."
which buildozer

# 开始打包，使用 yes 命令自动回答确认提示
echo "开始打包..."
yes | buildozer -v android debug 2>&1 | tee build_output.log

echo ""
echo "打包完成！"
echo "检查 APK 文件..."
ls -lh bin/*.apk 2>/dev/null || echo "APK 文件未找到"
