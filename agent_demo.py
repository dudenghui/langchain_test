# 1.导入相关库
from langchain.agents import create_agent
from langchain_deepseek import ChatDeepSeek
# from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_tavily import TavilySearch
from dotenv import load_dotenv
import os

load_dotenv(override=True)

web_search = TavilySearch(max_results=2)
# model = ChatDeepSeek(model="deepseek-chat")

from langchain_openai import ChatOpenAI
from pydantic import SecretStr
aliyun_api_key = os.getenv("ALIYUN_API_KEY")
if not aliyun_api_key:
    raise ValueError("ALIYUN_API_KEY environment variable is not set. Please set it in your .env file.")
model = ChatOpenAI(
    api_key=SecretStr(aliyun_api_key),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    model="qwen-flash",
    streaming=True,
)
# search_result = web_search.invoke("请问截至目前，2025年诺贝尔奖颁发了几个？")
# print(search_result)

# 3.创建Agent
agent = create_agent(
    model=model,
    tools=[web_search],
    system_prompt="你是一名多才多艺的智能助手，可以调用工具帮助用户解决问题。"
)

# 4.运行Agent获得结果
result = agent.invoke(
    {"messages": [{"role": "user", "content": "请帮我查询明天石家庄天气"}]}
)

print(result['messages'][-1].content)
print(result)