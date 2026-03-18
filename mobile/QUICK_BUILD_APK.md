# 🚀 快速打包 APK - 3 种简单方案

## 方案 1：使用 GitHub Actions（推荐 - 全自动）

### 步骤：

1. **上传代码到 GitHub**
   - 访问 https://github.com
   - 创建新仓库 `stock-guba-app`
   - 上传 `mobile/` 目录所有文件

2. **创建自动打包配置**
   
   创建文件 `.github/workflows/build-apk.yml`:
   ```yaml
   name: Build Android APK

   on:
     push:
       branches: [ main ]

   jobs:
     build:
       runs-on: ubuntu-22.04
       
       steps:
       - uses: actions/checkout@v2
       
       - name: Set up Python
         uses: actions/setup-python@v2
         with:
           python-version: 3.8
       
       - name: Install dependencies
         run: |
           sudo apt-get update
           sudo apt-get install -y git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev libgstreamer1.0-dev gstreamer1.0-plugins-base gstreamer1.0-plugins-good openjdk-11-jdk autoconf automake build-essential ccache cmake libtool pkg-config
           pip install buildozer
       
       - name: Build APK
         run: |
           cd mobile
           buildozer -v android debug
       
       - name: Upload APK
         uses: actions/upload-artifact@v2
         with:
           name: app
           path: mobile/bin/*.apk
   ```

3. **推送代码**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push
   ```

4. **下载 APK**
   - 访问仓库的 Actions 页面
   - 选择最新的构建
   - 下载 APK 文件

---

## 方案 2：使用 Replit 在线 IDE（最简单）

### 步骤：

1. **访问 Replit**
   - 打开 https://replit.com
   - 注册/登录账号

2. **创建项目**
   - 点击 "Create Repl"
   - 搜索 "Bash"
   - 命名项目 `stock-guba-apk`

3. **上传代码**
   - 点击 "Add folder"
   - 创建 `mobile` 文件夹
   - 上传所有文件

4. **运行打包命令**
   
   在 Shell 中执行：
   ```bash
   # 安装依赖
   sudo apt-get update
   sudo apt-get install -y git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev openjdk-11-jdk
   
   # 安装 Buildozer
   pip install buildozer
   
   # 进入项目目录
   cd mobile
   
   # 打包
   buildozer -v android debug
   ```

5. **下载 APK**
   - 在左侧文件树找到 `bin/stockguba-1.0.0-debug.apk`
   - 右键 → Download

---

## 方案 3：使用 Google Colab（免费 GPU）

### 步骤：

1. **创建 Colab Notebook**
   - 访问 https://colab.research.google.com
   - 点击 "New Notebook"

2. **运行打包代码**
   
   复制以下代码到单元格：
   ```python
   # 1. 克隆代码（需要先上传到 GitHub）
   !git clone https://github.com/你的用户名/stock-guba-app.git
   %cd stock-guba-app/mobile
   
   # 2. 安装依赖
   !apt-get update
   !apt-get install -y git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev openjdk-11-jdk
   
   # 3. 安装 Buildozer
   !pip install buildozer
   
   # 4. 打包 APK
   !buildozer -v android debug
   
   # 5. 下载 APK
   from google.colab import files
   files.download('bin/stockguba-1.0.0-debug.apk')
   ```

3. **运行并下载**
   - 点击运行按钮
   - 等待打包完成
   - APK 会自动下载到本地

---

## 💡 推荐方案总结

| 方案 | 难度 | 时间 | 费用 | 推荐度 |
|------|------|------|------|--------|
| GitHub Actions | ⭐⭐ | 30 分钟 | 免费 | ⭐⭐⭐⭐⭐ |
| Replit | ⭐ | 15 分钟 | 免费 | ⭐⭐⭐⭐ |
| Google Colab | ⭐⭐ | 20 分钟 | 免费 | ⭐⭐⭐⭐ |

**最推荐：GitHub Actions**
- ✅ 完全自动化
- ✅ 每次 push 自动打包
- ✅ 无需手动操作
- ✅ 可重复使用

---

## 📱 获取 APK 后的操作

下载 APK 后，传输到手机：

### 方法 1：微信/QQ
- 发送到"文件传输助手"
- 在手机上接收并安装

### 方法 2：数据线
- 连接手机和电脑
- 复制 APK 到手机存储
- 在手机上安装

### 方法 3：网盘
- 上传到百度网盘
- 手机端下载并安装

---

## ⚠️ 注意事项

1. **第一次打包较慢** - 需要下载 Android SDK（约 2-3GB）
2. **需要网络稳定** - 建议使用稳定的网络环境
3. **可能需要多次尝试** - 如果失败，查看错误日志重试

---

## 📞 需要帮助？

如果遇到问题，请告诉我具体的错误信息！
