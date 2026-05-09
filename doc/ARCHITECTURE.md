# 🏗️ 项目架构与技术方案

> 公益求助AI Agent系统 - 整体架构介绍 | 快速理解框架和技术设计

---

## 📌 项目一句话概括

**用 AI Agent 理解和分类求助信息，自动推荐最相关的救助资源和组织。**

---

## 🎯 系统整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                        用户输入层                            │
│              "我是学生，无法支付学费..."                      │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Web 服务                         │
│                 (REST API 接收请求)                         │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                   AI Agent 核心引擎                         │
│  (LangChain + GPT-4 / Claude)                               │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐ │
│  │ Agent 思考过程 (ReAct 框架):                          │ │
│  │ 1. 思考 → 我需要先分类这个求助                       │ │
│  │ 2. 行动 → 调用 classify_request() 工具               │ │
│  │ 3. 观察 → 分类结果是 "Education"                     │ │
│  │ 4. 思考 → 然后需要评估紧急程度                       │ │
│  │ 5. 行动 → 调用 analyze_urgency() 工具                │ │
│  │ 6. 观察 → 紧急程度是 "High"                          │ │
│  │ ... 重复此过程直到获得完整答案                       │ │
│  └───────────────────────────────────────────────────────┘ │
└──────────────────────┬──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
┌────────────────┬────────────────┬────────────────┐
│   分类模块     │  分析模块      │  推荐模块      │
│  (Classifier)  │ (Analyzer)    │ (Recommender)  │
│                │                │                │
│ ・分类求助    │ ・情感分析    │ ・资源查询    │
│ ・关键词匹配  │ ・紧急度评估  │ ・组织推荐    │
│ ・置信度打分  │ ・风险检测    │ ・生成建议    │
└────────────────┴────────────────┴────────────────┘
        │              │              │
        └──────────────┼──────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                     结构化输出                              │
│  {                                                           │
│    "category": "Education",                                 │
│    "urgency_level": "High",                                 │
│    "sentiment": "Desperate",                                │
│    "resources": [...],                                      │
│    "organizations": [...],                                  │
│    "suggested_actions": [...]                               │
│  }                                                           │
└─────────────────────────────────────────────────────────────┘
```

---

## 🛠️ 技术栈详解

### **核心 AI 组件**

| 组件 | 选择 | 为什么 | 替代方案 |
|------|------|--------|----------|
| **LLM 模型** | GPT-4 / Claude | 理解能力强，支持中文 | Qwen, LLaMA 2 |
| **Agent 框架** | LangChain | 工具调用、记忆管理 | AutoGPT, 自定义 |
| **Agent 模式** | ReAct | 适合推理任务 | CoT, Tree-of-Thought |

### **后端技术栈**

| 层级 | 技术 | 作用 |
|------|------|------|
| **API 框架** | FastAPI | 异步高性能Web服务 |
| **ASGI 服务器** | Uvicorn | 运行FastAPI应用 |
| **数据验证** | Pydantic | 类型检查和序列化 |
| **异步编程** | asyncio | 并发处理多个请求 |

### **数据存储**

| 数据类型 | 存储方案 | 说明 |
|---------|---------|------|
| **资源库** | JSON 文件 | resources.json，可扩展为DB |
| **组织数据** | JSON 文件 | organizations.json |
| **分类配置** | Python 配置 | category_config.py |

### **依赖包概览**

```
langchain              ← AI Agent框架
├─ 提供Agent执行引擎
├─ 支持工具调用
└─ 管理上下文/记忆

openai / anthropic     ← LLM API 调用
├─ GPT-4/Claude 模型
└─ Token 计费管理

fastapi                ← Web 框架
├─ 路由定义
├─ 数据校验
└─ 自动文档生成

pydantic               ← 数据验证
├─ 类型提示
└─ 序列化/反序列化
```

---

## 🧠 核心逻辑流程

### **完整的求助处理流程**

```python
用户请求："我是贫困学生，无法支付5万元学费..."
    ↓
[步骤1] FastAPI 接收请求
    request = {
        "request_text": "我是贫困学生...",
        "contact": "138..."
    }
    ↓
[步骤2] 创建 CharityAgent 实例
    agent = CharityAgent()
    ↓
