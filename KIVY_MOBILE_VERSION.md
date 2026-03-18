# 东方财富股吧爬虫 - Kivy 移动端版本

## ✅ 已完成

- ✅ 保存当前增强版爬虫代码（备份文件）
- ✅ 创建 Kivy 移动端前端界面
- ✅ 创建移动端专用的 Flask API 接口
- ✅ 配置 buildozer.spec 文件
- ✅ 创建 requirements.txt 和打包说明文档

## 📁 项目文件

### 移动端目录结构

```
stock_guba_crawler/
├── mobile/                          # 【新增】移动端目录
│   ├── main.py                     # Kivy 应用主程序
│   ├── app_mobile_api.py           # Flask API 服务
│   ├── stockguba.kv                # Kivy 样式文件
│   ├── buildozer.spec              # Buildozer 配置
│   ├── requirements.txt            # Python 依赖
│   ├── README.md                   # 详细打包指南
│   ├── start_api.bat              # API 启动脚本（Windows）
│   └── data/                       # 【需创建】资源文件
│       ├── icon.png               # 应用图标（512x512）
│       └── presplash.png          # 启动画面（320x480）
│
├── crawler_enhanced.py             # 爬虫核心（增强版）
├── crawler_enhanced_backup.py      # 【备份】爬虫核心
├── app_enhanced.py                 # Web 后端（增强版）
├── app_enhanced_backup.py          # 【备份】Web 后端
└── templates/
    ├── index_enhanced.html         # Web 前端
    └── index_enhanced_backup.html  # 【备份】Web 前端
```

## 🚀 快速开始（3 步打包 APK）

### 步骤 1：准备环境

```bash
# 进入移动端目录
cd mobile

# 安装依赖
pip install kivy==2.2.0 requests buildozer
```

### 步骤 2：准备资源文件

创建 `mobile/data/` 目录，添加：
- **icon.png** (512x512 像素) - 应用图标
- **presplash.png** (320x480 像素) - 启动画面

### 步骤 3：打包 APK

#### 方法 A：本地打包（Linux/macOS）
```bash
buildozer -v android debug
```

#### 方法 B：使用 Docker（推荐 Windows 用户）
```bash
docker run --rm -v $(pwd):/home/user/hostcwd kivy/buildozer:latest android debug
```

APK 输出位置：`bin/stockguba-1.0.0-debug.apk`

## 📱 使用说明

### 1. 启动 API 服务

**Windows:**
```bash
cd mobile
start_api.bat
```

**Linux/macOS:**
```bash
cd mobile
python app_mobile_api.py
```

服务启动后会显示访问地址，例如：`http://192.168.1.100:5000`

### 2. 安装 APK 到手机

**方法 1：ADB 安装**
```bash
adb install bin/stockguba-1.0.0-debug.apk
```

**方法 2：手动安装**
- 将 APK 文件传输到手机
- 在文件管理器中点击安装

### 3. 配置应用

1. 打开应用
2. 修改服务器地址为步骤 1 中的 IP
3. 确保手机和电脑在同一 WiFi 网络

### 4. 开始使用

- 输入股票代码（6 位数字）
- 点击"查询"
- 查看发帖统计结果

## ⚙️ 配置说明

### 修改服务器地址

编辑 `mobile/main.py` 第 97 行：
```python
server_url = 'http://192.168.1.100:5000'  # 改为你的电脑 IP
```

### 获取电脑 IP

**Windows:**
```bash
ipconfig | findstr IPv4
```

**Linux/macOS:**
```bash
ifconfig | grep "inet "
```

### 自定义应用信息

编辑 `mobile/buildozer.spec`:
```ini
title = 东方财富股吧爬虫          # 应用名称
package.name = stockguba          # 包名
package.domain = org.example      # 域名
version = 1.0.0                   # 版本号
```

## 🔧 常见问题

### Q1: 无法连接到服务器

**原因：** 手机和电脑不在同一局域网

