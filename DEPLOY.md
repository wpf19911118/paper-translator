# 🚀 发布到 GitHub

本指南帮助你将 Paper Translator 发布到 GitHub。

---

## 选项1: 使用 GitHub CLI (推荐)

### 1. 安装 GitHub CLI

**Windows:**
```powershell
winget install GitHub.cli
```

**macOS:**
```bash
brew install gh
```

**Linux:**
```bash
apt install gh
```

### 2. 登录 GitHub

```bash
gh auth login
```

### 3. 创建仓库并推送

```bash
# 进入项目目录
cd D:\code_study\paper-translator

# 创建仓库
gh repo create paper-translator --public --description "AI-powered paper reading and translation system" --source=. --remote=origin --push
```

---

## 选项2: 手动创建 (无 GitHub CLI)

### 1. 在 GitHub 上创建仓库

1. 访问 [GitHub](https://github.com)
2. 点击右上角 **"+"** 按钮
3. 选择 **"New repository"**
4. 填写信息：
   - **Repository name**: `paper-translator`
   - **Description**: `AI-powered paper reading and translation system`
   - **Visibility**: Public 或 Private
   - **不要勾选** "Add a README file" (我们已有)
   - **不要勾选** "Add .gitignore" (我们已有)

### 2. 推送本地代码

在终端中运行：

```bash
cd D:\code_study\paper-translator

# 添加远程仓库 (替换 YOUR_USERNAME 为你的用户名)
git remote add origin https://github.com/YOUR_USERNAME/paper-translator.git

# 推送代码
git branch -M main
git push -u origin main
```

---

## 选项3: 使用 Git 初始化远程

```bash
cd D:\code_study\paper-translator

# 设置远程仓库URL (替换 YOUR_USERNAME)
git remote set-url origin https://github.com/YOUR_USERNAME/paper-translator.git

# 推送
git push -u origin --all
git push -u origin --tags
```

---

## ✅ 验证发布

发布成功后，你可以：

1. 访问 `https://github.com/YOUR_USERNAME/paper-translator`
2. 查看仓库内容
3. 检查 Actions 运行状态
4. 创建一个 Release

---

## 🏷️ 创建 Release

### 使用 GitHub CLI

```bash
cd D:\code_study\paper-translator

# 创建发布
gh release create v1.0.0 \
  --title "Paper Translator v1.0.0" \
  --notes "Initial release with PDF extraction and translation tools"
```

### 手动创建

1. 在 GitHub 仓库页面点击 **"Releases"**
2. 点击 **"Draft a new release"**
3. 填写版本信息：
   - **Tag version**: `v1.0.0`
   - **Release title**: `Paper Translator v1.0.0`
   - **Description**: 发布说明
4. 点击 **"Publish release"**

---

## 📊 发布后操作

### 1. 添加仓库主题 (可选)

在仓库页面右侧点击 **"About"** 旁边的 ⚙️ 设置，添加主题：
- `python`
- `pdf`
- `translation`
- `nlp`
- `academic`

### 2. 启用 Pages (可选)

1. 进入仓库 **Settings**
2. 滚动到 **Pages**
3. Source: Deploy from a branch
4. Branch: `gh-pages` (如果需要)

### 3. 添加徽章 (可选)

在 README.md 中添加：

```markdown
[![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/paper-translator?style=social)](https://github.com/YOUR_USERNAME/paper-translator/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/YOUR_USERNAME/paper-translator?style=social)](https://github.com/YOUR_USERNAME/paper-translator/network/members)
```

---

## 🎉 恭喜！

你的 Paper Translator 已成功发布到 GitHub！

---

## 📝 后续步骤

1. 在社交媒体分享你的项目
2. 向相关社区介绍你的工具
3. 收集用户反馈
4. 持续更新和改进

---

**有问题？** 提交 [Issue](https://github.com/YOUR_USERNAME/paper-translator/issues)
