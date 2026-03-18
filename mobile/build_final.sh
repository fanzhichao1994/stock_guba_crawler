#!/bin/bash

echo "修复 distutils 问题..."

# 在虚拟环境中创建 distutils 兼容模块
cat > /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile/venv/lib/python3.12/site-packages/distutils.py << 'EOF'
# distutils compatibility module for Python 3.12
from setuptools import distutils
EOF

echo "进入项目目录..."
cd /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile

echo "激活虚拟环境..."
source venv/bin/activate

echo "开始打包 APK..."
echo "注意：第一次打包需要 30-60 分钟"
buildozer -v android debug

echo ""
echo "打包完成！"
echo "APK 位置：bin/stockguba-1.0.0-debug.apk"