[步骤3] Agent 调用工具进行推理（ReAct 循环）
    
    ┌─ 思考：这是一个教育类求助，我需要收集信息
    │
    ├─ 执行工具1: classify_request()
    │   输入：求助文本
    │   输出：{"category": "Education", "confidence": 0.95}
    │
    ├─ 思考：需要判断紧急程度
    │
    ├─ 执行工具2: analyze_urgency()
    │   输入：求助文本
    │   输出：{"urgency": "High"}
    │
    ├─ 思考：了解用户情感状态有助于推荐
    │
    ├─ 执行工具3: analyze_sentiment()
    │   输入：求助文本
    │   输出：{"sentiment": "Desperate"}
    │
    ├─ 思考：现在查询相关救助资源
    │
    ├─ 执行工具4: find_resources("Education")
    │   输出：[希望工程, 中国扶贫基金会, ...]
    │
    ├─ 思考：找到相关组织
    │
    ├─ 执行工具5: find_organizations("Education")
    │   输出：[教育部学生资助中心, ...]
    │
    └─ 思考：综合所有信息生成建议
    
    ├─ 执行工具6: generate_recommendation("Education", "High")
    │   输出：[
    │     "立即联系当地教育局学生资助中心",
    │     "申请国家助学贷款",
    │     "咨询学校是否有校内困难补助",
    │     "考虑兼职减轻经济压力"
    │   ]
    ↓
[步骤4] Agent 汇总结果
    result = {
        "category": "Education",
        "urgency_level": "High",
        "sentiment": "Desperate",
        "recommended_resources": [...],
        "recommended_organizations": [...],
        "suggested_actions": [...]
    }
    ↓
[步骤5] FastAPI 返回 JSON 响应
    HTTP 200 OK
    {
        "id": "req_12345...",
        "category": "Education",
        ...
    }
    ↓
用户得到帮助建议 ✅
```

---

## 📦 核心模块详解

### **1️⃣ Agent 模块** (`src/agent/`)

**职责**：AI Agent 的大脑

```
charity_agent.py
├─ CharityAgent 类
│  ├─ __init__()           初始化 LLM + 工具 + Executor
│  ├─ process_request()    处理求助的入口方法
│  └─ _parse_result()      解析 Agent 输出
│
tools.py
├─ @tool classify_request()     工具1：分类
├─ @tool analyze_sentiment()    工具2：情感分析
├─ @tool analyze_urgency()      工具3：紧急度
├─ @tool find_resources()       工具4：资源查询
├─ @tool find_organizations()   工具5：组织查询
└─ @tool generate_recommendation()  工具6：建议生成

prompts.py
├─ SYSTEM_PROMPT            系统级提示词
├─ CLASSIFICATION_PROMPT    分类提示词
└─ URGENCY_PROMPT          紧急度提示词
```

**工作原理**：
- Agent 接收用户求助信息
- 根据 SYSTEM_PROMPT 理解任务
- 自动决定调用哪些工具
- 根据工具返回结果继续推理
- 最终生成完整的帮助方案

---

### **2️⃣ 分类模块** (`src/classifier/`)

**职责**：将求助信息分类到 8 个类别之一

```
支持的分类：
├─ Education      🎓 教育困难（学费、培训等）
├─ Medical        🏥 医疗求助（疾病、手术等）
├─ Financial      💰 经济困难（生活费、债务等）
├─ Housing        🏠 住房问题（租住、流浪等）
├─ Legal          ⚖️ 法律援助（纠纷、维权等）
├─ MentalHealth   💭 心理健康（抑郁、焦虑等）
├─ Emergency      🚨 紧急救援（灾难、事故等）
└─ Other         ❓ 其他
```

**实现方式**：
```
方案1（LLM + 提示词）：发送给GPT，让它分类
  优点：准确率高，理解复杂情况
  缺点：需要 API 调用

方案2（关键词匹配）：通过关键词库匹配
  优点：快速，无需 API
  缺点：准确率有限
