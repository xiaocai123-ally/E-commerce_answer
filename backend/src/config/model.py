# 使用通义千问模型
import os

from langchain_community.chat_models import ChatTongyi
from dotenv import load_dotenv

# 加载.env文件中的环境变量  override=True 读取.env文件中的环境变量
load_dotenv(override=True)
def get_qwen_model():
    return ChatTongyi(
    model_name="qwen-max",
    temperature=0.2,  # 控制创造性
    max_tokens=2000,  # 最大输出长度
    streaming=False,  # 关闭流式输出
    enable_search=True  # 启用联网搜索增强,
)

api = os.getenv("DASHSCOPE_API_KEY")
print(api)

