import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
    DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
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