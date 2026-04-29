# 贡献指南

感谢你考虑为 Paper Translator 做出贡献！

## 如何贡献

### 1. 报告问题

- 使用 GitHub Issues 报告bug
- 详细描述问题环境和复现步骤
- 附上相关截图和日志

### 2. 提交代码

1. Fork 本仓库
2. 创建特性分支
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. 提交更改
   ```bash
   git commit -m 'Add some feature'
   ```
4. 推送到分支
   ```bash
   git push origin feature/your-feature-name
   ```
5. 创建 Pull Request

### 3. 代码规范

- 遵循 PEP 8
- 添加适当的注释
- 包含测试用例
- 更新相关文档

## 开发设置

```bash
# 克隆你的 fork
git clone https://github.com/yourusername/paper-translator.git
cd paper-translator

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -r requirements.txt
pip install flake8 pytest

# 运行测试
python -m pytest

# 代码检查
flake8 src/
```

## Pull Request 流程

1. 更新文档（如有需要）
2. 添加测试（如有需要）
3. 确保所有测试通过
4. 更新 CHANGELOG.md
5. 提交 PR 并描述你的更改

---

感谢你的贡献！ 🎉