```

---

### **3️⃣ 分析模块** (`src/analyzer/`)

**情感分析** - 判断用户心态
```
Desperate   ← 绝望（如："我不知道该怎么办了"）
Negative    ← 负面（如："这真困难"）
Neutral     ← 中立（如："我遇到了学费问题"）
Positive    ← 积极（如："我相信会有办法"）
```

**紧急度检测** - 评估需求优先级
```
Critical    ← 极其紧急  （生命危险、自杀倾向）
High        ← 非常紧急  （重病、无家可归）
Medium      ← 中等紧急  （学费、普通困难）
Low         ← 不紧急    （长期规划、咨询）
```

---

### **4️⃣ 推荐模块** (`src/resource/`)

**职责**：推荐救助资源和组织

```
资源库结构（resources.json）：
{
  "Education": {
    "resources": [
      {
        "name": "希望工程",
        "website": "http://...",
        "type": "charity"
      },
      ...
    ],
    "organizations": [
      {
        "name": "教育部学生资助中心",
        "phone": "010-123456",
        "website": "..."
      },
      ...
    ]
  },
  "Medical": { ... },
  ...
}
```

**推荐逻辑**：
```
分类 + 紧急度 → 查询资源库 → 返回相关资源
    ↓
Education + High
    ↓
返回：希望工程、扶贫基金会、教育部门...
    ↓
用户获得最相关的帮助渠道
```

---

### **5️⃣ API 模块** (`src/api/`)

**职责**：提供 HTTP 接口给前端或其他应用

```
FastAPI 路由：

POST /api/process
├─ 输入：
│  {
│    "request_text": "我需要帮助...",
│    "contact": "13800..."
│  }
└─ 输出：
   {
     "id": "req_uuid",
     "category": "Education",
     "urgency_level": "High",
     "recommended_resources": [...],
     "suggested_actions": [...]
   }

GET /api/categories
├─ 返回：所有支持的分类列表

GET /api/health
├─ 返回：服务健康状态
```

**数据流**：
```
HTTP 请求 
    ↓ [Pydantic 验证]
    ↓
调用 Agent 处理
    ↓ [Agent 返回结果]
    ↓
构建响应对象
    ↓ [Pydantic 序列化]
    ↓
HTTP JSON 响应
```

---

## 🔄 各模块之间的关系

```
┌──────────────────────────────────────────────────────┐
│               FastAPI (API 入口)                     │
└─────────────────────┬────────────────────────────────┘
                      │
                      ▼
         ┌────────────────────────────┐
         │    CharityAgent (大脑)     │
         │  - 使用 LangChain          │
         │  - 调度各个工具            │
         └────┬─────────────┬────┬────┘
              │             │    │
    ┌─────────▼──┐ ┌────────▼──┐ ┌──────┘──┐
    │ Classifier │ │ Analyzer  │ │Resource │
    │ 模块       │ │ 模块      │ │Matcher  │
    │            │ │           │ │模块     │
    │ 分类求助   │ │ 情感分析  │ │ 推荐    │
    │ 信息       │ │ 紧急度    │ │ 资源    │
    └────────────┘ └───────────┘ └─────────┘
         ↑              ↑              ↑
         │              │              │
         └──────────────┼──────────────┘
                        │
                   ┌────▼─────┐
                   │Data Layer│
                   │(JSON DB) │
                   └──────────┘
```

---

## 📊 数据流示例

### **完整的数据转换过程**

```
[输入] 原始求助信息
"我是一名贫困学生，因为家庭突发变故，父亲生病，
 医疗费用导致家里无法支付我的学费。
 我很担心无法继续上学..."

    ↓ [Classifier 模块]
    
[中间] 分类结果
{
  "category": "Education",      ← 主要问题：教育
  "secondary_category": "Medical", ← 副要问题：医疗
  "confidence": 0.92            ← 置信度
}

    ↓ [Analyzer 模块]
    
[中间] 情感和紧急度
{
  "sentiment": "Desperate",     ← 情感：绝望
  "urgency_level": "High",      ← 紧急程度：高
  "risk_level": "None"          ← 风险等级：无
}

    ↓ [ResourceMatcher 模块]
    
[中间] 推荐资源
{
  "primary_resources": [
    "希望工程",
    "中国扶贫基金会",
    "教育部学生资助中心"
  ],
  "secondary_resources": [
    "红十字会",
    "医疗救助基金"
  ]
}

    ↓ [Agent 整合]
    
