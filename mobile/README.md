# 东方财富股吧爬虫 - Kivy 移动端打包指南

## 📱 项目结构

```
stock_guba_crawler/
├── mobile/                      # 移动端目录
│   ├── main.py                 # Kivy 应用主程序
│   ├── app_mobile_api.py       # Flask API 服务
│   ├── buildozer.spec          # Buildozer 配置文件
│   ├── requirements.txt        # Python 依赖
│   └── data/                   # 资源文件（图标等）
│       ├── icon.png
│       └── presplash.png
├── crawler_enhanced.py         # 爬虫核心代码
└── app_enhanced.py             # Web 后端
```

## 🚀 快速开始

### 方案 A：在 Linux/macOS 上打包（推荐）

#### 1. 安装依赖

```bash
# 安装 Python 依赖
cd mobile
pip install -r requirements.txt

# 安装 Buildozer
pip install buildozer

# 安装额外工具（Ubuntu/Debian）
sudo apt-get update
sudo apt-get install -y \
    git ffmpeg libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev \
    libsdl2-ttf-dev libgl1-mesa-dev libgles2-mesa-dev \
    libgstreamer1.0-dev gstreamer1.0-plugins-base gstreamer1.0-plugins-good \
    openjdk-11-jdk autoconf automake build-essential ccache \
    cmake curl libtool pkg-config python3-dev python3-pip \
    python3-setuptools python3-venv virtualenv zip unzip
```

#### 2. 准备资源文件

创建 `mobile/data/` 目录，添加：
- `icon.png` (512x512 像素) - 应用图标
- `presplash.png` (320x480 像素) - 启动画面

#### 3. 配置 buildozer.spec

编辑 `mobile/buildozer.spec`，修改：
```ini
title = 东方财富股吧爬虫
package.name = stockguba
package.domain = org.example
version = 1.0.0

requirements = python3,kivy==2.2.0,requests,urllib3,chardet,idna,certifi

android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 31
android.minapi = 21
android.ndk = 23b
android.arch = arm64-v8a
```

#### 4. 打包 APK

```bash
cd mobile

# 初始化（如果还没有 buildozer.spec）
buildozer init

# 打包调试版 APK
buildozer -v android debug

# 打包 release 版 APK（需要签名）
buildozer -v android release
```

#### 5. 获取 APK

打包完成后，APK 文件位于：
```
bin/stockguba-1.0.0-debug.apk
```

---

### 方案 B：使用 Docker 打包（最简单）

#### 1. 安装 Docker

```bash
# Ubuntu/Debian
sudo apt-get install docker.io

# Windows/macOS
# 下载 Docker Desktop: https://www.docker.com/products/docker-desktop
```

#### 2. 使用 Docker 打包

```bash
cd mobile

# 使用官方 Buildozer Docker 镜像
docker run --rm -v $(pwd):/home/user/hostcwd \
    kivy/buildozer:latest android debug
```

#### 3. 获取 APK

APK 文件同样位于 `bin/` 目录。

---

### 方案 C：在 Windows 上使用 WSL 打包

#### 1. 安装 WSL2

```powershell
# 在 PowerShell（管理员）中运行
wsl --install
```

#### 2. 安装 Ubuntu

从 Microsoft Store 安装 Ubuntu 22.04 LTS。

#### 3. 在 WSL 中打包

```bash
# 进入 WSL 终端
cd /mnt/c/Users/你的用户名/Documents/trae_projects/AI/stock_guba_crawler/mobile

# 安装依赖
sudo apt-get update
sudo apt-get install -y python3-pip python3-venv
pip3 install buildozer

# 安装系统依赖
sudo apt-get install -y git ffmpeg libsdl2-dev libsdl2-image-dev

# 打包
buildozer -v android debug
```

---

## 🔧 配置说明

### 修改 API 服务器地址

在 `main.py` 中修改服务器地址：

```python
# 第 97 行
server_url = 'http://192.168.1.100:5000'  # 修改为你的电脑 IP
```

**获取电脑 IP：**
```bash
# Windows
ipconfig

# Linux/macOS
ifconfig
```

**注意：** 手机和电脑必须在同一局域网内。

### 自定义图标和启动画面

1. **图标** (`data/icon.png`):
   - 尺寸：512x512 像素
   - 格式：PNG
   - 建议：圆角设计

