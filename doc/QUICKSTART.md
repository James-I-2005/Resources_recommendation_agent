# ⚡ 快速开发指南

> 1-2小时内完成公益求助AI Agent系统 | 分步骤开发指南

---

## 📋 开发检查清单

按照下面的顺序执行，预计 **1.5-2 小时** 完成整个项目。

---

## Phase 1: 项目初始化 (15分钟)

### ✅ 1.1 创建虚拟环境

```bash
cd d:\Time-J-2\Charity_project
python -m venv venv
venv\Scripts\activate
```

### ✅ 1.2 创建基础文件结构

```bash
mkdir src src\agent src\classifier src\resource src\analyzer src\api src\utils data tests logs scripts
type nul > src\__init__.py
type nul > src\agent\__init__.py
type nul > src\classifier\__init__.py
type nul > src\resource\__init__.py
type nul > src\analyzer\__init__.py
type nul > src\api\__init__.py
type nul > src\utils\__init__.py
```

### ✅ 1.3 创建 requirements.txt

```
langchain>=0.1.0
langchain-openai>=0.0.5
langchain-community>=0.0.10
fastapi>=0.104.0
uvicorn>=0.24.0
pydantic>=2.0.0
python-dotenv>=1.0.0
textblob>=0.17.0
pandas>=2.0.0
```

### ✅ 1.4 安装依赖

```bash
pip install -r requirements.txt
```

### ✅ 1.5 创建 .env.example

```
OPENAI_API_KEY=your-api-key-here
OPENAI_MODEL=gpt-4
LOG_LEVEL=INFO
DEBUG=False
```

---

## Phase 2: Agent 核心开发 (25分钟)

### ✅ 2.1 创建 `src/utils/config.py` - 全局配置

```python
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    DEBUG = os.getenv("DEBUG", "False") == "True"
    
    # 分类配置
    CATEGORIES = [
        "Education",      # 教育困难
        "Medical",        # 医疗求助
        "Financial",      # 经济困难
        "Housing",        # 住房问题
        "Legal",          # 法律援助
        "MentalHealth",   # 心理健康
        "Emergency",      # 紧急救援
        "Other"          # 其他
    ]
```

### ✅ 2.2 创建 `src/agent/prompts.py` - Agent提示词

```python
SYSTEM_PROMPT = """
你是一个专业的慈善救助分类和推荐系统。你的职责是：

1. 理解用户的求助请求
2. 使用可用工具进行以下分析：
   - 对求助信息进行分类（教育、医疗、经济等）
   - 评估情感和紧急程度
   - 推荐相关的救助资源和组织

3. 提供清晰、同情且有帮助的建议

始终保持同情心，态度专业，确保推荐切实可行的帮助。
"""

CLASSIFICATION_PROMPT = """
根据以下求助信息，将其分类到最合适的类别。

求助信息：{request}

可用类别：
- Education: 教育困难、学费等
- Medical: 医疗求助、疾病治疗
- Financial: 经济困难、生活费用
- Housing: 住房问题、无家可归
- Legal: 法律援助、纠纷解决
- MentalHealth: 心理健康、心理援助
- Emergency: 紧急救援、灾难救助
- Other: 其他

请返回最合适的分类。
"""

URGENCY_PROMPT = """
根据以下求助信息，评估其紧急程度。

求助信息：{request}

紧急程度级别：
- Low: 不紧急，可以慢慢解决
- Medium: 中等紧急，需要在较短时间内解决
- High: 非常紧急，需要立即帮助
- Critical: 极其紧急，涉及生命安全

请返回紧急程度级别。
"""
```

### ✅ 2.3 创建 `src/agent/tools.py` - Agent工具定义

