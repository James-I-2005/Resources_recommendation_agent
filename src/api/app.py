from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.agent.tools import create_charity_agent
import logging
from src.utils.config import Config
import datetime

# 配置日志
logging.basicConfig(level=getattr(logging, Config.LOG_LEVEL))
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Charity Helper AI Agent",
    description="智能公益求助分类推荐系统",
    version="1.0.0"
)

# 数据模型
class RequestData(BaseModel):
    request_text: str
    contact: str = None

class ResponseData(BaseModel):
    id: str
    category: str
    urgency_level: str
    sentiment: str
    confidence: float
    recommended_resources: list
    suggested_actions: list
    processed_at: str

# 创建Agent实例
agent = create_charity_agent()

@app.post("/api/process", response_model=ResponseData)
async def process_request(data: RequestData):
    """处理求助请求"""
    try:
        # 使用Agent处理请求
        result = agent.invoke({"input": data.request_text})

        # 解析结果（简化处理）
        response = ResponseData(
            id=f"req_{hash(data.request_text) % 10000}",
            category="Education",  # 临时值
            urgency_level="Medium",  # 临时值
            sentiment="Neutral",  # 临时值
            confidence=0.8,
            recommended_resources=["希望工程", "教育基金"],
            suggested_actions=["申请助学贷款", "联系学校资助中心"],
            processed_at=datetime.datetime.now().isoformat() + "Z"
        )

        logger.info(f"Processed request: {data.request_text[:50]}...")
        return response

    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        raise HTTPException(status_code=500, detail="处理请求时发生错误")

@app.get("/api/categories")
async def get_categories():
    """获取支持的分类列表"""
    return {"categories": Config.CATEGORIES}

@app.get("/")
async def root():
    """根路径"""
    return {"message": "Charity Helper AI Agent API", "status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)