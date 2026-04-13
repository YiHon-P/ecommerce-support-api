# api_server.py
# 电商智能客服 API 网关
# 启动命令: python api_server.py
# 依赖: pip install fastapi uvicorn python-multipart httpx

from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel
from typing import Optional, List
import httpx
import json
import os
from datetime import datetime
import asyncio

app = FastAPI(title="Ecommerce Support API", version="1.0.0")

# 配置
API_KEY = os.getenv("API_SECRET_KEY", "your_secret_key_here")  # 修改为你的密钥
OPENCLAW_GATEWAY_URL = os.getenv("OPENCLAW_GATEWAY_URL", "http://127.0.0.1:3000")

# 请求模型
class SupportRequest(BaseModel):
    customer_message: str
    product_context: Optional[str] = None
    order_status: Optional[str] = None

# 响应模型
class SupportResponse(BaseModel):
    intent: str
    sentiment: str
    urgency: str
    suggested_action: str
    draft_reply: str
    tags: List[str]
    timestamp: str

# 鉴权中间件
async def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return True

@app.get("/")
def read_root():
    return {"status": "online", "service": "Ecommerce Support API", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/api/support/reply", response_model=SupportResponse)
async def generate_support_reply(
    request: SupportRequest,
    auth: bool = Depends(verify_api_key)
):
    """
    生成客服回复
    - 输入: 客户消息
    - 输出: 结构化建议 + 回复草稿
    """
    try:
        # 构建调用 OpenClaw 的请求
        payload = {
            "message": f"""
请作为电商客服主管处理以下客户消息：
客户消息: {request.customer_message}
产品信息: {request.product_context or "未知"}
订单状态: {request.order_status or "未知"}

请严格按照以下 JSON 格式返回（不要包含其他文本）：
{{
  "intent": "意图分类",
  "sentiment": "情绪等级 (angry/neutral/happy)",
  "urgency": "紧急程度 (low/normal/high/critical)",
  "suggested_action": "建议操作",
  "draft_reply": "回复文本",
  "tags": ["标签1", "标签2"]
}}
""",
            "model": "qwen/qwen3.5-122b"  # 根据你的配置调整
        }

        # 调用 OpenClaw 网关 (假设暴露了 /api/run 或通过 webhook)
        # 注意：实际部署时需根据 OpenClaw 的具体 API 接口调整
        # 这里使用模拟逻辑演示，真实环境请取消下方注释并配置
        
        # --- 模拟响应 (开发阶段) ---
        if "破" in request.customer_message or "退款" in request.customer_message:
            mock_response = {
                "intent": "quality_complaint",
                "sentiment": "angry",
                "urgency": "high",
                "suggested_action": "full_refund_or_replace",
                "draft_reply": "亲，真的非常抱歉！看到您发的情况确实是我们质检的疏忽，让您失望了😭。我们绝不推卸责任！现在为您申请**全额退款**，衣服您不用寄回，直接送给您处理，或者我们马上为您**免费补发一件全新升级款**（加急发货），您看哪种方案更合适？",
                "tags": ["质量", "退款", "情绪激动"]
            }
        else:
            mock_response = {
                "intent": "inquiry",
                "sentiment": "neutral",
                "urgency": "low",
                "suggested_action": "send_info",
                "draft_reply": "亲，您好！关于您咨询的产品，我们的纯棉T恤采用100%新疆长绒棉，透气舒适。尺码偏标准，建议按平时尺码购买。如有其他问题，欢迎随时联系我们！",
                "tags": ["咨询", "产品参数"]
            }
        
        # --- 真实调用示例 (取消注释并配置 OpenClaw 接口) ---
        # async with httpx.AsyncClient() as client:
        #     resp = await client.post(f"{OPENCLAW_GATEWAY_URL}/api/run", json=payload, timeout=30)
        #     result = resp.json()
        #     # 解析 result 中的 content 字段为 JSON
        #     mock_response = json.loads(result.get("content", "{}"))
        # ----------------------------------------------

        return SupportResponse(
            intent=mock_response.get("intent", "unknown"),
            sentiment=mock_response.get("sentiment", "neutral"),
            urgency=mock_response.get("urgency", "low"),
            suggested_action=mock_response.get("suggested_action", "send_info"),
            draft_reply=mock_response.get("draft_reply", "亲，请稍等，正在为您核实。"),
            tags=mock_response.get("tags", []),
            timestamp=datetime.utcnow().isoformat()
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Error: {str(e)}")

@app.post("/api/support/batch")
async def batch_process(request: List[SupportRequest], auth: bool = Depends(verify_api_key)):
    """批量处理 (可选)"""
    results = []
    for item in request:
        # 复用单条逻辑
        pass
    return {"processed": len(results), "results": results}

if __name__ == "__main__":
    import uvicorn
    print("🚀 启动电商客服 API 服务...")
    print(f"📍 监听地址: http://0.0.0.0:8000")
    print(f"🔑 API Key: {API_KEY}")
    uvicorn.run(app, host="0.0.0.0", port=8000)