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