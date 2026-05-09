# Phase 2 开发者学习笔记 - Agent核心开发

## 📚 从Agent核心开发中学习

Phase 2构建了AI Agent的核心逻辑，涉及LLM集成、工具调用、模块协作等关键技术。

## 🎯 核心模块解析

### 1. 配置管理 (`src/utils/config.py`)

**关键代码段**：
```python
class Config:
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
    DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
```

**调试技巧**：
```python
# 测试配置加载
from src.utils.config import Config
print(f"API Key: {Config.DEEPSEEK_API_KEY[:10]}...")  # 只显示前10位
print(f"Model: {Config.DEEPSEEK_MODEL}")
```

### 2. Agent工具 (`src/agent/tools.py`)

**关键代码段**：
```python
@tool
def classify_request(request: str) -> str:
    """分类求助信息到特定类别"""
    return classifier.classify(request)

TOOLS = [classify_request, analyze_sentiment, analyze_urgency,
         find_resources, find_organizations, generate_recommendation]
```

**调试技巧**：
```python
# 测试工具加载
from src.agent.tools import TOOLS
for tool in TOOLS:
    print(f"Tool: {tool.name} - {tool.description}")

# 测试单个工具
from src.agent.tools import classify_request
result = classify_request("我是一名贫困学生")
print(f"Classification result: {result}")
```

### 3. 分类器 (`src/classifier/category_classifier.py`)

**关键代码段**：
```python
def classify(self, request: str) -> str:
    prompt = CLASSIFICATION_PROMPT.format(request=request)
    response = self.llm.invoke(prompt)
    return response.content.strip()
```

**调试技巧**：
```python
# 测试分类器
from src.classifier.category_classifier import CategoryClassifier
classifier = CategoryClassifier()

test_cases = [
    "我无法支付大学学费",
    "我的孩子需要紧急医疗救助",
    "我失业了需要经济帮助"
]

for case in test_cases:
    result = classifier.classify(case)
    print(f"Input: {case}")
    print(f"Category: {result}")
    print("-" * 40)
```

### 4. 情感分析器 (`src/analyzer/sentiment_analyzer.py`)

**关键代码段**：
```python
def analyze(self, request: str) -> str:
    blob = TextBlob(request)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"
```

**调试技巧**：
```python
# 测试情感分析
from src.analyzer.sentiment_analyzer import SentimentAnalyzer
analyzer = SentimentAnalyzer()

test_texts = [
    "我非常绝望，需要帮助",  # 应该返回Negative
    "谢谢你们的帮助",        # 应该返回Positive
    "我需要一些建议"          # 应该返回Neutral
]

for text in test_texts:
    result = analyzer.analyze(text)
    print(f"Text: {text}")
    print(f"Sentiment: {result}")
    print("-" * 30)
```

### 5. 资源匹配器 (`src/resource/resource_matcher.py`)

**关键代码段**：
```python
def find_resources(self, category: str) -> list:
    return self.resources.get(category, {}).get("resources", [])

def generate_actions(self, category: str, urgency: str) -> list:
    actions = base_actions.get(category, ["联系相关政府部门", "寻求专业帮助"])
    if urgency in ["High", "Critical"]:
        actions.insert(0, "立即寻求紧急帮助")
    return actions
```

**调试技巧**：
```python
# 测试资源匹配
from src.resource.resource_matcher import ResourceMatcher
matcher = ResourceMatcher()

categories = ["Education", "Medical", "Financial"]
for cat in categories:
    resources = matcher.find_resources(cat)
    organizations = matcher.find_organizations(cat)
    actions = matcher.generate_actions(cat, "High")

    print(f"Category: {cat}")
    print(f"Resources: {resources}")
    print(f"Organizations: {organizations}")
    print(f"Actions: {actions}")
    print("=" * 50)
```

### 6. API应用 (`src/api/app.py`)

**关键代码段**：
```python
@app.post("/api/process", response_model=ResponseData)
async def process_request(data: RequestData):
    try:
        result = agent.invoke({"input": data.request_text})
        # 解析结果...
        return response
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        raise HTTPException(status_code=500, detail="处理请求时发生错误")
```

**调试技巧**：
```python
# 测试API（不启动服务器）
import requests

# 模拟请求数据
test_data = {
    "request_text": "我是一名贫困大学生，无法支付学费",
    "contact": "13800138000"
}

# 如果服务器运行中，可以取消注释测试
# response = requests.post("http://localhost:8000/api/process", json=test_data)
# print(response.json())
```

## 🔧 调试工作流

### 1. 环境检查
```python
# 检查所有导入
try:
    from src.utils.config import Config
    from src.agent.tools import TOOLS, get_llm
    from src.classifier.category_classifier import CategoryClassifier
    from src.analyzer.sentiment_analyzer import SentimentAnalyzer
    from src.analyzer.urgency_detector import UrgencyDetector
    from src.resource.resource_matcher import ResourceMatcher
    print("✅ 所有模块导入成功")
except ImportError as e:
    print(f"❌ 导入失败: {e}")
```

### 2. LLM连接测试
```python
# 测试DeepSeek连接
from src.agent.tools import get_llm
llm = get_llm()
try:
    response = llm.invoke("Hello")
    print(f"✅ LLM连接成功: {response.content[:50]}...")
except Exception as e:
    print(f"❌ LLM连接失败: {e}")
```

### 3. 端到端测试
```python
# 完整流程测试
from src.classifier.category_classifier import CategoryClassifier
from src.analyzer.sentiment_analyzer import SentimentAnalyzer
from src.resource.resource_matcher import ResourceMatcher

# 测试数据
request = "我是一名贫困学生，无法支付大学学费，希望能得到帮助。"

# 分类
classifier = CategoryClassifier()
category = classifier.classify(request)
print(f"分类: {category}")

# 情感分析
analyzer = SentimentAnalyzer()
sentiment = analyzer.analyze(request)
print(f"情感: {sentiment}")

# 资源推荐
matcher = ResourceMatcher()
resources = matcher.find_resources(category)
organizations = matcher.find_organizations(category)
actions = matcher.generate_actions(category, "High")

print(f"推荐资源: {resources}")
print(f"推荐组织: {organizations}")
print(f"建议行动: {actions}")
```

## 🚨 常见问题及解决方案

### 问题1: LangChain版本兼容性
```
错误: cannot import name 'initialize_agent'
解决: 使用简化版本或升级LangChain
```

### 问题2: DeepSeek API连接失败
```
检查:
- API Key是否正确
- Base URL是否正确
- 网络连接是否正常
```

### 问题3: 模块导入失败
```
检查:
- Python路径是否正确
- 虚拟环境是否激活
- 文件是否存在且语法正确
```

### 问题4: 情感分析结果不准确
```
TextBlob是简单实现，考虑:
- 使用更先进的模型
- 添加自定义关键词匹配
- 结合上下文分析
```

## 💡 进阶学习点

1. **Agent框架**：了解LangChain Agent的工作原理
2. **LLM集成**：掌握不同API的集成方式
3. **工具设计**：学习如何设计有效的工具函数
4. **错误处理**：实现健壮的异常处理机制
5. **性能优化**：缓存、异步处理等优化技巧

完成这些调试后，你将完全掌握这个项目的核心逻辑！