2. **启动画面** (`data/presplash.png`):
   - 尺寸：320x480 像素
   - 格式：PNG
   - 背景色：白色 (#FFFFFF)

### 应用签名（发布正式版本）

1. **生成签名密钥**：
```bash
keytool -genkey -v -keystore stockguba.keystore \
    -alias stockguba -keyalg RSA -keysize 2048 -validity 10000
```

2. **配置 buildozer.spec**：
```ini
android.release_artifact = apk
android.signing.debug = False
android.keystore_path = /path/to/stockguba.keystore
android.keystore_alias = stockguba
android.keystore_password = 你的密码
android.key_password = 你的密码
```

3. **打包 release 版**：
```bash
buildozer -v android release
```

---

## 📱 使用方法

### 1. 启动 Flask API 服务

在电脑上运行：
```bash
cd ..  # 返回 stock_guba_crawler 目录
python mobile/app_mobile_api.py
```

记下显示的 IP 地址，例如：`http://192.168.1.100:5000`

### 2. 安装 APK 到手机

**方法 1：USB 传输**
```bash
# 将 APK 复制到手机
adb install bin/stockguba-1.0.0-debug.apk
```

**方法 2：直接下载**
- 将 APK 上传到网盘或发送到手机
- 在手机上下载安装

### 3. 配置应用

打开应用，修改服务器地址为步骤 1 中的 IP。

### 4. 开始使用

- 输入股票代码（6 位数字）
- 点击"查询"
- 查看结果

---

## ⚠️ 常见问题

### 问题 1：无法连接到服务器

**原因：** 手机和电脑不在同一局域网

**解决：**
- 确保手机和电脑连接同一个 WiFi
- 检查防火墙设置，允许 5000 端口
- 使用电脑的局域网 IP（不是 127.0.0.1）

```bash
# Windows 查看 IP
ipconfig | findstr IPv4

# Linux/macOS 查看 IP
ifconfig | grep "inet "
```

### 问题 2：打包失败 - 缺少依赖

**解决：**
```bash
# Ubuntu/Debian
sudo apt-get install -y python3-dev python3-pip

# 安装 Python 依赖
pip3 install --upgrade pip setuptools
pip3 install Cython
```

### 问题 3：APK 安装失败

**原因：** 手机禁止安装未知来源应用

**解决：**
- 设置 → 安全 → 允许安装未知来源应用
- 或使用 ADB 安装：`adb install -r bin/stockguba-1.0.0-debug.apk`

### 问题 4：应用闪退

**解决：**
- 检查 `logcat` 日志：`adb logcat | grep python`
- 确保 API 服务器已启动
- 检查网络连接

### 问题 5：爬取速度慢

**优化：**
- 在 `app_mobile_api.py` 中调整 `max_pages` 参数
- 减少查询频率，避免 IP 被封
- 使用代理 IP

---

##  高级配置

### 修改爬取参数

编辑 `app_mobile_api.py`：
```python
# 默认爬取页数
max_pages = data.get('max_pages', 10)  # 改为 5 可加快速度
```

### 添加更多功能

在 `main.py` 中添加：
```python
# 添加日期选择器
# 添加导出功能
# 添加历史记录
```

### 美化界面

使用 Kivy 的 KV 语言创建样式文件 `stockguba.kv`：
```kv
<QueryScreen>:
    canvas.before:
        Color:
            rgba: 1, 1, 1, 1
        Rectangle:
            pos: self.pos
            size: self.size
```

---

## 📊 性能优化

### 1. 减少 APK 体积

```ini
# buildozer.spec
python.optimize = True
python.remove_debug = True
python.strip_libs = True
```

### 2. 加快启动速度

```python
# main.py
from kivy.config import Config
Config.set('graphics', 'width', '1080')
Config.set('graphics', 'height', '1920')
```

### 3. 后台运行

```ini
# buildozer.spec
android.add_services = org.kivy.android.PythonService
```

---

## 📝 发布到应用商店

### 1. 准备材料

- APK 文件（release 签名版）
- 应用图标（512x512）
- 应用截图（至少 2 张）
- 应用描述

### 2. 应用商店

- **Google Play**: https://play.google.com/console
- **华为应用市场**: https://developer.huawei.com/consumer/cn
- **小米应用商店**: https://dev.mi.com/console/appservice/publish.html
- **应用宝**: https://open.qq.com/

### 3. 隐私政策

确保添加隐私政策，说明：
- 收集的数据类型
- 数据用途
- 数据存储方式

---

## 🔗 相关资源

- [Kivy 官方文档](https://kivy.org/doc/stable/)
- [Buildozer 文档](https://buildozer.readthedocs.io/)
- [Python-for-Android](https://python-for-android.readthedocs.io/)
- [Kivy 示例项目](https://github.com/kivy/kivy/tree/master/examples)

---

## 📞 技术支持

如有问题，请查看：
1. Buildozer 日志：`.buildozer/android/platform/build-*/dists/*/build.log`
2. ADB 日志：`adb logcat`
3. Flask 日志：终端输出

---

## 📄 许可证

本项目仅供学习交流使用，请勿用于商业用途。

---

**最后更新：** 2026-03-15
**版本：** 1.0.0
