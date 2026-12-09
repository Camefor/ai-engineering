# my_calculator_tool.py 自定义工具开发

import ast
import operator
import math
from fork_hello_agents import ToolRegistry

def my_calculate(expression: str) -> str:
    """简单的数学计算函数"""
    if not expression.strip():
        return "计算表达式不能为空"

    print(f"🧮 计算器工具收到表达式: {expression}")

    # 定义支持的/允许的操作符
    operators = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
    }

    # 定义支持的数学基本函数
    functions = {
        'sqrt': math.sqrt,
        'pi': math.pi
    }

    try:
        # 安全设计的核心：不用 eval()（它会执行任意 Python 代码），而是先解析成
        # AST，再按节点类型白名单求值——只放行数字常量、四则运算和白名单函数
        node = ast.parse(expression, mode='eval')
        result = _eval_node(node.body, operators, functions)
        return str(result)
    except:
        return "计算失败, 请检查表达式格式"

    
def _eval_node(node, operators, functions):
    """
    简化的表达式求值
    把用户输入的数学表达式解析成 AST（抽象语法树）
    然后递归遍历这棵树，计算最终结果。
    """
    if isinstance(node, ast.Constant): #判断是不是常量节点
        return node.value
    elif isinstance(node, ast.BinOp): # 断是不是二元运算节点
        left = _eval_node(node.left, operators, functions)
        right = _eval_node(node.right, operators, functions)
        # 白名单查表：未支持的运算符（如 2**3 的 Pow）在这里得到 None，
        # 下一行调用 None 会抛 TypeError，最终被 my_calculate 的兜底捕获
        op = operators.get(type(node.op))
        return op(left, right)
    elif isinstance(node, ast.Call):
        # node.func.id 假设调用的是裸函数名（如 sqrt(16)）；math.sqrt(16) 解析出的
        # func 是 Attribute 节点、没有 .id 属性，会抛异常落到外层兜底
        func_name = node.func.id
        if func_name in functions:
            args = [_eval_node(arg, operators, functions) for arg in node.args]
            return functions[func_name](*args)  
    elif isinstance(node, ast.Name):
        if node.id in functions:
            return functions[node.id]

    # 所有分支都不匹配时函数会隐式返回 None：一元负号（-5）、未知函数（abs(-3)）
    # 都会走到这里，外层 str(result) 最终返回字符串 "None"


def create_calculator_registry():
    """创建包含计算器的工具注册表"""
    registry = ToolRegistry()

    # 注册计算器函数
    registry.register_function(
        name="my_calculator",
        func=my_calculate,
        description="简单的数学计算工具，支持基本运算(+,-,*,/)和sqrt函数"
    )

    return registry


        