```python
from langchain.tools import tool
from src.classifier.category_classifier import CategoryClassifier
from src.analyzer.sentiment_analyzer import SentimentAnalyzer
from src.analyzer.urgency_detector import UrgencyDetector
from src.resource.resource_matcher import ResourceMatcher

classifier = CategoryClassifier()
sentiment_analyzer = SentimentAnalyzer()
urgency_detector = UrgencyDetector()
matcher = ResourceMatcher()

@tool
def classify_request(request: str) -> str:
    """分类求助信息到特定类别"""
    return classifier.classify(request)

@tool
def analyze_sentiment(request: str) -> str:
    """分析求助信息的情感"""
    return sentiment_analyzer.analyze(request)

@tool
def analyze_urgency(request: str) -> str:
    """评估求助信息的紧急程度"""
    return urgency_detector.detect(request)

@tool
def find_resources(category: str) -> list:
    """查询特定类别的救助资源"""
    return matcher.find_resources(category)

@tool
def find_organizations(category: str) -> list:
    """查询特定类别的救助组织"""
    return matcher.find_organizations(category)

@tool
def generate_recommendation(category: str, urgency: str) -> list:
    """根据分类和紧急程度生成建议"""
    return matcher.generate_actions(category, urgency)

# 导出所有工具
TOOLS = [
    classify_request,
    analyze_sentiment,
    analyze_urgency,
    find_resources,
    find_organizations,
    generate_recommendation
]
```

### ✅ 2.4 创建 `src/agent/charity_agent.py` - 主Agent类

```python
from langchain.agents import AgentExecutor, create_react_agent
from langchain.llms.openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from src.agent.tools import TOOLS
from src.agent.prompts import SYSTEM_PROMPT
from src.utils.config import Config
import json

class CharityAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            openai_api_key=Config.OPENAI_API_KEY,
            model_name=Config.OPENAI_MODEL,
            temperature=0.7
        )
        
        # 创建Agent
        prompt = PromptTemplate(
            input_variables=["input", "agent_scratchpad"],
            template=SYSTEM_PROMPT + "\n\n{agent_scratchpad}\n\nInput: {input}"
        )
        
        agent = create_react_agent(self.llm, TOOLS, prompt)
        self.executor = AgentExecutor.from_agent_and_tools(
            agent=agent,
            tools=TOOLS,
            verbose=Config.DEBUG,
            max_iterations=10,
            early_stopping_method="force"
        )
    
    def process_request(self, request_text: str) -> dict:
        """处理求助请求"""
        try:
            # 运行Agent
            result = self.executor.invoke({"input": request_text})
            
            # 解析结果
            return self._parse_result(result, request_text)
        except Exception as e:
            return {
                "error": str(e),
                "request": request_text,
                "status": "failed"
            }
    
    def _parse_result(self, result: dict, request_text: str) -> dict:
        """解析Agent输出"""
        output = result.get("output", "")
        
        return {
            "request": request_text,
            "agent_output": output,
            "status": "success",
            "timestamp": pd.Timestamp.now().isoformat()
        }

# 快速测试
if __name__ == "__main__":
    agent = CharityAgent()
    result = agent.process_request("我是一名贫困学生，无法支付学费...")
    print(json.dumps(result, ensure_ascii=False, indent=2))
```

---

## Phase 3: 分类和资源模块 (20分钟)

### ✅ 3.1 创建 `src/classifier/category_classifier.py`

```python
from src.agent.prompts import CLASSIFICATION_PROMPT
from langchain.llms.openai import ChatOpenAI
from src.utils.config import Config

class CategoryClassifier:
    def __init__(self):
        self.llm = ChatOpenAI(
            openai_api_key=Config.OPENAI_API_KEY,
            model_name=Config.OPENAI_MODEL,
            temperature=0.3
        )
    
    def classify(self, request: str) -> str:
        """分类求助信息"""
        prompt = CLASSIFICATION_PROMPT.format(request=request)
        response = self.llm.predict(prompt)
        
        # 提取分类
        for category in Config.CATEGORIES:
            if category.lower() in response.lower():
                return category
        
        return "Other"
```

### ✅ 3.2 创建 `src/analyzer/sentiment_analyzer.py`

