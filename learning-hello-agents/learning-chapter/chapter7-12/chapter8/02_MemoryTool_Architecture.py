#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
代码示例 02: MemoryTool架构设计
展示MemoryTool和MemoryManager的分层架构
"""
from dotenv import load_dotenv
load_dotenv()
from typing import List, Optional, Dict, Any
from datetime import datetime
import sys
from pathlib import Path


# 向上查找 fork_hello_agents 所在目录（chapter7-12），让脚本放在任意子目录下都能直接 F5 运行
for _parent in Path(__file__).resolve().parents:
    if (_parent / "fork_hello_agents").is_dir():
        sys.path.insert(0, str(_parent))
        break

from fork_hello_agents.tools import MemoryTool
from fork_hello_agents.memory import MemoryConfig

class MemoryToolArchitectureDemo:
    """MemoryTool架构演示类"""

    def __init__(self):
        self.memory_config = MemoryConfig()
        self.memory_types =  ["working"] #, "episodic", "semantic", "perceptual"

    def demonstrate_memory_tool_init(self):
        """演示MemoryTool初始化过程"""
        print("🏗️ MemoryTool架构设计演示")
        print("=" * 50)

        print("📋 MemoryTool初始化过程:")
        print("1. 创建MemoryConfig配置对象")
        print("2. 指定启用的记忆类型")
        print("3. 初始化MemoryManager管理器")
        print("4. 根据配置启用不同记忆模块")

        # 演示MemoryTool的初始化
        memory_tool = MemoryTool(
            user_id="architecture_demo_user",
            memory_config=self.memory_config,
            memory_types=self.memory_types
        )

        print(f"\n✅ MemoryTool初始化完成")
        print(f"👤 用户ID: {memory_tool.memory_manager.user_id}")
        print(f"🧠 启用的记忆类型: {memory_tool.memory_types}")
        print(f"⚙️ 配置对象: {type(memory_tool.memory_config).__name__}")
        
        return memory_tool

    def demonstrate_memory_manager_architecture(self, memory_tool):
        """演示MemoryManager的组合模式架构"""
        print("\n🔧 MemoryManager架构设计")
        print("-" * 40)
        
        print("MemoryManager采用组合模式设计:")
        print("- 统一的记忆操作接口")
        print("- 独立的记忆类型组件")
        print("- 灵活的配置和扩展能力")

        # 获取MemoryManager实例
        memory_manager = memory_tool.memory_manager

        print(f"\n📊 MemoryManager状态:")
        print(f"用户ID: {memory_manager.user_id}")
        print(f"配置类型: {type(memory_manager.config).__name__}")
        print(f"记忆类型数量: {len(memory_manager.memory_types)}")
        
        # 显示各记忆类型的状态
        print(f"\n🧠 记忆类型组件:")
        for memory_type, memory_instance in memory_manager.memory_types.items():
            print(f"  • {memory_type}: {type(memory_instance).__name__}")


def main():
    """主函数"""
    print("🏗️ MemoryTool架构设计完整演示")
    print("展示记忆系统的分层架构和设计模式")
    print("=" * 60)

    try:
        demo = MemoryToolArchitectureDemo()
        
        # 1. MemoryTool初始化演示
        memory_tool = demo.demonstrate_memory_tool_init()
        
        # 2. MemoryManager架构演示
        demo.demonstrate_memory_manager_architecture(memory_tool)

    except Exception as e:
        print(f"\n❌ 演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()