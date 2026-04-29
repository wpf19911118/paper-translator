# 📊 论文翻译工作流 - 完整指南

> 从PDF论文到完整翻译的端到端工作流

---

## 🎯 概览

```
论文PDF ──┬──> 文本提取 ──> 内容整理 ──> 术语收集 ──> 翻译执行 ──> 质量检查 ──> 最终版本
          │
          ├──> 目录提取 ──> 结构识别 ──> 章节规划
          │
          └──> 图片提取 ──> 图表保存 ──> 格式保留
```

---

## 📋 阶段1: 准备工作

### 1.1 安装依赖

```bash
pip install -r requirements.txt
```

### 1.2 创建项目结构

```bash
mkdir translation_project
cd translation_project
mkdir -p raw_text terminology translations pdf_images
```

---

## 📄 阶段2: PDF分析

### 2.1 目录提取

```bash
python src/pdf_reader.py paper.pdf --toc
```

### 2.2 文本提取

```bash
# 批次1: 摘要和引言
python src/pdf_reader.py paper.pdf 1 15 -o raw_text/part1.txt

# 批次2: 方法部分
python src/pdf_reader.py paper.pdf 16 35 -o raw_text/part2.txt

# 批次3: 实验部分
python src/pdf_reader.py paper.pdf 36 50 -o raw_text/part3.txt

# 批次4: 结论和附录
python src/pdf_reader.py paper.pdf 51 60 -o raw_text/part4.txt
```

### 2.3 图片提取

```bash
# 提取所有嵌入图片
python src/pdf_reader.py paper.pdf --images ./pdf_images

# 转换特定页面为图片
python src/pdf_reader.py paper.pdf --page-image 5 fig5.png
```

---

## 🔤 阶段3: 术语收集

### 3.1 创建术语表

```bash
cp src/terminology/template.md terminology/[paper_name]_terminology.md
```

### 3.2 术语分类

| 类别 | 示例 |
|------|------|
| 核心概念 | Neural Network, Attention, Transformer |
| 架构设计 | Encoder, Decoder, Embedding |
| 训练优化 | Backpropagation, Gradient Descent |
| 评估指标 | Accuracy, Precision, Recall |

---

## ✍️ 阶段4: 翻译执行

### 4.1 翻译顺序

```
摘要 → 引言 → 方法 → 实验 → 结论 → 附录
```

### 4.2 翻译技巧

#### ✅ 推荐做法

1. **保持术语一致** - 首次出现时标记英文原文
2. **保留公式格式** - LaTeX公式原样保留
3. **图表引用** - 保持编号连续
4. **代码保留** - 代码块原样保留

#### ❌ 避免做法

1. **机械翻译** - 注意中英文语序差异
2. **过度意译** - 技术术语保持准确
3. **信息丢失** - 检查是否遗漏内容

---

## ✅ 阶段5: 质量检查

### 5.1 完整性检查

- [ ] 摘要完整翻译
- [ ] 所有章节已翻译
- [ ] 目录结构完整
- [ ] 附录已包含

### 5.2 术语一致性检查

- [ ] 同一术语译法一致
- [ ] 公式变量命名统一
- [ ] 图表标题术语一致

### 5.3 格式检查

- [ ] 标题层级正确
- [ ] 代码块正确标记
- [ ] 公式块正确标记

---

## 💾 阶段6: 保存发布

### 6.1 命名规范

```
[论文名称]_[语言].md

示例:
- deepseek_v4_cn.md
- deepseek_v4_en.md
```

### 6.2 项目组织

```
translation_project/
├── raw_text/
├── terminology/
├── translations/
├── pdf_images/
└── translated_paper.md
```

---

## 📚 工具参考

### pdf_reader.py 命令速查

| 命令 | 功能 |
|------|------|
| `python src/pdf_reader.py <file> 1 10` | 提取1-10页 |
| `python src/pdf_reader.py <file> --toc` | 提取目录 |
| `python src/pdf_reader.py <file> --images ./dir` | 提取图片 |
| `python src/pdf_reader.py <file> --page-image <n> out.png` | 单页转图 |

---

## 🎉 成功完成

恭喜！你已完成论文翻译工作流的所有阶段。

### 检查清单

- [x] 环境准备完成
- [x] PDF分析完成
- [x] 术语收集完成
- [x] 翻译执行完成
- [x] 质量检查完成
- [x] 保存发布完成

---

**祝翻译顺利！** 📚✨
