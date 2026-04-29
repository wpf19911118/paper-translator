# Paper Translator SKILL

> AI驱动的学术论文阅读与翻译系统

## 📋 技能描述

本SKILL专门用于帮助用户高效阅读和翻译学术论文（PDF格式），提供从文本提取到多语言翻译的完整工作流。

### 核心能力

- 📄 **PDF文本提取** - 分页读取PDF内容，支持大批量处理
- 📑 **目录自动识别** - 智能提取论文目录结构  
- 🖼️ **图表提取** - 提取PDF中的图片和将页面转换为图片
- 🔤 **多语言翻译** - 支持中英日韩等多种语言的论文翻译
- 📝 **格式保留** - 保留公式、表格、图表引用等学术格式

---

## 🛠️ 环境要求

### 必需环境
- **Python**: 3.8+
- **操作系统**: Windows / macOS / Linux

### 依赖库
```bash
pip install pypdf PyMuPDF pillow
```

---

## 📁 仓库结构

```
paper-translator/
├── src/
│   ├── pdf_reader.py           # PDF处理核心工具
│   ├── terminology/            # 术语对照表目录
│   │   └── template.md         # 术语表模板
│   ├── translations/           # 翻译输出目录
│   └── pdf_images/             # PDF图片目录
├── docs/
│   ├── WORKFLOW_GUIDE.md       # 完整工作流指南
│   ├── QUICKSTART.md           # 快速入门
│   └── SKILLS.md               # 本文档
├── templates/
│   ├── zh_translation.md       # 中文翻译模板
│   ├── en_translation.md       # 英文翻译模板
│   └── jp_translation.md       # 日文翻译模板
├── .github/
│   └── workflows/
│       └── translate.yml       # GitHub Actions工作流
├── SKILL.md                    # SKILL定义文件
├── README.md                   # 项目说明
└── requirements.txt            # Python依赖
```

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

### 2. 基本使用

```bash
# 提取PDF文本（前10页）
python src/pdf_reader.py paper.pdf 1 10 -o output.txt

# 提取目录
python src/pdf_reader.py paper.pdf --toc

# 提取图片
python src/pdf_reader.py paper.pdf --images ./src/pdf_images
```

### 3. 开始翻译

参考 `docs/WORKFLOW_GUIDE.md` 中的完整工作流。

---

## 📖 工具使用

### pdf_reader.py 命令

| 命令 | 说明 |
|------|------|
| `python src/pdf_reader.py <file> <start> <end>` | 提取指定页面 |
| `python src/pdf_reader.py <file> --toc` | 提取目录 |
| `python src/pdf_reader.py <file> --images <dir>` | 提取图片 |
| `python src/pdf_reader.py <file> --page-image <n> <file>` | 单页转图 |
| `python src/pdf_reader.py <file> --all-images <dir>` | 批量转图 |

---

## 📝 翻译模板

使用 `templates/` 目录下的模板：

- `zh_translation.md` - 中文翻译模板
- `en_translation.md` - 英文翻译模板  
- `jp_translation.md` - 日文翻译模板

---

## 🔧 自定义配置

### 添加新术语

编辑 `src/terminology/template.md` 创建自定义术语表。

### 调整翻译模板

修改 `templates/` 目录下的模板文件。

---

## 📚 文档

- [快速入门](docs/QUICKSTART.md)
- [完整工作流](docs/WORKFLOW_GUIDE.md)
- [SKILLS定义](SKILL.md)

---

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

## 📄 许可证

MIT License

---

**版本**: 1.0.0  
**更新日期**: 2026-04-29
