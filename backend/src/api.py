import time
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import FileResponse
from starlette.middleware.cors import CORSMiddleware
from backend.src.main import processing_chain

app = FastAPI(title="电商客服系统")

# 跨域配置，允许前端http://localhost访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 定义请求参数
class FeedbackRequest(BaseModel):
    content: str               # 用户反馈内容
    user_id: str = "anonymous" # 用户ID，默认为匿名用户

#==========================业务接口==========================================
# 返回前端页面（现在你用Nginx托管静态页面，这个接口可以不用）
# @app.get("/")
# async def read_index():
#     current_script = Path(__file__).resolve()
#     root_dir = current_script.parent.parent.parent
#     target_folder = root_dir / 'frontend'
#     target_file = target_folder / "index.html"
#     return FileResponse(target_file)

# 核心反馈接口
@app.post("/process-feedback")
async def process_feedback(request: FeedbackRequest):
    try:
        start = time.time()
        result = processing_chain.invoke(request.content)
        elapsed = time.time() - start

        return {
            "success": True,
            "processing_time": f"{elapsed:.2f}s",
            "result": result
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"处理失败: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    # 关键修改 host=0.0.0.0，允许同网络Nginx容器访问
    uvicorn.run(app, host="0.0.0.0", port=8000)