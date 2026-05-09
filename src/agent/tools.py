from langchain.tools import tool
from langchain_openai import ChatOpenAI
from src.classifier.category_classifier import CategoryClassifier
from src.analyzer.sentiment_analyzer import SentimentAnalyzer
from src.analyzer.urgency_detector import UrgencyDetector
from src.resource.resource_matcher import ResourceMatcher
from src.utils.config import Config

# 初始化组件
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

# 初始化DeepSeek LLM
def get_llm():
    return ChatOpenAI(
        api_key=Config.DEEPSEEK_API_KEY,
        base_url=Config.DEEPSEEK_BASE_URL,
        model=Config.DEEPSEEK_MODEL,
        temperature=0.7
    )

# 简化Agent创建（暂时返回LLM实例）
def create_charity_agent():
    return get_llm()