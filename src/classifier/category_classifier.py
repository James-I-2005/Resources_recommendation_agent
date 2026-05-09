from langchain_openai import ChatOpenAI
from src.utils.config import Config
from src.agent.prompts import CLASSIFICATION_PROMPT

class CategoryClassifier:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=Config.DEEPSEEK_API_KEY,
            base_url=Config.DEEPSEEK_BASE_URL,
            model=Config.DEEPSEEK_MODEL,
            temperature=0.3
        )

    def classify(self, request: str) -> str:
        """使用LLM对求助信息进行分类"""
        prompt = CLASSIFICATION_PROMPT.format(request=request)
        response = self.llm.invoke(prompt)
        # 简单解析响应，实际项目中需要更复杂的解析
        return response.content.strip()