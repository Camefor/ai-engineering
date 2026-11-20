# my_main.py
# 使用自定义的 MyLLM 类
from dotenv import load_dotenv
from my_llm import MyLLM

load_dotenv()

# 实例化我们重写的客户端，并指定provider
provider="本地模型"
llm = MyLLM(provider=provider)

messages = [{"role":"user","content":"你好，请介绍一下你自己。"}]

response_stream = llm.think(messages)

print(f"{provider} Response")
for chunk in response_stream:
    # chunk在my_llm库中已经打印过一遍，这里只需要pass即可
    # print(chunk, end="", flush=True)
    pass