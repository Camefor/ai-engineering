"""
配置管理
config.py:
提供了一个中心化的配置管理方案，使框架的行为易于调整和扩展。
Config 类的职责是将代码中硬编码配置参数集中起来，并支持从环境变量中读取。
"""

import os
from typing import Optional, Dict, Any
from pydantic import BaseModel

class Config(BaseModel):
    """HelloAgents配置类"""
    
    # LLM配置
    default_model: str = "gpt-3.5-turbo"
    default_provider: str = "openai"
    temperature: float = 0.7
    max_tokens: Optional[int] = None
    
    # 系统配置
    debug: bool = False
    log_level: str = "INFO"
    
    # 其他配置
    max_history_length: int = 100
    
    @classmethod
    def from_env(cls) -> "Config": #-> "Config"：返回值类型注解。因为此时 Config 类的定义体还没执行完，直接写 -> Config 会报未定义错误，所以用双引号包裹成字符串 "Config"（称为前向引用 Forward Reference）。
        """从环境变量创建配置"""
        # return cls(...)：等价于 return Config(...)，调用类自身的构造函数返回一个新的配置实例。
        return cls(
            debug=os.getenv("DEBUG", "false").lower() == "true",
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            temperature=float(os.getenv("TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("MAX_TOKENS")) if os.getenv("MAX_TOKENS") else None,
        )
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return self.dict()

