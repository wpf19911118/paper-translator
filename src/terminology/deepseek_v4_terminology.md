# 术语对照表: DeepSeek-V4

> 创建日期: 2026-04-28
> 更新日期: 2026-04-28
> 译者: AI Assistant

---

## 📖 使用说明

本文档记录DeepSeek-V4论文翻译过程中使用的专业术语对照。

---

## 🗂️ 术语分类

### 1. 核心概念术语

| 英文 | 中文 | 日文 | 英文缩写 | 定义 | 首次出现 |
|------|------|------|---------|------|----------|
| Mixture-of-Experts | 混合专家 | 専門家混合 | MoE | 一种稀疏激活的神经网络架构 | 摘要 |
| Multi-Token Prediction | 多token预测 | マルチトークン予測 | MTP | 同时预测多个token的预测策略 | 摘要 |
| Long-context | 长上下文 | 長いコンテキスト | - | 处理大量token的上下文 | 摘要 |
| Million-token | 百万token | 100万トークン | - | 一百万个token的处理能力 | 摘要 |

### 2. 架构设计术语

| 英文 | 中文 | 日文 | 英文缩写 | 定义 | 首次出现 |
|------|------|------|---------|------|----------|
| Compressed Sparse Attention | 压缩稀疏注意力 | 圧縮スパースアテンション | CSA | 结合压缩和稀疏注意力的机制 | 摘要 |
| Heavily Compressed Attention | 重度压缩注意力 | 重度圧縮アテンション | HCA | 更激进压缩的注意力机制 | 摘要 |
| Manifold-Constrained Hyper-Connections | 流形约束超连接 | 多様体制約ハイパー接続 | mHC | 约束残差映射到流形上的方法 | 摘要 |
| Muon Optimizer | Muon优化器 | Muonオプティマイザ | - | 新型神经网络优化器 | 摘要 |
| DeepSeekMoE | DeepSeekMoE | DeepSeekMoE | - | DeepSeek的MoE架构 | 2.1节 |
| Multi-Head Latent Attention | 多头潜在注意力 | マルチヘッド潜在アテンション | MLA | DeepSeek的内存高效注意力 | 2.1节 |
| DeepSeek Sparse Attention | DeepSeek稀疏注意力 | DeepSeekスパースアテンション | DSA | DeepSeek的稀疏注意力方法 | 2.3节 |
| Sinkhorn-Knopp Algorithm | Sinkhorn-Knopp算法 | Sinkhorn-Knoppアルゴリズム | - | 双随机矩阵投影算法 | 2.2节 |
| Lightning Indexer | 闪电索引器 | ライトニングインデクサー | - | 用于稀疏选择的高速索引器 | 2.3.1节 |

### 3. 训练与优化术语

| 英文 | 中文 | 日文 | 英文缩写 | 定义 | 首次出现 |
|------|------|------|---------|------|----------|
| Quantization-Aware Training | 量化感知训练 | 量子化認識訓練 | QAT | 在训练中模拟量化效果 | 3.4节 |
| FP4 Quantization | FP4量化 | FP4量子化 | - | 4位浮点量化 | 3.4节 |
| FP8 Quantization | FP8量化 | FP8量子化 | - | 8位浮点量化 | 3.4节 |
| Weight Decay | 权重衰减 | 重み減衰 | - | 正则化技术 | 3.5.1节 |
| Batch Invariance | 批次不变性 | バッチ不変性 | - | 输出与批次位置无关 | 3.3节 |
| Anticipatory Routing | 前瞻路由 | 先読みルーティング | - | 解耦路由更新的策略 | 4.2.3节 |
| SwiGLU Clamping | SwiGLU截断 | SwiGLUクランプ | - | 限制SwiGLU输出范围 | 4.2.3节 |

### 4. 推理与系统术语

| 英文 | 中文 | 日文 | 英文缩写 | 定义 | 首次出现 |
|------|------|------|---------|------|----------|
| KV Cache | KV缓存 | KVキャッシュ | - | 存储键值对用于推理 | 摘要 |
| Expert Parallelism | 专家并行 | エキスパート並列性 | EP | MoE模型的并行策略 | 3.1节 |
| TileLang | TileLang | TileLang | - | 领域特定语言 | 3.2节 |
| DualPipe | DualPipe | DualPipe | - | 流水线并行策略 | 3.5.2节 |
| Context Parallelism | 上下文并行 | コンテキスト並列性 | CP | 序列维度并行 | 3.5.3节 |
| PagedAttention | 分页注意力 | ページドアテンション | - | 高效注意力实现 | 3.6.1节 |
| ZeRO | ZeRO | ZeRO | - | 零冗余优化器 | 3.5.1节 |

### 5. 评估术语

| 英文 | 中文 | 日文 | 英文缩写 | 定义 | 首次出现 |
|------|------|------|---------|------|----------|
| Benchmark | 基准 | ベンチマーク | - | 评估标准 | 引言 |
| Pass@1 | 首次通过率 | Pass@1 | - | 第一次尝试成功率 | 表1 |
| EM (Exact Match) | 精确匹配 | 完全一致 | - | 输出与标准答案完全一致 | 表1 |
| FLOPs | 浮点运算次数 | フロップス | - | 计算量指标 | 摘要 |

### 6. 后训练术语

| 英文 | 中文 | 日文 | 英文缩写 | 定义 | 首次出现 |
|------|------|------|---------|------|----------|
| Supervised Fine-Tuning | 监督微调 | 教師ありファインチューニング | SFT | 使用标注数据微调 | 引言 |
| Reinforcement Learning | 强化学习 | 強化学習 | RL | 通过奖励学习 | 引言 |
| Group Relative Policy Optimization | 群体相对策略优化 | グループ相対方策最適化 | GRPO | DeepSeek的RL算法 | 5.1.1节 |
| On-Policy Distillation | 离线策略蒸馏 | オンポリシー蒸留 | OPD | 专家模型合并方法 | 5.1.2节 |
| Generative Reward Model | 生成式奖励模型 | 生成奖励モデル | GRM | 联合优化的评估模型 | 5.1.1节 |
| Rollout |  rollout | ロールアウト | - | RL中的采样过程 | 5.2.3节 |

---

## 📝 争议术语记录

| 原文 | 候选译法 | 选用译法 | 理由 | 日期 |
|------|---------|---------|------|------|
| Flash | 闪光/快速版 | Flash | 保留原词，品牌名 | 2026-04-28 |
| Think Max | 最大思考/思考最大化 | Think Max | 保留原文，便于理解 | 2026-04-28 |
| Agent | 代理/智能体 | 代理 | 计算机领域常用译法 | 2026-04-28 |

---

## 🔄 统一性检查

- [x] 同一术语在全文中使用相同译法
- [x] 公式中的变量命名统一
- [x] 图表标题术语一致
- [x] 参考文献格式统一

---

## 📎 备注

1. **Flash vs Pro**: 保留英文原词，因其为产品名称
2. **Think/Non-think/Max**: 保留英文，标注中文含义
3. **DeepSeek系列**: 保持品牌名不翻译
4. **数学符号**: 保持LaTeX格式不变
