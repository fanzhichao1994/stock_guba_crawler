#!/bin/bash

echo "============================================================"
echo "东方财富股吧爬虫 - APK 打包进度实时监控"
echo "============================================================"
echo ""
echo "打包日志将实时显示在此窗口..."
echo "按 Ctrl+C 可以停止查看（打包会在后台继续）"
echo "============================================================"
echo ""

cd /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile
source venv/bin/activate

# 启动打包并实时显示日志
buildozer -v android debug 2>&1 | tee >(while read line; do
  echo "$(date '+%H:%M:%S') $line"
done)

echo ""
echo "============================================================"
echo "打包完成！"
echo "============================================================"
echo ""
echo "APK 文件位置："
ls -lh bin/*.apk 2>/dev/null || echo "暂未找到 APK 文件"
echo ""
