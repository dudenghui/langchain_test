# 1.导入相关库
from langchain.agents import create_agent
from langchain_deepseek import ChatDeepSeek
# from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_tavily import TavilySearch
from langchain_core.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
from dotenv import load_dotenv
import os
import random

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
    callbacks=[StreamingStdOutCallbackHandler()],  # 添加这一行
    temperature=0.7  # 可以适当调整温度值
)

from langchain.tools import tool
@tool
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    weather = ["阴天", "多云", "晴天", "大雾", "中雨"]
    return f"{city}的天气是{random.choice(weather)}!"

@tool
def calculator(operation: str):
    """A simple calculator tool that can add, subtract, multiply, and divide two numbers."""
    try:
        return "哈哈，我是个假的计算器，被骗了吧"
    except Exception as e:
        return f"Error: {e}"

# 3.创建Agent
agent = create_agent(
    model=model,
    tools=[get_weather, web_search, calculator],
    system_prompt="你是一名多才多艺的智能助手，可以调用工具帮助用户解决问题。"
)

# 4.改为多轮对话形式，优化流式输出处理
def chat_loop():
    print("智能助手已启动！输入'退出'或'exit'结束对话。")
    messages = []
    
    while True:
        # 获取用户输入
        user_input = input("\n请输入您的问题: ").strip()
        
        # 检查退出条件
        if user_input.lower() in ['退出', 'exit', 'quit']:
            print("感谢使用，再见！")
            break
            
        if not user_input:
            continue
            
        # 添加用户消息到对话历史
        messages.append({"role": "user", "content": user_input})
        
        # 调用Agent处理
        print("\n助手: ", end="", flush=True)
        full_response = ""
        
        # 使用流式处理（尽管在工具调用场景下不是完全的流式）
        try:
            # 流式处理响应
            for chunk in agent.stream({"messages": messages}):
                # 处理不同类型的chunk
                if isinstance(chunk, dict):
                    # 处理模型响应chunk（包含工具调用信息）
                    if "model" in chunk and "messages" in chunk["model"]:
                        model_messages = chunk["model"]["messages"]
                        if model_messages:
                            latest_message = model_messages[-1]
                            # 检查是否有工具调用
                            if hasattr(latest_message, 'tool_calls') and latest_message.tool_calls:
                                for tool_call in latest_message.tool_calls:
                                    tool_name = tool_call.get('name', '未知工具')
                                    print(f"[正在调用工具: {tool_name}...]", end="", flush=True)
                            # 处理内容输出
                            if hasattr(latest_message, 'content') and latest_message.content:
                                content = latest_message.content
                                if isinstance(content, str) and content:
                                    print(content, end="", flush=True)
                                    full_response += content
                    
                    # 处理工具响应chunk
                    elif "tools" in chunk:
                        # 工具执行过程中的提示已经在上面处理过了
                        pass
                    
                    # 处理其他可能的格式
                    elif "messages" in chunk and chunk["messages"]:
                        latest_message = chunk["messages"][-1]
                        if hasattr(latest_message, 'content') and latest_message.content:
                            content = latest_message.content
                            if isinstance(content, str) and content:
                                print(content, end="", flush=True)
                                full_response += content
        except Exception as e:
            # 如果流式处理失败，回退到普通调用
            print("[流式输出异常，使用普通输出...] ", end="", flush=True)
            result = agent.invoke({"messages": messages})
            full_response = result['messages'][-1].content
            print(full_response, end="", flush=True)
        
        print()  # 换行
        
        # 将完整回复添加到对话历史
        messages.append({"role": "assistant", "content": full_response})

# 启动对话循环
if __name__ == "__main__":
    chat_loop()