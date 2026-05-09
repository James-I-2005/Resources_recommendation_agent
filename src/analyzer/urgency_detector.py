from langchain_openai import ChatOpenAI
from src.utils.config import Config
from src.agent.prompts import URGENCY_PROMPT

class UrgencyDetector:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=Config.DEEPSEEK_API_KEY,
            base_url=Config.DEEPSEEK_BASE_URL,
            model=Config.DEEPSEEK_MODEL,
            temperature=0.3
        )

    def detect(self, request: str) -> str:
        """使用LLM评估紧急程度"""
        prompt = URGENCY_PROMPT.format(request=request)
        response = self.llm.invoke(prompt)
        return response.content.strip()