# test_tool_chain.py 工具链测试
from fork_hello_agents.tools.chain import ToolChain, ToolChainManager
from my_calculator_tool import create_calculator_registry


def test_calc_chain():
    """两步计算链：上一步的输出通过 output_key 进入下一步的输入模板"""
    registry = create_calculator_registry()
    manager = ToolChainManager(registry)

    chain = ToolChain(name="calc_chain", description="先计算，再把结果乘以 2")

    # 步骤1：{input} 是 execute() 注入的初始输入
    chain.add_step("my_calculator", "{input}", output_key="first")
    # 步骤2：{first} 来自步骤1 以 output_key 写入 context 的结果
    chain.add_step("my_calculator", "({first}) * 2", output_key="doubled")

    manager.register_chain(chain)

    result = manager.execute_chain("calc_chain", "1 + 2")
    print(f"\n最终结果: {result}")  # 期望 6


if __name__ == "__main__":
    test_calc_chain()