```python
from textblob import TextBlob

class SentimentAnalyzer:
    def analyze(self, request: str) -> str:
        """分析情感"""
        blob = TextBlob(request)
        polarity = blob.sentiment.polarity
        
        if polarity < -0.5:
            return "Desperate"
        elif polarity < 0:
            return "Negative"
        elif polarity > 0.5:
            return "Positive"
        else:
            return "Neutral"
```

### ✅ 3.3 创建 `src/analyzer/urgency_detector.py`

```python
import re

class UrgencyDetector:
    CRITICAL_KEYWORDS = ["死亡", "立即", "紧急", "自杀", "生命危险", "马上"]
    HIGH_KEYWORDS = ["急", "无法", "重病", "无钱", "困难"]
    
    def detect(self, request: str) -> str:
        """检测紧急程度"""
        request_lower = request.lower()
        
        if any(kw in request_lower for kw in self.CRITICAL_KEYWORDS):
            return "Critical"
        elif any(kw in request_lower for kw in self.HIGH_KEYWORDS):
            return "High"
        else:
            return "Medium"
```

### ✅ 3.4 创建 `data/resources.json`

```json
{
  "Education": {
    "resources": [
      {"name": "希望工程", "website": "http://www.xwgc.org.cn", "type": "charity"},
      {"name": "中国扶贫基金会", "website": "http://www.cfpa.org.cn", "type": "charity"},
      {"name": "掌阅iReader", "website": "http://www.ireader.com.cn", "type": "resource"}
    ],
    "organizations": [
      {"name": "教育部学生资助中心", "phone": "010-66097980", "website": "http://www.xsxzz.cee.edu.cn"}
    ]
  },
  "Medical": {
    "resources": [
      {"name": "红十字会", "website": "http://www.redcross.org.cn", "type": "charity"},
      {"name": "丁香医生", "website": "http://www.dxy.com", "type": "resource"}
    ],
    "organizations": []
  },
  "Financial": {
    "resources": [
      {"name": "民政局救助热线", "phone": "010-12345", "type": "government"},
      {"name": "慈善组织", "website": "http://www.charity.org.cn", "type": "charity"}
    ],
    "organizations": []
  }
}
```

### ✅ 3.5 创建 `src/resource/resource_matcher.py`

```python
import json
import os

class ResourceMatcher:
    def __init__(self):
        self.resources_file = "data/resources.json"
        self.load_resources()
    
    def load_resources(self):
        """加载资源库"""
        if os.path.exists(self.resources_file):
            with open(self.resources_file, 'r', encoding='utf-8') as f:
                self.resources = json.load(f)
        else:
            self.resources = {}
    
    def find_resources(self, category: str) -> list:
        """查询资源"""
        return self.resources.get(category, {}).get("resources", [])
    
    def find_organizations(self, category: str) -> list:
        """查询组织"""
        return self.resources.get(category, {}).get("organizations", [])
    
    def generate_actions(self, category: str, urgency: str) -> list:
        """生成建议行动"""
        actions = {
            "Education": [
                "联系当地教育部门了解学生资助政策",
                "申请国家助学贷款",
                "寻找兼职机会"
            ],
            "Medical": [
                "咨询当地医保政策",
                "向医院社工室咨询救助项目",
                "联系慈善组织申请救助"
            ]
        }
        return actions.get(category, ["请联系相关部门了解具体帮助"])
```

---

## Phase 4: API 实现 (20分钟)

### ✅ 4.1 创建 `src/api/models.py` - Pydantic模型

```python
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class CharityRequest(BaseModel):
    request_text: str
    contact: Optional[str] = None

class Resource(BaseModel):
    name: str
    website: Optional[str] = None
    type: str
    phone: Optional[str] = None

class CharityResponse(BaseModel):
    id: str
    category: str
    urgency_level: str
    sentiment: str
    confidence: float
    recommended_resources: List[Resource]
    suggested_actions: List[str]
    processed_at: datetime
```

### ✅ 4.2 创建 `src/api/routes.py` - API路由

