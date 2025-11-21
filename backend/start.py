"""
后端启动脚本（Windows 友好版）
直接运行：python start.py
"""
import sys
import os

# 添加项目根目录到 Python 路径
backend_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, backend_dir)

if __name__ == "__main__":
    print("=" * 60)
    print("知悟后端服务启动中...")
    print("=" * 60)
    
    try:
        import uvicorn
        from app.main import app
        from app.core.config import settings
        
        print(f"\n✓ 配置加载成功")
        print(f"  - 演示模式: {settings.USE_DEMO_MODE}")
        print(f"  - 数据库: {settings.DATABASE_URL}")
        print(f"\n启动服务...")
        print(f"  - 地址: http://localhost:{settings.API_PORT}")
        print(f"  - API 文档: http://localhost:{settings.API_PORT}/docs")
        print(f"  - 健康检查: http://localhost:{settings.API_PORT}/health")
        print(f"\n按 Ctrl+C 停止服务\n")
        print("=" * 60)
        
        # 使用字符串形式的导入路径以支持 reload
        uvicorn.run(
            "app.main:app",
            host="127.0.0.1",  # Windows 下使用 127.0.0.1 更稳定
            port=settings.API_PORT,
            reload=False  # 生产环境关闭 reload
        )
    except ImportError as e:
        print(f"\n✗ 错误：依赖未安装")
        print(f"  {str(e)}")
        print(f"\n请先运行以下命令安装依赖：")
        print(f"  pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ 启动失败：{str(e)}")
        sys.exit(1)
