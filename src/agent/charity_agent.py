from langchain_openai import ChatOpenAI
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from src.agent.tools import TOOLS
from src.agent.prompts import SYSTEM_PROMPT
from src.utils.config import Config

class CharityAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=Config.DEEPSEEK_API_KEY,
            base_url=Config.DEEPSEEK_BASE_URL,
            model=Config.DEEPSEEK_MODEL,
            temperature=0.7
        )
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ])
        
        agent = create_openai_tools_agent(self.llm, TOOLS, prompt)
        self.agent_executor = AgentExecutor(agent=agent, tools=TOOLS, verbose=True)
    
    def process_request(self, request_text: str) -> dict:
        """处理求助请求"""
        try:
            result = self.agent_executor.invoke({"input": request_text})
            # TODO: 解析结果为结构化数据
            return {
                "category": "Education",  # 临时
                "urgency_level": "Medium",
                "sentiment": "Neutral",
                "recommended_resources": ["资源1"],
                "suggested_actions": ["建议1"],
                "raw_result": result["output"]
            }
        except Exception as e:
            return {"error": str(e)}