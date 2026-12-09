# my_main.py
# 使用自定义的 MyLLM 类
from dotenv import load_dotenv
from my_llm import MyLLM

load_dotenv()

# 实例化我们重写的客户端，并指定provider
provider="自定义提供商"
llm = MyLLM(provider=provider)

messages = [{"role":"user","content":"你好，请介绍一下你自己。"}]

response_stream = llm.think(messages)

print(f"{provider} Response")
for chunk in response_stream:
    print(chunk, end="", flush=True)