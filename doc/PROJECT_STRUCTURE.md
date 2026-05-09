# 公益求助智能分类推荐系统 - 项目结构

## 📋 项目概述

**项目名称**：Charity Helper AI Agent  
**目标**：用户输入求助信息 → AI Agent自动分类 → 推荐相关资源/组织  
**技术栈**：Python + LangChain + LLM (Claude/GPT) + FastAPI  
**开发周期**：1.5-2小时  

---

## 📁 项目文件结构

```
charity_project/
├── README.md                          # 项目说明
├── PROJECT_STRUCTURE.md              # 本文件 - 项目结构说明
├── requirements.txt                   # Python依赖
├── .env.example                       # 环境变量模板
│
├── src/                               # 源代码目录
│   ├── __init__.py
│   ├── main.py                        # 应用入口点
│   │
│   ├── agent/                         # AI Agent核心逻辑
│   │   ├── __init__.py
│   │   ├── charity_agent.py           # 主Agent类定义
│   │   ├── tools.py                   # Agent工具函数集合
│   │   └── prompts.py                 # Agent提示词模板
│   │
│   ├── classifier/                    # 分类模块
│   │   ├── __init__.py
│   │   ├── category_classifier.py     # 求助类别分类器
│   │   └── category_config.py         # 分类类别配置
│   │
│   ├── resource/                      # 资源推荐模块
│   │   ├── __init__.py
│   │   ├── resource_matcher.py        # 资源匹配引擎
│   │   ├── resource_database.py       # 资源数据库管理
│   │   └── resources.json             # 救助资源库（可扩展）
│   │
│   ├── analyzer/                      # 分析模块
│   │   ├── __init__.py
│   │   ├── sentiment_analyzer.py      # 情感分析
│   │   └── urgency_detector.py        # 紧急程度检测
│   │
│   ├── api/                           # API接口层
│   │   ├── __init__.py
│   │   ├── app.py                     # FastAPI应用配置
│   │   ├── routes.py                  # API路由定义
│   │   └── models.py                  # Pydantic数据模型
│   │
│   └── utils/                         # 工具函数
│       ├── __init__.py
│       ├── config.py                  # 全局配置管理
│       ├── logger.py                  # 日志配置
│       └── helpers.py                 # 辅助函数
│
├── tests/                             # 测试目录
│   ├── __init__.py
│   ├── test_agent.py                  # Agent测试
│   ├── test_classifier.py             # 分类模块测试
│   └── test_api.py                    # API测试
│
├── data/                              # 数据目录
│   ├── organizations.json             # 救助组织数据
│   ├── keywords.json                  # 分类关键词库
│   └── resources.json                 # 救助资源库
│
├── logs/                              # 日志目录（自动生成）
│
└── scripts/                           # 辅助脚本
    ├── setup.py                       # 项目安装脚本
    └── init_data.py                   # 数据初始化脚本

```

---

## 🔄 核心模块功能说明

### 1️⃣ **Agent 模块** (`src/agent/`)
**职责**：实现AI Agent的核心逻辑，协调各个工具

```
charity_agent.py
├── class CharityAgent
│   ├── __init__()           # 初始化Agent和工具
│   ├── process_request()    # 处理求助请求的主流程
│   ├── run_agent()          # 执行Agent（使用ReAct框架）
│   └── parse_result()       # 解析Agent输出结果
```

**tools.py** - Agent工具定义（Agent会调用这些工具）
```
工具1: classify_request()        # 调用分类模块
工具2: analyze_urgency()         # 分析紧急程度
工具3: analyze_sentiment()       # 情感分析
工具4: find_resources()          # 查询相关资源
工具5: find_organizations()      # 查询救助组织
工具6: generate_recommendation() # 生成推荐
```

### 2️⃣ **分类模块** (`src/classifier/`)
**职责**：将求助信息分类到特定的求助类别

**支持的分类**：
- 🎓 教育困难 (Education)
- 🏥 医疗求助 (Medical)
- 💰 经济困难 (Financial)
- 🏠 住房问题 (Housing)
- ⚖️ 法律援助 (Legal)
- 💭 心理健康 (Mental Health)
- 🚨 紧急救援 (Emergency)
- 其他 (Other)

### 3️⃣ **资源推荐模块** (`src/resource/`)
**职责**：根据分类结果推荐相关资源和组织

**resource_database.py** 包含：
```json
{
  "Education": {
    "resources": ["Khan Academy", "网易云课堂", "掌阅iReader"],
    "organizations": ["希望工程", "字节跳动教育基金"]
  },
  "Medical": {
    "resources": ["丁香医生", "120求救", "医保咨询"],
    "organizations": ["红十字会", "阿里健康基金"]
  },
  ...
}
```

### 4️⃣ **分析模块** (`src/analyzer/`)
**职责**：分析求助信息的特征

- **sentiment_analyzer.py**：判断用户情绪（焦虑、绝望、急切等）
- **urgency_detector.py**：评估紧急程度（低/中/高/极高）

### 5️⃣ **API接口** (`src/api/`)
**职责**：提供HTTP接口供前端或其他应用调用

