# 📤 上传到 GitHub 的三种方法

## 方法 1：使用 Git 命令行（推荐）

### 安装 Git

1. **下载 Git**
   - 访问：https://git-scm.com/download/win
   - 下载 Windows 版安装包

2. **安装**
   - 双击运行安装程序
   - 一路点击 "Next" 即可
   - 默认选项就很好

3. **验证安装**
   ```powershell
   git --version
   ```

### 上传代码

```powershell
# 进入项目目录
cd c:\Users\13728\Documents\trae_projects\AI\stock_guba_crawler

# 初始化仓库
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit - V2.0 历史查询版"

# 关联远程仓库
git remote add origin https://github.com/fanzhichao1994/stock_guba_crawler.git

# 推送到 GitHub
git push -u origin main
```

---

## 方法 2：使用 GitHub Desktop（最简单）

### 下载和安装

1. **下载 GitHub Desktop**
   - 访问：https://desktop.github.com/
   - 下载安装程序

2. **安装并登录**
   - 双击安装
   - 使用 GitHub 账号登录

### 上传项目

1. **添加项目**
   - 点击 "Add an Existing Repository"
   - 浏览并选择项目文件夹
   - 点击 "Add repository"

2. **提交更改**
   - 在 Changes 标签页
   - 输入提交信息："Initial commit - V2.0 历史查询版"
   - 点击 "Commit to main"

3. **推送到 GitHub**
   - 点击右上角 "Publish repository"
   - 确认仓库名称
   - 点击 "Publish"

---

## 方法 3：使用 GitHub 网页上传（无需安装）

### 步骤

1. **访问仓库**
   - https://github.com/fanzhichao1994/stock_guba_crawler

2. **上传文件**
   - 点击 "uploading an existing file"
   - 将项目文件拖拽到浏览器
   - 或者点击 "choose your files" 选择文件

3. **提交**
   - 输入提交信息："Initial commit - V2.0 历史查询版"
   - 点击 "Commit changes"

---

## 🚀 上传后触发自动打包

### 方式 1：自动触发（推荐）

推送代码后，GitHub Actions 会自动开始打包！

1. **访问 Actions 页面**
   - https://github.com/fanzhichao1994/stock_guba_crawler/actions

2. **查看进度**
   - 点击 "Build Android APK" 工作流
   - 等待 20-30 分钟

3. **下载 APK**
   - 点击完成的构建
   - 滚动到底部 "Artifacts"
   - 点击 "app" 下载

### 方式 2：手动触发

如果自动触发失败，可以手动运行：

1. 访问 Actions 页面
2. 点击 "Build Android APK"
3. 点击 "Run workflow" 按钮
4. 选择 main 分支
5. 点击 "Run workflow"

---

## ⚠️ 常见问题

### Q1: Git 未找到？

**解决：**
- 安装 Git 后重启 PowerShell
- 或者使用 GitHub Desktop

### Q2: 推送失败？

**可能原因：**
- 网络连接问题
- 仓库权限问题

**解决：**
```bash
# 检查远程仓库
git remote -v

# 重新设置远程仓库
git remote set-url origin https://github.com/fanzhichao1994/stock_guba_crawler.git
```

### Q3: Actions 没有运行？

**检查：**
1. 仓库 Settings → Actions → General
2. 确保 "Allow all actions and reusable workflows" 已启用
3. 检查 .github/workflows/build-apk.yml 是否存在

---

## 📋 推荐方案

| 方法 | 难度 | 推荐度 | 适用场景 |
|------|------|--------|----------|
| GitHub Desktop | ⭐ | ⭐⭐⭐⭐⭐ | 新手用户 |
| Git 命令行 | ⭐⭐ | ⭐⭐⭐⭐ | 开发者 |
| 网页上传 | ⭐ | ⭐⭐⭐ | 临时使用 |

---

## 🎯 快速开始

**最简单的方案：**

1. 下载 GitHub Desktop
2. 登录并添加项目
3. 提交并推送
4. 访问 Actions 页面等待打包完成

---

**选择一种方法开始上传吧！** 🚀

上传完成后告诉我，我会帮您检查打包状态！
