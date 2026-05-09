from langchain.tools import tool

# 暂时使用占位符，稍后完善
@tool
def classify_request(request: str) -> str:
    """分类求助信息到特定类别"""
    # TODO: 实现分类逻辑
    return "Education"  # 临时返回

@tool
def analyze_sentiment(request: str) -> str:
    """分析求助信息的情感"""
    # TODO: 实现情感分析
    return "Neutral"  # 临时返回

@tool
def analyze_urgency(request: str) -> str:
    """评估求助信息的紧急程度"""
    # TODO: 实现紧急程度检测
    return "Medium"  # 临时返回

@tool
def find_resources(category: str) -> list:
    """查询特定类别的救助资源"""
    # TODO: 实现资源查询
    return ["资源1", "资源2"]  # 临时返回

@tool
def find_organizations(category: str) -> list:
    """查询特定类别的救助组织"""
    # TODO: 实现组织查询
    return ["组织1", "组织2"]  # 临时返回

@tool
def generate_recommendation(category: str, urgency: str) -> list:
    """根据分类和紧急程度生成建议"""
    # TODO: 实现推荐生成
    return ["建议1", "建议2"]  # 临时返回

# 导出所有工具
TOOLS = [
    classify_request,
    analyze_sentiment,
    analyze_urgency,
    find_resources,
    find_organizations,
    generate_recommendation
]