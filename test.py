import langchain
import langchain_core
import langgraph

import os
from dotenv import load_dotenv 
load_dotenv(override=True)

# ——————————————————————————————————————————————————————————————————————————————————————
# DeepSeek_API_KEY = os.getenv("DEEPSEEK_API_KEY")
# print(DeepSeek_API_KEY)  # 可以通过打印查看

# from langchain_deepseek import ChatDeepSeek

# model = ChatDeepSeek(model="deepseek-chat")
# question = "你好，请你介绍一下你自己。"
# # 使用流式调用
# print("流式输出:")
# for chunk in model.stream(question):
#     print(chunk.content, end="", flush=True)

# print("\n" + "="*50)

# # 对比非流式调用
# result = model.invoke(question)
# print("非流式输出:")
# print(result.content)

# # 使用 Qwen 模型的示例
# print("\n" + "="*50)
# print("使用 Qwen 模型:")

# ——————————————————————————————————————————————————————————————————————————————————————
# 从环境变量获取阿里云 API Key
# aliyun_api_key = os.getenv("ALIYUN_API_KEY")
# print(aliyun_api_key)
# if aliyun_api_key:
#     from langchain_community.llms import Tongyi
#     # 初始化 Qwen 模型
#     qwen_model = Tongyi(
#         model_name="qwen-turbo",  # 或者使用 "qwen-turbo", "qwen-max" 等
#         dashscope_api_key=aliyun_api_key
#     )
#     # 非流式调用
#     question = "请介绍下你自己"
#     result = qwen_model.invoke(question)
#     print("Qwen 非流式输出:")
#     print(result)
    
#     # 流式调用
#     print("\nQwen 流式输出:")
#     for chunk in qwen_model.stream(question):
#         print(chunk, end="", flush=True)
# else:
#     print("未找到阿里云 API Key，请在 .env 文件中配置 ALIYUN_API_KEY")

# ——————————————————————————————————————————————————————————————————————————————————————
# 非常规调用qwen，不借助社区库，而是直接指定模型、key、访问链接
from langchain_openai import ChatOpenAI

aliyun_api_key = os.getenv("ALIYUN_API_KEY")
qwen_model = ChatOpenAI(
    api_key = aliyun_api_key,
    base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1",
    model = "qwen-flash",
    streaming = True,
)

question = "你好,我想知道石家庄未来两天的天气"
print(f"我的问题是：{question}")
for chunk in qwen_model.stream(question):
        print(chunk.content, end="", flush=True)
