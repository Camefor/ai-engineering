# test_simple_agent.py
from dotenv import load_dotenv
from fork_hello_agents import HelloAgentsLLM, ToolRegistry
from my_llm import MyLLM
from my_simple_agent import MySimpleAgent

# 加载环境变量
load_dotenv()

# 创建LLM实例
# 用 MyLLM 的"本地模型"配置：无参 HelloAgentsLLM() 会把 DASHSCOPE_API_KEY
# 和通用 LLM_BASE_URL（内网网关）错配，导致 401
llm = MyLLM(provider="custom")

# 测试1：基础对话Agent（无工具）
print("===测试1：基础对话 ===")
basic_agent = MySimpleAgent(
    name = "基础助手",
    llm = llm,
    system_prompt="你是一个友好的AI助手，请用简洁明了的方式回答问题。"
)

# response1 = basic_agent.run("你好，请介绍一下自己")
# print(f"基础对话响应: {response1}\n")


# 第一次对话
response1 = basic_agent.run("我叫张三，正在学习Python，目前掌握了基础语法")
print(response1)  # "很好！Python基础语法是编程的重要基础..."
 
# 第二次对话（新的会话，例如重启程序后重新创建Agent）
agent = MySimpleAgent(name="学习助手", llm=llm)
response2 = agent.run("你还记得我的学习进度吗？")
print(response2)  # "抱歉，我不知道您的学习进度..."