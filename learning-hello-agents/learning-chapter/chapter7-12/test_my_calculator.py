# test_my_calculator.py
from dotenv import load_dotenv
from my_calculator_tool import create_calculator_registry

# 加载环境变量
load_dotenv()

def test_calculator_tool():
    """测试自定义计算器工具"""

    # 创建包含计算器的注册表
    registry = create_calculator_registry()

    print("🧪 测试自定义计算器工具\n")

    # 简单测试用例
    test_cases = [
        "2 + 3",           # 基本加法
        "10 - 4",          # 基本减法
        "5 * 6",           # 基本乘法
        "15 / 3",          # 基本除法
        "sqrt(16)",        # 平方根
    ]

    for i, expression in enumerate(test_cases, 1):
        print(f"测试 {i}: {expression}")
        result = registry.execute_tool("my_calculator", expression)
        print(f"结果: {result}\n")

def test_with_simple_agent():
    """测试与MySimpleAgent的集成：由LLM自行判断并调用计算器工具"""
    from my_llm import MyLLM
    from my_simple_agent import MySimpleAgent

    # 使用自定义提供商走本地网关（与 test_simple_agent.py 一致），避免凭证错配
    llm = MyLLM(provider="custom")

    # 创建包含计算器的注册表
    registry = create_calculator_registry()

    print("🤖 与MySimpleAgent集成测试:")

    # 关键：注册表交给Agent，工具描述会注入系统提示词，
    # 是否调用、何时调用由LLM自己决定，这里不再手动执行工具
    agent = MySimpleAgent(
        name="计算助手",
        llm=llm,
        system_prompt="你是一个严谨的数学助手。遇到计算类问题时必须调用 my_calculator 工具，不要心算。",
        tool_registry=registry
    )

    user_question = "请帮我计算  1 + 2 * 3"
    print(f"用户问题: {user_question}")

    print("\n🎯 Agent的回答:")
    response = agent.run(user_question)
    print(response)
    print("\n")

if __name__ == "__main__":
    test_calculator_tool()
    test_with_simple_agent()