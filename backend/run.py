"""
极简启动脚本 - 用于调试
直接运行：python run.py
"""
import sys
import os

# 添加当前目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("=" * 60)
print("正在启动后端服务...")
print("=" * 60)

try:
    # 测试导入
    print("\n[1/4] 测试模块导入...")
    from app.core.config import settings
    print(f"  ✓ 配置模块加载成功")
    print(f"  - 演示模式: {settings.USE_DEMO_MODE}")
    print(f"  - 数据库: {settings.DATABASE_URL}")
    
    print("\n[2/4] 测试数据库连接...")
    from app.core.database import engine
    print(f"  ✓ 数据库引擎创建成功")
    
    print("\n[3/4] 加载应用...")
    from app.main import app
    print(f"  ✓ FastAPI 应用加载成功")
    
    print("\n[4/4] 启动服务...")
    print(f"  - 访问地址: http://localhost:{settings.API_PORT}")
    print(f"  - API 文档: http://localhost:{settings.API_PORT}/docs")
    print(f"  - 健康检查: http://localhost:{settings.API_PORT}/health")
    print(f"\n按 Ctrl+C 停止服务")
    print("=" * 60)
    print()
    
    import uvicorn
    uvicorn.run(
        app,
        host="127.0.0.1",  # 只监听本地
        port=settings.API_PORT,
        log_level="info"
    )
    
except ImportError as e:
    print(f"\n✗ 导入错误: {e}")
    print(f"\n可能的原因：")
    print(f"  1. 依赖未安装 - 运行: pip install -r requirements.txt")
    print(f"  2. Python 路径问题")
    input("\n按回车键退出...")
    sys.exit(1)
    
except Exception as e:
    print(f"\n✗ 启动失败: {e}")
    import traceback
    traceback.print_exc()
    input("\n按回车键退出...")
    sys.exit(1)
