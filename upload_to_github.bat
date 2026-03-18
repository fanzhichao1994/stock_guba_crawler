@echo off
chcp 65001 >nul
echo ============================================================
echo 东方财富股吧爬虫 - 上传到 GitHub 指南
echo ============================================================
echo.
echo 由于您的系统未安装 Git，请按以下步骤手动上传：
echo.
echo 步骤 1：安装 Git
echo ============================================================
echo 1. 访问 Git 官网：https://git-scm.com/download/win
echo 2. 下载并安装 Git for Windows
echo 3. 安装完成后重启 PowerShell
echo.
echo 步骤 2：初始化仓库并上传
echo ============================================================
echo 安装 Git 后，在 PowerShell 中执行以下命令：
echo.
echo cd c:\Users\13728\Documents\trae_projects\AI\stock_guba_crawler
echo git init
echo git add .
echo git commit -m "Initial commit - V2.0 历史查询版"
echo git remote add origin https://github.com/fanzhichao1994/stock_guba_crawler.git
echo git push -u origin main
echo.
echo ============================================================
echo 步骤 3：查看打包进度
echo ============================================================
echo 1. 访问：https://github.com/fanzhichao1994/stock_guba_crawler/actions
echo 2. 查看 "Build Android APK" 工作流
echo 3. 等待 20-30 分钟
echo 4. 在 Artifacts 中下载 APK
echo.
echo ============================================================
echo 如果不方便安装 Git，也可以使用以下方法：
echo ============================================================
echo.
echo 方法 2：使用 GitHub 网页上传
echo ============================================================
echo 1. 访问：https://github.com/fanzhichao1994/stock_guba_crawler
echo 2. 点击 "uploading an existing file"
echo 3. 拖拽项目文件到浏览器
echo 4. 点击 "Commit changes"
echo 5. 手动触发 Actions 打包
echo.
echo ============================================================
echo 方法 3：使用 GitHub Desktop（推荐新手）
echo ============================================================
echo 1. 下载 GitHub Desktop: https://desktop.github.com/
echo 2. 登录 GitHub 账号
echo 3. 添加本地项目文件夹
echo 4. 点击 Commit 和 Push
echo.
pause
