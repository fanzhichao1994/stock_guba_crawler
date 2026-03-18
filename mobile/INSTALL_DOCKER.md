# Docker Desktop 安装指南

## 📥 手动下载安装（推荐）

由于自动下载较慢，建议您手动下载 Docker Desktop。

### 步骤 1：下载 Docker Desktop

访问官方下载页面：
https://www.docker.com/products/docker-desktop/

点击 **"Download for Windows"** 按钮

### 步骤 2：运行安装程序

下载完成后，双击运行：
```
Docker Desktop Installer.exe
```

### 步骤 3：配置安装选项

在安装过程中，选择：
- ✅ Use WSL 2 instead of Hyper-V（使用 WSL 2）
- ✅ Add shortcut to desktop（创建桌面快捷方式）

### 步骤 4：完成安装

安装完成后，重启电脑。

### 步骤 5：启动 Docker

1. 双击桌面上的 Docker Desktop 图标
2. 等待 WSL 2 内核更新完成
3. 看到绿色图标表示 Docker 已启动成功

### 步骤 6：验证安装

打开 PowerShell，运行：
```powershell
docker --version
docker-compose --version
wsl --list --verbose
```

如果显示版本号，说明安装成功！

---

## 🔧 安装 WSL 2（必需）

Docker Desktop 需要 WSL 2 支持。

### 安装 WSL 2

在 PowerShell（管理员）中运行：

```powershell
# 启用 WSL 功能
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart

# 启用虚拟机平台
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart

# 重启电脑
shutdown /r /t 0
```

重启后，安装 WSL 2 内核：

```powershell
# 下载并安装 WSL2 内核
wsl --update

# 设置 WSL 2 为默认版本
wsl --set-default-version 2
```

### 安装 Ubuntu

在 Microsoft Store 搜索 "Ubuntu"，安装 **Ubuntu 22.04 LTS**。

---

## 🐳 使用 Docker 打包 APK

Docker 安装完成后，运行：

```powershell
# 进入项目目录
cd c:\Users\13728\Documents\trae_projects\AI\stock_guba_crawler\mobile

# 使用 Docker 打包
docker run --rm -v ${PWD}:/home/user/hostcwd kivy/buildozer:latest android debug

# 打包完成后，APK 在 bin/ 目录
ls bin\
```

---

## ⚠️ 常见问题

### Q1: 安装失败 - 虚拟化未启用

**解决：**
1. 重启电脑，进入 BIOS（开机时按 F2/Del）
2. 找到 Virtualization Technology（虚拟化技术）
3. 设置为 Enabled
4. 保存并重启

### Q2: Docker 无法启动 - WSL 未安装

**解决：**
```powershell
wsl --install
```
重启电脑。

### Q3: 下载速度慢

**解决：** 使用国内镜像

编辑 Docker 设置：
```json
{
  "registry-mirrors": [
    "https://docker.mirrors.ustc.edu.cn",
    "https://registry.docker-cn.com"
  ]
}
```

---

## 📞 需要帮助？

如果在安装过程中遇到问题，请告诉我具体的错误信息，我会帮您解决！
