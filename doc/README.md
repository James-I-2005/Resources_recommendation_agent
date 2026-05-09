# 🤖 Charity Helper AI Agent

> 用Python + AI Agent赋能公益 | 一个智能求助分类推荐系统

## ✨ 项目概述

**Charity Helper** 是一个利用AI Agent技术的公益求助智能助手系统，帮助求助者快速找到合适的救助资源。

### 🎯 核心功能

```
用户输入求助信息 
    ↓
AI Agent 智能分析
    ├─ 自动分类（教育/医疗/经济/法律等）
    ├─ 评估紧急程度
    ├─ 分析情感态度
    └─ 智能推荐
    ↓
推荐最合适的救助资源和组织
```

### 🚀 一键体验

```bash
# 1. 克隆项目
git clone https://github.com/yourusername/charity-helper-agent.git
cd charity-helper-agent

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置API密钥
cp .env.example .env
# 编辑 .env 文件，填入您的 OpenAI API Key

# 4. 启动服务
python src/api/app.py

# 5. 打开浏览器
# http://localhost:8000/docs
```

---

## 🛠️ 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| **AI框架** | LangChain | Agent工具调用框架 |
| **LLM模型** | GPT-4 / Claude | 自然语言理解 |
| **Web框架** | FastAPI | 高性能API服务 |
| **数据格式** | JSON | 资源库和组织数据 |
| **语言** | Python 3.10+ | 核心开发语言 |

---

## 📂 项目结构

**详细结构说明请查看** → [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

快速参考：
```
charity_project/
├── src/
│   ├── agent/              # AI Agent核心
│   ├── classifier/         # 分类模块
│   ├── resource/           # 资源推荐
│   ├── api/                # FastAPI接口
│   └── utils/              # 工具函数
├── data/                   # 资源数据库
├── tests/                  # 单元测试
└── requirements.txt        # 依赖
```

---

## 🔄 工作流程

### Agent 工具调用流程

```python
# 示例：用户求助
request = "我是一名贫困学生，无法支付大学学费..."

# Agent会自动调用以下工具：
1. classify_request()           # → 分类：Education
2. analyze_sentiment()          # → 情感：Desperate
3. analyze_urgency()            # → 紧急度：High
4. find_organizations()         # → 查询救助组织
5. find_resources()             # → 查询相关资源
6. generate_recommendation()    # → 生成推荐

# 返回结果
{
  "category": "Education",
  "urgency_level": "High",
  "sentiment": "Desperate",
  "recommended_resources": [
    "希望工程",
    "中国扶贫基金会"
  ],
  "suggested_actions": [
    "联系当地学生资助中心",
    "申请国家助学贷款",
    "寻找兼职机会减轻负担"
  ]
}
```

---

## 📊 支持的求助分类

| 类别 | 图标 | 示例 | 推荐资源 |
|------|------|------|----------|
| 教育困难 | 🎓 | 学费无法支付 | 希望工程、教育基金 |
| 医疗求助 | 🏥 | 重大疾病治疗费 | 红十字会、医疗基金 |
| 经济困难 | 💰 | 生活困难无人照顾 | 民政救助、社区帮助 |
| 住房问题 | 🏠 | 无家可归需要住所 | 慈善机构、政府保障 |
| 法律援助 | ⚖️ | 需要法律帮助 | 法律援助中心、律师团队 |
| 心理健康 | 💭 | 抑郁症需要帮助 | 心理援助热线、专业咨询 |
| 紧急救援 | 🚨 | 自然灾害、事故 | 应急管理、救灾队伍 |

---

## 🔌 API 使用示例

### 处理求助请求

```bash
curl -X POST http://localhost:8000/api/process \
  -H "Content-Type: application/json" \
  -d '{
    "request_text": "我的孩子患有白血病，医疗费用太高，我们无法承担...",
    "contact": "13800138000"
  }'
```

**响应示例**：
```json
{
  "id": "req_12345",
  "category": "Medical",
  "urgency_level": "Critical",
  "sentiment": "Desperate",
  "confidence": 0.95,
  "recommended_resources": [
    {
      "name": "中国红十字会",
      "website": "https://www.redcross.org.cn",
      "phone": "010-84501234",
      "type": "government"
    },
    {
      "name": "白血病患者救助基金",
      "website": "example.com",
      "phone": "010-87654321",
      "type": "charity"
    }
  ],
  "suggested_actions": [
    "立即联系当地医保局了解补助政策",
    "咨询医院社工室的贫困患者救助项目",
    "申请红十字会的医疗救助",
    "考虑众筹平台的医疗众筹"
  ],
  "processed_at": "2024-05-09T10:30:00Z"
}
```

### 获取分类列表

```bash
curl http://localhost:8000/api/categories
```

---

## 🧪 测试

```bash
# 运行所有测试
pytest tests/

# 运行特定测试
pytest tests/test_agent.py -v

# 带覆盖率报告
pytest tests/ --cov=src
```

---

## 🎨 可视化工具

### Swagger UI (自动生成的API文档)
```
http://localhost:8000/docs
```

### ReDoc (重新分组的API文档)
```
http://localhost:8000/redoc
```

---

## 🌟 主要特性

- ✅ **AI驱动**：使用LangChain和GPT进行智能分析
- ✅ **工具调用**：Agent自动调用多个专业工具
- ✅ **多分类**：支持7+种求助类别
- ✅ **资源推荐**：智能匹配最相关的救助资源
- ✅ **实时性**：可快速添加新资源和组织
- ✅ **扩展性**：易于集成微信、小程序等平台
- ✅ **开源**：完全开放源码，欢迎贡献

---

## 🔮 未来规划

### Phase 2（Web界面）
- React/Vue 前端界面
- 用户反馈和评分系统
- 求助历史记录

### Phase 3（高级特性）
- 多Agent协作
- 机器学习排序优化
- 知识图谱集成
- 自动化资源爬虫

### Phase 4（生态）
- 微信小程序版本
- 微信公众号集成
- 支付宝小程序版本
- 社区志愿者报名系统

---

## 📋 开发时间线

| 阶段 | 时间 | 任务 |
|------|------|------|
| 项目搭建 | 15分钟 | 目录结构 + 基础配置 |
| Agent开发 | 25分钟 | 核心逻辑 + 工具定义 |
| 分类推荐 | 20分钟 | 分类器 + 资源库 |
| API实现 | 20分钟 | FastAPI路由 + 模型 |
| 测试调优 | 20分钟 | 单元测试 + Bug修复 |

**总耗时**：约 1.5-2 小时

---

## 🤝 贡献指南

欢迎提交 Pull Request 或 Issue！

### 贡献方式
1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 📜 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

---

## 📞 联系方式

- 🐛 Bug报告：[GitHub Issues](https://github.com/yourusername/charity-helper-agent/issues)
- 💬 讨论：[GitHub Discussions](https://github.com/yourusername/charity-helper-agent/discussions)
- 📧 邮件：your.email@example.com

---

## 🙏 致谢

感谢以下组织和项目的启发：
- [LangChain](https://python.langchain.com/)
- [FastAPI](https://fastapi.tiangolo.com/)
- [OpenAI](https://openai.com/)

---

**Made with ❤️ for social good** | 用AI技术赋能公益事业
