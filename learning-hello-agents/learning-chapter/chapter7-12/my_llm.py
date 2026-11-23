# my_llm.py
# 支持多提供商： 继承HelloAgentsLLM 类 扩展功能

import os
from typing import Optional
from hello_agents import HelloAgentsLLM # pip install "hello-agents==1.0.1"


class MyLLM(HelloAgentsLLM):
    def __init__(
            self,
            model:Optional[str] = None,
            api_key:Optional[str] = None,
            base_url:Optional[str] = None,
            provider:Optional[str] = None,
            **kwargs
    ):
        # 检查provider是否为我们想处理的 
        if provider == "本地模型": # 只是示例
            print(f"正在使用自定义的 {provider} Provider")

            # 解析凭证
            api_key = api_key or os.getenv("LOCAL_LLM_API_KEY") #故意定义一个不同的key
            base_url = base_url or os.getenv("LLM_BASE_URL")

            # 验证凭证是否存在
            if not api_key:
                raise ValueError(f"{provider} API key not found. Please set API_KEY environment variable.")

            # 设置默认模型和其他参数
            model = model or os.getenv("LLM_MODEL_ID") or "Qwen/Qwen2.5-VL-72B-Instruct"

            # 本地模型走 OpenAI 兼容协议，交由父类初始化 adapter 并处理流式调用
            super().__init__(model=model, api_key=api_key, base_url=base_url, provider="openai", **kwargs)
            self.provider = provider


        else:
            # 如果不是 modelscope, 则完全使用父类的原始逻辑来处理
            super().__init__(model=model, api_key=api_key, base_url=base_url, provider=provider, **kwargs)

