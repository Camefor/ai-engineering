"""核心框架模块"""

from .agent import Agent
from .llm import HelloAgentsLLM
from .message import Message
from .config import Config
from .exceptions import HelloAgentsException

__all__ = [
    "Agent",
    "HelloAgentsLLM", 
    "Message",
    "Config",
    "HelloAgentsException"
]




# __init__.py 是 Python 中用来将普通文件夹标记为“Python 包（Package）”的特殊文件，同时它也是这个包在被导入（import）时的初始化入口。
# 可以把它类比为 C# 中的 .csproj 文件 + 命名空间（Namespace）的入口导出配置（虽然机制不完全相同，但它在组织代码结构上的角色高度一致）。
# 作用：
# 身份标识：声明这是一个“可导入的包”
# 简化导入路径（外观模式 / 统一导出）—— 框架中最常用的功能

