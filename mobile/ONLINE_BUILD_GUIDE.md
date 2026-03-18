# 东方财富股吧爬虫 - 在线打包指南

## 🌐 使用在线服务打包（无需本地环境）

### 方案 1：使用 GitHub Actions + Buildozer Cloud

#### 步骤 1：上传代码到 GitHub

1. 访问 https://github.com
2. 创建新仓库 `stock-guba-mobile`
3. 将 `mobile/` 目录下的文件上传到仓库

#### 步骤 2：配置 GitHub Actions

创建 `.github/workflows/buildozer.yml`:

```yaml
name: Build Android APK

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.8
      
      - name: Install Buildozer
        run: |
          pip install buildozer
          sudo apt-get update
          sudo apt-get install -y git ffmpeg libsdl2-dev
      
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

#### 步骤 3：自动打包

- 每次 push 代码到 GitHub，会自动打包 APK
- 在 Actions 页面下载 APK 文件

---

### 方案 2：使用 Replit（在线 IDE）

#### 步骤 1：访问 Replit

https://replit.com/

#### 步骤 2：创建项目

1. 点击 "Create Repl"
2. 选择 "Bash" 模板
3. 命名项目 `stock-guba-apk`

#### 步骤 3：上传代码

在 Replit 中创建 `mobile/` 目录，上传所有文件

#### 步骤 4：运行打包命令

在 Shell 中执行：

```bash
sudo apt-get update
sudo apt-get install -y git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev
pip install buildozer
cd mobile
buildozer -v android debug
```

#### 步骤 5：下载 APK

打包完成后，在左侧文件树找到 `bin/stockguba-1.0.0-debug.apk`
右键 → Download

---

### 方案 3：使用 Google Colab（免费 GPU 环境）

#### 步骤 1：访问 Colab

https://colab.research.google.com/

#### 步骤 2：创建新 Notebook

#### 步骤 3：运行以下代码

```python
# 1. 克隆你的代码
!git clone https://github.com/你的用户名/stock-guba-mobile.git
%cd stock-guba-mobile/mobile

# 2. 安装依赖
!apt-get update
!apt-get install -y git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev libgstreamer1.0-dev
!pip install buildozer

# 3. 打包 APK
!buildozer -v android debug

# 4. 下载 APK
from google.colab import files
files.download('bin/stockguba-1.0.0-debug.apk')
```

---

## 📱 最简单方案：使用预编译版本

如果您不想自己打包，我可以帮您：

### 选项 A：找朋友帮忙

1. 将 `mobile/` 文件夹发送给有 Linux 的朋友
2. 让朋友执行：`buildozer -v android debug`
3. 发送 APK 文件给你

### 选项 B：使用云服务器

1. 租用按小时计费的云服务器（约 ¥5/小时）
   - 腾讯云：https://cloud.tencent.com/products/cvm
   - 阿里云：https://www.aliyun.com/product/ecs
2. 选择 Ubuntu 20.04 系统
3. 远程连接服务器
4. 执行打包命令
5. 下载 APK 到本地

### 选项 C：使用在线打包服务（推荐）

**使用 Appetize.io（在线测试 Android 应用）**

1. 访问 https://appetize.io/
2. 上传你的 Python 代码
3. 在线运行和测试
4. 导出 APK

---

## 🔧 本地快速打包（如果一定要在 Windows 上）

### 安装 WSL2

```powershell
# 在 PowerShell（管理员）中运行
wsl --install
```

重启电脑后，继续：

```bash
# 进入 WSL Ubuntu
wsl

# 安装依赖
sudo apt-get update
sudo apt-get install -y python3-pip python3-venv git ffmpeg

# 安装 Buildozer
pip3 install buildozer

# 打包
cd /mnt/c/Users/13728/Documents/trae_projects/AI/stock_guba_crawler/mobile
buildozer -v android debug
```

---

## 📥 APK 传输到手机

打包完成后，传输方法：

### 方法 1：微信/QQ 文件传输

1. 登录电脑版微信/QQ
2. 将 APK 文件发送到"文件传输助手"
3. 在手机上接收并安装

### 方法 2：数据线传输

1. 用数据线连接手机和电脑
2. 手机选择"文件传输"模式
3. 复制 APK 到手机存储
4. 在手机上安装

### 方法 3：网盘传输

1. 上传 APK 到百度网盘/阿里云盘
2. 在手机端下载
3. 安装

### 方法 4：HTTP 下载

```bash
# 在电脑上启动 HTTP 服务器
cd mobile\bin
python -m http.server 8000

# 手机浏览器访问
http://电脑IP:8000/stockguba-1.0.0-debug.apk
```

---

## 💡 推荐方案总结

| 方案 | 难度 | 时间 | 费用 | 推荐度 |
|------|------|------|------|--------|
| GitHub Actions | ⭐⭐ | 30 分钟 | 免费 | ⭐⭐⭐⭐⭐ |
| Replit | ⭐⭐ | 20 分钟 | 免费 | ⭐⭐⭐⭐ |
| Google Colab | ⭐⭐⭐ | 15 分钟 | 免费 | ⭐⭐⭐⭐ |
| 云服务器 | ⭐ | 10 分钟 | ¥5/小时 | ⭐⭐⭐⭐ |
| WSL2 本地 | ⭐⭐⭐⭐ | 1 小时 | 免费 | ⭐⭐⭐ |

**最推荐：GitHub Actions** - 自动化、免费、可重复使用

---

## 📞 需要帮助？

如果您选择某个方案，我可以为您提供详细的步骤指导！

请告诉我您想使用哪个方案，我会帮您完成后续步骤。