**routes.py** 包含：
```
POST /api/process          # 处理求助请求
GET  /api/categories       # 获取分类列表
GET  /api/resources        # 查询资源
```

---

## 📊 数据流程图

```
┌─────────────────────┐
│  用户输入求助信息    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────┐
│  FastAPI 接收请求           │
└──────────┬──────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  AI Agent 开始处理 (LangChain)      │
│  - 调用分类工具                      │
│  - 调用情感分析工具                  │
│  - 调用紧急程度检测                  │
│  - 调用资源查询工具                  │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│  返回处理结果                        │
│  - 分类结果                          │
│  - 紧急程度                          │
│  - 推荐资源                          │
│  - 推荐组织                          │
│  - 建议行动                          │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────┐
│  返回JSON响应给用户 │
└─────────────────────┘
```

---

## 🔧 关键文件说明

### `src/main.py` - 应用入口
```python
# 快速启动Agent
from src.agent.charity_agent import CharityAgent

agent = CharityAgent()
result = agent.process_request("我是一名贫困学生，无法支付学费...")
```

### `src/api/routes.py` - API端点
```python
POST /api/process
请求体：
{
  "request_text": "我的孩子患有白血病，医疗费用...",
  "contact": "13812345678"  # 可选
}

响应：
{
  "category": "Medical",
  "urgency_level": "High",
  "sentiment": "Desperate",
  "recommended_resources": [...],
  "recommended_organizations": [...],
  "suggested_actions": [...]
}
```

### `data/organizations.json` - 资源库
```json
{
  "Medical": [
    {
      "name": "中国红十字会",
      "website": "https://www.redcross.org.cn",
      "phone": "010-84501234",
      "type": "government"
    }
  ]
}
```

---

## 📦 依赖清单 (`requirements.txt`)

```
python==3.10+

# LLM & Agent框架
langchain>=0.1.0
langchain-openai>=0.0.5
langchain-community>=0.0.10

# Web框架
fastapi>=0.104.0
uvicorn>=0.24.0
pydantic>=2.0.0

# NLP & 分析
textblob>=0.17.0
jieba>=0.42.1  # 中文分词

# 数据处理
pandas>=2.0.0
numpy>=1.24.0

# 工具
python-dotenv>=1.0.0
requests>=2.31.0
aiohttp>=3.9.0

# 开发工具
pytest>=7.4.0
black>=23.0.0
```

---

## 🚀 快速开始流程

### Step 1: 环境准备
```bash
# 创建虚拟环境
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### Step 2: 配置环境变量
```bash
# 复制模板
cp .env.example .env

# 编辑 .env，填入API key
# OPENAI_API_KEY=sk-xxx
# ORGANIZATION_ID=xxx  # 如果使用OpenAI组织
```

### Step 3: 初始化数据
```bash
python scripts/init_data.py
```

### Step 4: 启动API服务
```bash
python src/api/app.py
# 或使用uvicorn
uvicorn src.api.app:app --reload --port 8000
```

### Step 5: 测试
```bash
# 运行单元测试
pytest tests/

# 或通过API测试
curl -X POST http://localhost:8000/api/process \
  -H "Content-Type: application/json" \
  -d '{"request_text": "我需要医疗帮助..."}'
```

---

## 🎯 开发里程碑

| 时间段 | 任务 | 优先级 |
|--------|------|--------|
| 0-15分钟 | 项目结构搭建 + 基础配置 | ⭐⭐⭐ |
| 15-40分钟 | 实现Agent核心逻辑 + 工具定义 | ⭐⭐⭐ |
| 40-60分钟 | 实现分类模块 + 资源数据库 | ⭐⭐⭐ |
| 60-80分钟 | 实现API接口 + FastAPI应用 | ⭐⭐ |
| 80-90分钟 | 测试 + 调试 | ⭐⭐ |
| 90-120分钟 | 优化 + 文档 + 可选：Web UI | ⭐ |

---

## 💡 可选扩展功能

### Phase 2（如有时间）
- [ ] Web前端界面（React/Vue）
- [ ] 数据持久化（SQLite/PostgreSQL）
- [ ] 用户反馈机制
- [ ] 多语言支持
- [ ] 微信小程序集成
- [ ] 实时推送通知
- [ ] 求助历史记录

### Phase 3（后续迭代）
- [ ] 多Agent协作（分类Agent + 推荐Agent）
- [ ] 机器学习排序优化
- [ ] 知识图谱集成
- [ ] 自动化爬虫更新资源库

---

## 📝 文件初始化清单

开发前需要创建的文件：

```
✅ requirements.txt
✅ .env.example
✅ src/__init__.py
✅ src/main.py
✅ src/agent/charity_agent.py
✅ src/agent/tools.py
✅ src/agent/prompts.py
✅ src/classifier/category_classifier.py
✅ src/resource/resource_matcher.py
✅ src/api/routes.py
✅ data/organizations.json
✅ data/resources.json
```

---

## 🔗 相关资源

- [LangChain文档](https://python.langchain.com/docs/)
- [FastAPI文档](https://fastapi.tiangolo.com/)
- [OpenAI API文档](https://platform.openai.com/docs/)

---

**项目状态**：✅ 结构规划完成 → 准备开始编码