**解决：**
1. 确保连接同一个 WiFi
2. 关闭防火墙或允许 5000 端口
3. 使用正确的局域网 IP（不是 127.0.0.1）

### Q2: 打包时缺少依赖

**解决（Ubuntu/Debian）：**
```bash
sudo apt-get install -y \
    git ffmpeg libsdl2-dev libsdl2-image-dev \
    libsdl2-mixer-dev libsdl2-ttf-dev \
    libgl1-mesa-dev libgles2-mesa-dev \
    openjdk-11-jdk autoconf automake
```

### Q3: APK 安装失败

**解决：**
- 设置 → 安全 → 允许安装未知来源应用
- 或使用 ADB：`adb install -r bin/stockguba-1.0.0-debug.apk`

### Q4: 应用闪退

**排查：**
```bash
# 查看日志
adb logcat | grep python

# 检查 API 服务是否启动
# 检查网络连接
```

## 📊 功能特性

### ✅ 已实现功能

- ✅ 输入股票代码查询
- ✅ 显示总帖子数和一周内发帖数
- ✅ 每日发帖统计
- ✅ 爬取进度显示
- ✅ 错误提示和状态显示
- ✅ 美观的移动端界面
- ✅ 支持局域网访问

### 🔜 可扩展功能

- 添加历史查询记录
- 添加日期范围选择
- 导出数据到 Excel
- 添加收藏功能
- 支持多股票对比

## 📝 技术栈

### 前端
- **Kivy 2.2.0** - 跨平台 GUI 框架
- **KV Language** - 界面样式定义

### 后端
- **Flask** - Web 框架
- **Requests** - HTTP 请求
- **BeautifulSoup4** - HTML 解析
- **fake-useragent** - User-Agent 随机化

### 打包工具
- **Buildozer** - 自动化打包工具
- **python-for-android** - Python Android 运行时

## 🎯 性能优化

### APK 体积优化

```ini
# buildozer.spec
python.optimize = True
python.remove_debug = True
python.strip_libs = True
```

### 启动速度优化

```python
# main.py
from kivy.config import Config
Config.set('graphics', 'width', '1080')
Config.set('graphics', 'height', '1920')
```

### 爬取速度优化

```python
# app_mobile_api.py
max_pages = data.get('max_pages', 10)  # 减少页数可加快速度
```

## 📄 文件说明

| 文件 | 说明 |
|------|------|
| `main.py` | Kivy 应用主程序，包含 UI 和查询逻辑 |
| `app_mobile_api.py` | Flask API 服务，提供 RESTful 接口 |
| `stockguba.kv` | Kivy 样式文件，定义界面外观 |
| `buildozer.spec` | Buildozer 配置文件 |
| `requirements.txt` | Python 依赖列表 |
| `README.md` | 详细打包指南 |
| `start_api.bat` | Windows API 启动脚本 |

## 🔗 相关资源

- [Kivy 官方文档](https://kivy.org/doc/stable/)
- [Buildozer 文档](https://buildozer.readthedocs.io/)
- [详细打包指南](mobile/README.md)

## 📞 技术支持

查看详细日志：
- Buildozer 日志：`.buildozer/android/platform/build-*/dists/*/build.log`
- ADB 日志：`adb logcat`
- Flask 日志：终端输出

## ⚠️ 注意事项

1. **仅供学习交流** - 请勿用于商业用途
2. **合理使用** - 避免频繁爬取导致 IP 被封
3. **网络环境** - 确保手机和电脑在同一局域网
4. **防火墙设置** - 允许 5000 端口访问

## 📝 更新日志

### v1.0.0 (2026-03-15)
- ✅ 初始版本发布
- ✅ 支持股票查询
- ✅ 支持每日统计
- ✅ 支持局域网访问
- ✅ 优化移动端界面

---

**创建日期：** 2026-03-15  
**版本：** 1.0.0  
**作者：** AI Assistant