[输出] 最终建议
{
  "category": "Education",
  "urgency_level": "High",
  "sentiment": "Desperate",
  "recommended_resources": [...],
  "recommended_organizations": [...],
  "suggested_actions": [
    "立即联系学校学生资助中心，了解特困学生补助",
    "向教育部门咨询是否有绿色通道政策",
    "同时咨询红十字会的医疗救助项目",
    "考虑申请教育部的'生源地助学贷款'",
    "寻找校内外兼职机会"
  ]
}
```

---

## 🎓 为什么选择这样的架构？

### **优势**

| 特点 | 好处 |
|------|------|
| **LangChain Agent** | 自动化工具调用，灵活适应各种求助类型 |
| **FastAPI** | 异步高性能，适合高并发，自动生成API文档 |
| **模块化设计** | 易于测试、维护、扩展 |
| **JSON 数据存储** | 初期快速，后期可升级为数据库 |
| **工具即插件** | 新增救助类别时，只需添加工具和资源数据 |

### **可扩展方向**

```
Phase 1 (现在)
├─ 单Agent，单LLM
└─ JSON 本地存储

    ↓ 优化

Phase 2
├─ 多Agent协作（分类Agent + 推荐Agent）
├─ 缓存优化（Redis）
└─ SQLite 数据库

    ↓ 产品化

Phase 3
├─ 大模型本地部署（Ollama）
├─ PostgreSQL 分布式存储
├─ 微信小程序前端
└─ 用户反馈循环优化
```

---

## 🎯 技术选型总结表

| 问题 | 方案 | 原因 |
|------|------|------|
| 如何理解复杂的求助信息？ | 用 LLM (GPT-4) | 中文理解能力最强 |
| 如何自动推理和调用工具？ | LangChain Agent | 行业标准框架 |
| 如何快速搭建Web服务？ | FastAPI | 异步性能最好 |
| 初期如何存储资源数据？ | JSON 文件 | 快速，易修改 |
| 如何保证数据有效性？ | Pydantic | 类型检查+序列化 |

---

## 📚 核心文件一览

```
src/
├── agent/
│   ├── charity_agent.py      ← Agent 主类（大脑）
│   ├── tools.py              ← 6个工具定义（工具集）
│   └── prompts.py            ← 提示词模板（指令）
│
├── classifier/
│   └── category_classifier.py ← 分类逻辑
│
├── analyzer/
│   ├── sentiment_analyzer.py  ← 情感分析
│   └── urgency_detector.py    ← 紧急度检测
│
├── resource/
│   └── resource_matcher.py    ← 资源推荐逻辑
│
├── api/
│   ├── app.py                ← FastAPI应用
│   ├── routes.py             ← API路由
│   └── models.py             ← Pydantic数据模型
│
└── utils/
    └── config.py             ← 全局配置

data/
├── resources.json            ← 救助资源库（关键！）
└── organizations.json        ← 救助组织库
```

---

## 🚀 快速对比：为什么这比其他方案更好？

| 方案 | 复杂度 | 准确度 | 可维护性 | 推荐度 |
|------|--------|--------|----------|--------|
| **我们的方案**<br/>LangChain + GPT + FastAPI | 中等 | 高 | 高 | ⭐⭐⭐⭐⭐ |
| 纯规则引擎 | 低 | 低 | 中 | ⭐⭐ |
| 纯机器学习 | 高 | 中 | 低 | ⭐⭐⭐ |
| 微服务架构 | 高 | 高 | 中 | ⭐⭐⭐⭐ |

---

## 💡 总结：你将学到什么？

通过这个项目，您的技术能力将涵盖：

```
✅ AI Agent 开发
   - LangChain 框架使用
   - 工具定义和调用
   - Agent 推理过程

✅ 后端开发
   - FastAPI Web框架
   - 异步编程
   - API 设计

✅ 自然语言处理
   - LLM 集成
   - 提示词工程
   - 文本分析

✅ 系统设计
   - 模块化架构
   - 数据流设计
   - 可扩展性思考

✅ 公益技术应用
   - 真实社会问题解决
   - 作品集亮点
```

---

**现在您对整个项目的框架有了清晰的理解了！** 👍

**下一步**：按照 `QUICKSTART.md` 开始实现代码吧！ 🚀
