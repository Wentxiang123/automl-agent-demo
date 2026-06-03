# AutoML-Agent Demo

基于 AutoML 与 AI Agent 思路构建的机器学习自动化演示项目。项目围绕数据读取、数据预处理、模型选择、训练评估和结果输出等流程进行模块化设计，探索如何通过自动化流程降低基础机器学习建模的使用门槛。

> 本项目定位为 AI Agent / AutoML 方向的学习与演示项目，重点展示自动化建模流程设计、模块拆分和实验结果组织能力。

## 项目特点

- 自动读取结构化数据集，并根据目标字段执行基础建模流程
- 支持分类 / 回归任务的基础识别与流程调度
- 集成数据清洗、特征处理、模型训练、指标评估和结果输出模块
- 通过 Agent 风格的任务编排方式，将机器学习流程拆分为多个可扩展步骤
- 输出训练结果、模型表现指标和实验摘要，便于后续分析与复现

## 技术栈

- Python
- Pandas / NumPy
- Scikit-learn
- Matplotlib
- 可选：LLM API / AI Coding Agent 辅助生成实验配置、解释结果或整理报告

## 项目结构

```text
AutoML-Agent-Demo/
├── data/                 # 示例数据集
├── outputs/              # 实验结果、图表、模型文件
├── src/
│   ├── agents/           # Agent 任务模块
│   ├── data_loader.py    # 数据读取
│   ├── preprocess.py     # 数据预处理
│   ├── model_selector.py # 模型选择
│   ├── trainer.py        # 模型训练
│   ├── evaluator.py      # 结果评估
│   └── reporter.py       # 报告生成
├── main.py               # 项目入口
├── requirements.txt
└── README.md
```

## 工作流程

```text
输入数据
  ↓
数据读取与字段检查
  ↓
缺失值处理 / 特征编码 / 数据划分
  ↓
根据任务类型选择候选模型
  ↓
模型训练与基础调参
  ↓
指标评估与结果可视化
  ↓
输出实验摘要与结果文件
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 准备数据

将 CSV 数据文件放入 `data/` 目录，并确认数据中包含目标字段，例如：

```text
data/sample.csv
```

### 3. 运行示例

```bash
python main.py --data data/sample.csv --target label --task classification
```

回归任务示例：

```bash
python main.py --data data/sample.csv --target price --task regression
```

### 4. 查看输出

运行完成后，结果会保存到 `outputs/` 目录，包括：

- 模型评估指标
- 训练结果摘要
- 可视化图表
- 可选的模型文件

## 核心模块说明

### Data Agent

负责读取数据、检查字段、识别缺失值和基础数据类型，为后续建模流程提供结构化输入。

### Preprocess Agent

负责完成基础数据预处理，包括缺失值填充、类别特征编码、数值特征标准化和训练集 / 测试集划分。

### Model Agent

根据任务类型选择候选模型，例如分类任务中的 Logistic Regression、Random Forest、SVM，或回归任务中的 Linear Regression、Random Forest Regressor 等。

### Evaluation Agent

负责根据任务类型计算评估指标。分类任务可输出 Accuracy、Precision、Recall、F1-score；回归任务可输出 MAE、MSE、RMSE、R2 等指标。

### Report Agent

负责整理实验结果，生成简要报告，帮助用户快速理解模型表现和后续优化方向。

## 示例输出

```text
Task Type: classification
Dataset: data/sample.csv
Target: label

Best Model: RandomForestClassifier
Accuracy: 0.86
F1-score: 0.84

Experiment summary saved to outputs/report.md
```

## 项目亮点

- 将传统机器学习建模流程拆分为多个 Agent 风格模块，便于理解和扩展
- 通过自动化流程减少重复性实验操作，提高建模效率
- 支持从数据输入到结果输出的完整闭环，体现 AI 工程化流程意识
- 适合作为 AutoML、AI Agent、机器学习工程化方向的入门实践项目

## 后续优化方向

- 增加更多模型和超参数搜索策略
- 支持多数据集批量实验
- 引入 LLM 生成数据分析摘要和模型优化建议
- 增加实验记录管理与结果对比功能
- 支持 Web UI 或 Notebook 交互式运行

## 免责声明

本项目主要用于学习、演示和流程验证，暂不建议直接用于生产环境。实际业务场景中仍需结合数据质量、特征工程、模型解释性和上线监控等因素进行完整评估。
