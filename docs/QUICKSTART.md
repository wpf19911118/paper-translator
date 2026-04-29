# 论文阅读与翻译工具 - 快速入门

> 使用本工具快速完成论文的PDF提取和翻译工作

---

## ⚡ 5分钟快速开始

### 步骤1: 安装依赖
```bash
pip install -r requirements.txt
```

### 步骤2: 提取PDF文本
```bash
# 基本用法 - 提取前10页
python src/pdf_reader.py paper.pdf 1 10 -o output.txt

# 提取全部内容
python src/pdf_reader.py paper.pdf 1 100 -o full.txt
```

### 步骤3: 提取目录（可选）
```bash
python src/pdf_reader.py paper.pdf --toc
```

### 步骤4: 开始翻译
使用提取的文本进行翻译工作。

---

## 📖 完整功能列表

### 🔤 文本提取

| 命令 | 说明 | 示例 |
|------|------|------|
| `python src/pdf_reader.py <file> <start> <end>` | 提取指定页面 | `python src/pdf_reader.py a.pdf 1 10` |
| `-o <file>` | 保存到文件 | `python src/pdf_reader.py a.pdf 1 10 -o out.txt` |

### 📑 目录提取

| 命令 | 说明 | 示例 |
|------|------|------|
| `--toc` | 提取目录 | `python src/pdf_reader.py a.pdf --toc` |

### 🖼️ 图片处理

| 命令 | 说明 | 示例 |
|------|------|------|
| `--images <dir>` | 提取所有图片 | `python src/pdf_reader.py a.pdf --images ./imgs` |
| `--page-image <n> <file>` | 单页转图片 | `python src/pdf_reader.py a.pdf --page-image 1 page1.png` |
| `--all-images <dir>` | 批量页面转图片 | `python src/pdf_reader.py a.pdf --all-images ./pages` |

---

## 💡 使用场景示例

### 场景1: 翻译arXiv论文

```bash
# 1. 下载PDF
# wget https://arxiv.org/pdf/xxxx.pdf

# 2. 查看目录结构
python src/pdf_reader.py paper.pdf --toc

# 3. 分段提取文本
python src/pdf_reader.py paper.pdf 1 15 -o ch1.txt
python src/pdf_reader.py paper.pdf 16 30 -o ch2.txt
```

### 场景2: 提取论文中的图表

```bash
# 提取论文中所有图片
python src/pdf_reader.py paper.pdf --images ./src/pdf_images
```

---

## 🎯 最佳实践

1. **分批处理大PDF** - 建议每批10-20页
2. **先提取目录** - 了解论文结构
3. **保存中间结果** - 每批提取后保存
4. **建立术语表** - 使用 `src/terminology/template.md`

---

## 🔧 常见问题

### Q: 提取的文本有乱码？
**A:** 可能是PDF扫描件，尝试使用OCR工具处理。

### Q: 图片提取失败？
**A:** 确保安装了PyMuPDF：
```bash
pip install PyMuPDF
```

---

## 📝 翻译工作流

```
环境准备 → PDF分析 → 文本提取 → 术语收集 → 翻译执行 → 质量检查 → 保存发布
```

---

## 📚 相关文档

- **完整工作流**: [WORKFLOW_GUIDE.md](WORKFLOW_GUIDE.md)
- **术语表模板**: [src/terminology/template.md](src/terminology/template.md)

---

**Happy translating!** 🚀
