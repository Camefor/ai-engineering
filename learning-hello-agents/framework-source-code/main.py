"""framework-source-code 本地运行入口。

用法：
    python main.py                 # 用默认问题跑一次基础对话
    python main.py "你的问题"       # 用指定问题跑一次基础对话

说明：
    - 将本目录（framework-source-code）作为 hello_agents 包加载，直接运行本地源码，
      不依赖 site-packages 中已安装的 hello_agents。
    - 环境变量从同目录的 .env 读取（LLM_API_KEY / LLM_BASE_URL / LLM_MODEL_ID）。
"""

# import importlib.util
# import os
# import sys
# from pathlib import Path

# from dotenv import load_dotenv

# ROOT = Path(__file__).resolve().parent


# def _configure_console_encoding() -> None:
#     """强制控制台使用 UTF-8，避免 Windows GBK 控制台打印 emoji 报错。"""
#     for stream in (sys.stdout, sys.stderr):
#         reconfigure = getattr(stream, "reconfigure", None)
#         if reconfigure:
#             try:
#                 reconfigure(encoding="utf-8")
#             except Exception:
#                 pass


# def _load_local_package() -> None:
#     """把本目录注册为 hello_agents 包，屏蔽 site-packages 里的同名包。"""
#     spec = importlib.util.spec_from_file_location(
#         "hello_agents",
#         ROOT / "__init__.py",
#         submodule_search_locations=[str(ROOT)],
#     )
#     if spec is None or spec.loader is None:
#         raise RuntimeError(f"无法加载本地源码包: {ROOT}")

#     module = importlib.util.module_from_spec(spec)
#     sys.modules["hello_agents"] = module
#     spec.loader.exec_module(module)


# def main() -> None:
#     _configure_console_encoding()
#     load_dotenv(ROOT / ".env")

#     _load_local_package()
#     import hello_agents
#     from hello_agents import HelloAgentsLLM, SimpleAgent

#     print(f"已加载本地源码: {hello_agents.__file__} (v{hello_agents.__version__})")

#     # provider="custom" 直接读取 .env 中的 LLM_API_KEY / LLM_BASE_URL / LLM_MODEL_ID
#     # 网关不接受 max_tokens=None，这里显式传正整数
#     llm = HelloAgentsLLM(
#         provider="custom",
#         max_tokens=int(os.getenv("LLM_MAX_TOKENS", "1024")),
#     )
#     print(f"LLM 模型: {llm.model}")

#     prompt = " ".join(sys.argv[1:]).strip() or "你好，请用一句话介绍你自己。"
#     agent = SimpleAgent(
#         name="源码助手",
#         llm=llm,
#         system_prompt="你是一个友好的AI助手，请用简洁明了的方式回答问题。",
#     )
#     print(f"用户: {prompt}")
#     response = agent.run(prompt)
#     print(f"助手: {response}")


# if __name__ == "__main__":
#     main()


# ===== 本地运行引导：把当前目录作为 hello_agents 包加载 =====
import importlib.util
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent

# 控制台强制 UTF-8，避免 Windows GBK 控制台打印 emoji 报错
for _stream in (sys.stdin, sys.stdout, sys.stderr):
    _reconfigure = getattr(_stream, "reconfigure", None)
    if _reconfigure:
        try:
            _reconfigure(encoding="utf-8")
        except Exception:
            pass

# 让 ./knowledge_base、./memory_data 等相对路径固定落在本目录
os.chdir(ROOT)
load_dotenv(ROOT / ".env")

# 注册本地源码包，屏蔽 site-packages 中已安装的 hello_agents
_spec = importlib.util.spec_from_file_location(
    "hello_agents",
    ROOT / "__init__.py",
    submodule_search_locations=[str(ROOT)],
)
_pkg = importlib.util.module_from_spec(_spec)
sys.modules["hello_agents"] = _pkg
_spec.loader.exec_module(_pkg)
# ===== 本地运行引导结束 =====


# # 配置好同级文件夹下.env中的大模型API
# from hello_agents import SimpleAgent, HelloAgentsLLM, ToolRegistry
# from hello_agents.tools import MemoryTool, RAGTool

# # 创建LLM实例
# llm = HelloAgentsLLM(provider="custom")
# # 网关不接受 max_tokens=None，从 .env 的 LLM_MAX_TOKENS 补齐
# llm.max_tokens = int(os.getenv("LLM_MAX_TOKENS", "1024"))

# # 创建工具注册表
# tool_registry = ToolRegistry()

# # 添加记忆工具
# memory_tool = MemoryTool(user_id="user123")
# tool_registry.register_tool(memory_tool)

# # 添加RAG工具
# rag_tool = RAGTool(knowledge_base_path="./knowledge_base")
# # RAGTool 内部自建的 LLM 同样需要显式 max_tokens
# if getattr(rag_tool, "llm", None) is not None:
#     rag_tool.llm.max_tokens = int(os.getenv("LLM_MAX_TOKENS", "1024"))
# tool_registry.register_tool(rag_tool)

# # 创建Agent并配置工具
# agent = SimpleAgent(
#     name="智能助手",
#     llm=llm,
#     system_prompt="你是一个有记忆和知识检索能力的AI助手",
#     tool_registry=tool_registry
# )

# # 开始连续对话（输入 exit / quit / 退出 结束）
# print("开始对话（输入 exit / quit / 退出 结束）")
# while True:
#     try:
#         user_input = input("\n你: ").strip()
#     except (EOFError, KeyboardInterrupt):
#         print("\n再见！")
#         break
#     if not user_input:
#         continue
#     if user_input.lower() in {"exit", "quit", "退出"}:
#         print("再见！")
#         break
#     response = agent.run(user_input)
#     print(f"助手: {response}")





from hello_agents import SimpleAgent, HelloAgentsLLM, ToolRegistry
from hello_agents.tools import MemoryTool, RAGTool

# 创建LLM实例
llm = HelloAgentsLLM(provider="custom")
# 网关不接受 max_tokens=None，从 .env 的 LLM_MAX_TOKENS 补齐
llm.max_tokens = int(os.getenv("LLM_MAX_TOKENS", "1024"))

# 创建记忆工具
memory_tool = MemoryTool(user_id="user123")
tool_registry = ToolRegistry()
tool_registry.register_tool(memory_tool)

# 创建具有记忆能力的Agent
agent = SimpleAgent(name="记忆助手", llm=llm, tool_registry=tool_registry)
 
# 体验记忆功能
print("=== 添加多个记忆 ===")

# 添加第一个记忆
result1 = memory_tool.run({"action": "add", "content": "用户张三是一名Python开发者，专注于机器学习和数据分析", "memory_type": "semantic", "importance": 0.8})
print(f"记忆1: {result1}")

# 添加第二个记忆
result2 = memory_tool.run({"action": "add", "content": "李四是前端工程师，擅长React和Vue.js开发", "memory_type": "semantic", "importance": 0.7})
print(f"记忆2: {result2}")

# 添加第三个记忆
result3 = memory_tool.run({"action": "add", "content": "王五是产品经理，负责用户体验设计和需求分析", "memory_type": "semantic", "importance": 0.6})
print(f"记忆3: {result3}")

print("\n=== 搜索特定记忆 ===")
# 搜索前端相关的记忆
print("🔍 搜索 '前端工程师':")
result = memory_tool.run({"action": "search", "query": "前端工程师", "limit": 3})
print(result)

print("\n=== 记忆摘要 ===")
result = memory_tool.run({"action": "summary"})
print(result)
