from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # 项目信息
    PROJECT_NAME: str = "知悟课程辅助答疑智能体"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    
    # 数据库
    DATABASE_URL: str = "sqlite:///./zhiwu.db"  # 默认使用 SQLite
    
    # LLM 配置
    OPENAI_API_KEY: str = "sk-demo-key"  # 演示模式下可以是占位符
    OPENAI_API_BASE: str = "https://api.openai.com/v1"
    OPENAI_MODEL: str = "gpt-4"
    USE_DEMO_MODE: bool = True  # 是否使用演示模式（无需真实 LLM API），默认为 True
    
    # 向量数据库（可选）
    QDRANT_HOST: Optional[str] = None
    QDRANT_PORT: Optional[int] = 6333
    
    # 服务配置
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    DEBUG: bool = True
    
    # 安全
    SECRET_KEY: str = "dev-secret-key-change-in-production"  # 生产环境必须修改
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
