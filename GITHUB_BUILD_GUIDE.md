# 📱 GitHub Actions 自动打包 APK 指南

## ✅ 已配置完成

已经为您创建了 GitHub Actions 自动打包配置文件！

## 🚀 使用步骤

### 步骤 1：上传代码到 GitHub

```bash
# 初始化 git 仓库
cd c:\Users\13728\Documents\trae_projects\AI\stock_guba_crawler
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit - 东方财富股吧爬虫 V2.0"

# 添加远程仓库（替换为你的 GitHub 仓库地址）
git remote add origin https://github.com/你的用户名/你的仓库名.git

# 推送到 GitHub
git push -u origin main
```

### 步骤 2：触发自动打包

推送代码后，GitHub Actions 会自动开始打包：

1. 访问你的仓库页面
2. 点击 **"Actions"** 标签
3. 看到 "Build Android APK" 工作流正在运行
4. 等待约 20-30 分钟

### 步骤 3：下载 APK

打包完成后，有两种方式下载：

#### 方式 A：从 Actions 下载（推荐）

1. 在 Actions 页面点击完成的构建
2. 滚动到底部 "Artifacts" 区域
3. 点击 **"app"** 下载 APK 文件
4. 解压后得到 `stockguba-1.0.0-debug.apk`

#### 方式 B：从 Release 下载（需要创建 Tag）

```bash
# 创建版本标签
git tag v1.0.0
git push origin v1.0.0
```

然后：
1. 访问仓库的 **Releases** 页面
2. 找到 v1.0.0 版本
3. 在 Assets 中下载 APK

---

## 📋 配置文件说明

### 已创建的文件

1. **`.github/workflows/build-apk.yml`**
   - GitHub Actions 工作流配置
   - 定义打包流程和步骤

2. **`mobile/buildozer.spec`**
   - Buildozer 配置文件
   - 已优化为简洁版本

### 打包流程

```yaml
1. 设置 Python 3.8 环境
2. 安装系统依赖（SDL2, Java 等）
3. 安装 Buildozer 和 Cython
4. 配置 buildozer.spec
5. 执行打包命令
6. 上传 APK 到 Artifacts
7. （可选）创建 Release
```

---

## ⚙️ 自定义配置

### 修改应用名称

编辑 `mobile/buildozer.spec`:
```ini
title = 你的应用名称
package.name = yourappname
package.domain = com.yourcompany
```

### 修改版本号

```bash
# 方法 1：直接修改 spec 文件
version = 2.0.0

# 方法 2：使用 git tag
git tag v2.0.0
git push origin v2.0.0
```

### 添加应用图标

1. 准备图标文件：
   - `mobile/data/icon.png` (512x512 像素)
   - `mobile/data/presplash.png` (320x480 像素)

2. 修改 `mobile/buildozer.spec`:
```ini
presplash.filename = %(source.dir)s/data/presplash.png
icon.filename = %(source.dir)s/data/icon.png
```

---

## 🔧 常见问题

### Q1: Actions 没有触发？

**解决：**
- 检查 `.github/workflows/build-apk.yml` 文件是否存在
- 确保推送到 `main` 或 `master` 分支
- 检查仓库 Settings → Actions 是否启用

### Q2: 打包失败？

**查看日志：**
1. Actions 页面
2. 点击失败的构建
3. 查看具体错误信息

**常见错误：**
- 依赖安装失败 → 检查网络连接
- buildozer.spec 配置错误 → 检查语法
- 内存不足 → 增加 GitHub Actions runner 内存

### Q3: APK 太大？

**优化方法：**
```ini
# buildozer.spec
python.optimize = 1
python.remove_debug = 1
```

### Q4: 如何打包 Release 版本？

```bash
# 创建签名密钥（本地）
keytool -genkey -v -keystore stockguba.keystore -alias stockguba

# 在 GitHub Secrets 中添加密钥
# Settings → Secrets and variables → Actions
# 添加：
# - KEYSTORE (base64 编码的密钥文件)
# - KEYSTORE_PASSWORD
# - KEY_ALIAS
# - KEY_PASSWORD
```

---

## 📊 打包时间

| 阶段 | 预计时间 |
|------|----------|
| 环境准备 | 3-5 分钟 |
| 依赖安装 | 5-8 分钟 |
| 下载 Android SDK | 5-10 分钟 |
| 编译 APK | 5-10 分钟 |
| **总计** | **20-30 分钟** |

---

## 🎯 快速测试

### 测试打包流程

```bash
# 1. 创建测试分支
git checkout -b test-build

# 2. 推送触发打包
git push origin test-build

# 3. 查看 Actions 页面
# 访问：https://github.com/你的用户名/你的仓库名/actions
```

---

## 📝 后续步骤

1. ✅ 上传代码到 GitHub
2. ✅ 触发自动打包
3. ✅ 下载 APK 测试
4. ⏳ 创建 Release 版本
5. ⏳ 添加应用图标和启动画面
6. ⏳ 配置签名（发布正式版）

---

## 💡 提示

- **免费额度**: GitHub Actions 每月提供 2000 分钟免费时长
- **并发限制**: 最多 20 个并发任务
- **存储限制**: Artifacts 保留 90 天

---

**现在就可以上传代码到 GitHub 开始打包了！** 🚀

有任何问题随时告诉我！
