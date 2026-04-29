# 📚 Paper Translator - AI论文阅读与翻译系统

> 轻松将学术论文从任何语言翻译成你需要的目标语言

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 🎯 项目简介

Paper Translator 是一个开源的AI论文阅读与翻译工具，帮助研究人员、学生和开发者高效地阅读和翻译学术论文。

### 核心特性

| 特性 | 描述 |
|------|------|
| 📄 PDF文本提取 | 分页读取，支持大批量处理 |
| 📑 目录识别 | 自动提取PDF结构 |
| 🖼️ 图表提取 | 提取图片和页面转图 |
| 🔤 多语言支持 | 中/英/日/韩等 |
| 📝 格式保留 | 公式、表格、图表引用 |

---

## 🚀 快速开始

### 1. 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/paper-translator.git
cd paper-translator

# 安装依赖
pip install -r requirements.txt
```

### 2. 提取PDF文本

```bash
# 提取前10页
python src/pdf_reader.py paper.pdf 1 10 -o output.txt

# 提取目录
python src/pdf_reader.py paper.pdf --toc
```

### 3. 翻译论文

参考 [完整工作流指南](docs/WORKFLOW_GUIDE.md)

---

## 📁 项目结构

```
paper-translator/
├── src/
│   ├── pdf_reader.py           # PDF处理工具
│   ├── terminology/            # 术语表
│   └── translations/           # 翻译输出
├── docs/
│   ├── WORKFLOW_GUIDE.md       # 工作流指南
│   └── QUICKSTART.md           # 快速入门
├── templates/                  # 翻译模板
├── .github/workflows/          # CI/CD配置
├── SKILL.md                    # SKILL定义
└── README.md
```

---

## 🛠️ 工具命令

### PDF文本提取

```bash
python src/pdf_reader.py <file> <start_page> <end_page> [-o output.txt]
```

### 目录提取

```bash
python src/pdf_reader.py <file> --toc
```

### 图片提取

```bash
# 提取嵌入图片
python src/pdf_reader.py <file> --images <output_dir>

# 单页转图片
python src/pdf_reader.py <file> --page-image <page_num> <output.png>

# 全部页面转图片
python src/pdf_reader.py <file> --all-images <output_dir>
```

---

## 📖 文档

| 文档 | 说明 |
|------|------|
| [快速入门](docs/QUICKSTART.md) | 5分钟快速上手 |
| [工作流指南](docs/WORKFLOW_GUIDE.md) | 完整的7阶段翻译流程 |
| [SKILL定义](SKILL.md) | AI助手技能定义 |

---

## 🎨 翻译模板

### 中文翻译

```markdown
# [论文标题]

**作者**: [Authors]
**机构**: [Institution]

## 摘要

[翻译内容]

## 1. 引言

[翻译内容]
```

### 更多模板

参考 `templates/` 目录下的完整模板文件。

---

## 💡 使用示例

### 翻译arXiv论文

```bash
# 1. 下载PDF
wget https://arxiv.org/pdf/2301.00001.pdf

# 2. 提取目录
python src/pdf_reader.py 2301.00001.pdf --toc

# 3. 分批提取
python src/pdf_reader.py 2301.00001.pdf 1 15 -o part1.txt
python src/pdf_reader.py 2301.00001.pdf 16 30 -o part2.txt

# 4. 翻译并合并
# 使用AI助手按照工作流指南进行翻译
```

---

## 🤝 贡献

欢迎提交Issue和Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

---

## 📝 更新日志

### v1.0.0 (2026-04-29)
- 初始版本发布
- PDF文本提取功能
- 目录识别功能
- 图片提取功能
- 多语言翻译模板
- 完整工作流文档

---

## 📧 联系

- GitHub Issues: [提交问题](https://github.com/yourusername/paper-translator/issues)
- Email: your.email@example.com

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

<p align="center">
  <strong>让学术论文翻译变得简单</strong>
</p>
