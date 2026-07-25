# from pathlib import Path
#
# current_script = Path(__file__).resolve()
#
# # 2. 向上跳转3级父目录（第三级父目录）
# root_dir = current_script.parent.parent.parent
# print("第三级父目录路径：", root_dir)
#
# # 3. 拼接目标文件夹、目标文件（按需修改文件夹名、文件名）
# target_folder = root_dir / 'frontend'  # 根目录下的 docs/sql 文件夹
# target_file = target_folder / "index.html" # 指定文件
from langchain_community.chat_models import ChatTongyi

model = ChatTongyi(
    model_name="qwen-max",
    temperature=0.2,  # 控制创造性
    max_tokens=2000,  # 最大输出长度
    streaming=False,  # 关闭流式输出
    enable_search=True  # 启用联网搜索增强
)
print(model.invoke("你是谁"))