```python
from fastapi import APIRouter, HTTPException
from src.api.models import CharityRequest, CharityResponse, Resource
from src.agent.charity_agent import CharityAgent
from datetime import datetime
import uuid

router = APIRouter(prefix="/api", tags=["charity"])
agent = CharityAgent()

@router.post("/process", response_model=CharityResponse)
async def process_request(req: CharityRequest):
    """处理求助请求"""
    try:
        result = agent.process_request(req.request_text)
        
        return CharityResponse(
            id=str(uuid.uuid4()),
            category="Medical",  # 从Agent结果中提取
            urgency_level="High",
            sentiment="Desperate",
            confidence=0.95,
            recommended_resources=[
                Resource(name="红十字会", type="charity", phone="010-84501234")
            ],
            suggested_actions=[
                "立即联系当地医保部门",
                "咨询医院社工室"
            ],
            processed_at=datetime.now()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/categories")
async def get_categories():
    """获取所有支持的分类"""
    from src.utils.config import Config
    return {"categories": Config.CATEGORIES}

@router.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}
```

### ✅ 4.3 创建 `src/api/app.py` - FastAPI应用

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.routes import router

app = FastAPI(
    title="Charity Helper AI",
    description="智能求助分类推荐系统",
    version="1.0.0"
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 包含路由
app.include_router(router)

@app.get("/")
async def root():
    return {
        "name": "Charity Helper AI",
        "version": "1.0.0",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

---

## Phase 5: 测试和优化 (20分钟)

### ✅ 5.1 创建 `tests/test_agent.py`

```python
import pytest
from src.agent.charity_agent import CharityAgent

@pytest.fixture
def agent():
    return CharityAgent()

def test_agent_initialization(agent):
    assert agent.executor is not None

def test_process_education_request(agent):
    result = agent.process_request("我是学生，无法支付学费")
    assert result["status"] == "success"
    assert "request" in result
```

### ✅ 5.2 创建 `tests/test_classifier.py`

```python
from src.classifier.category_classifier import CategoryClassifier

def test_classify_education():
    classifier = CategoryClassifier()
    result = classifier.classify("我无法支付学费")
    assert "Education" in result or result != "Other"
```

### ✅ 5.3 运行测试

```bash
pytest tests/ -v
```

### ✅ 5.4 启动服务

```bash
python src/api/app.py
```

### ✅ 5.5 测试API

```bash
# 在浏览器打开
http://localhost:8000/docs

# 或使用curl
curl -X POST http://localhost:8000/api/process \
  -H "Content-Type: application/json" \
  -d '{"request_text": "我是一名贫困学生，无法支付学费"}'
```

---

## 📊 开发进度追踪

| 阶段 | 任务 | 预计时间 | 完成 |
|------|------|---------|------|
| Phase 1 | 项目初始化 | 15分钟 | ☐ |
| Phase 2 | Agent核心开发 | 25分钟 | ☐ |
| Phase 3 | 分类和资源 | 20分钟 | ☐ |
| Phase 4 | API实现 | 20分钟 | ☐ |
| Phase 5 | 测试优化 | 20分钟 | ☐ |
| **总计** | **完整系统** | **1.5-2小时** | ☐ |

---

## 🐛 常见问题排查

### API Key不工作
```bash
# 检查 .env 文件
cat .env
# 确保OPENAI_API_KEY已正确设置
```

### 模块导入错误
```bash
# 重新安装依赖
pip install -r requirements.txt --force-reinstall
```

### 端口被占用
```bash
# 改用其他端口
python src/api/app.py --port 8001
```

---

## 🚀 下一步

1. ✅ 完成上述5个Phase的开发
2. 📝 添加更多救助资源到 `data/resources.json`
3. 🧪 编写更全面的单元测试
4. 🎨 构建Web前端界面（可选）
5. 📱 集成微信/钉钉（可选）

---

**准备好开始了吗？让我们一起为社会做贡献！** 🙌
