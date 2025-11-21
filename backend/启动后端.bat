@echo off
chcp 65001 >nul
echo ====================================
echo 知悟后端服务 - 一键启动
echo ====================================
echo.

cd /d "%~dp0"

echo [1/3] 检查依赖...
python -c "import uvicorn" 2>nul
if errorlevel 1 (
    echo ✗ 依赖未安装，正在安装...
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
    if errorlevel 1 (
        echo ✗ 依赖安装失败
        pause
        exit /b 1
    )
    echo ✓ 依赖安装完成
) else (
    echo ✓ 依赖已安装
)

echo.
echo [2/3] 检查数据库...
if not exist "zhiwu.db" (
    echo ⚠ 数据库不存在，正在初始化...
    echo y | python -m app.db.init_db
    if errorlevel 1 (
        echo ✗ 数据库初始化失败
        pause
        exit /b 1
    )
    echo ✓ 数据库初始化完成
) else (
    echo ✓ 数据库已存在
)

echo.
echo [3/3] 启动服务...
echo ✓ 后端将在 http://localhost:8000 运行
echo ✓ API 文档: http://localhost:8000/docs
echo.
echo 按 Ctrl+C 停止服务
echo ====================================
echo.

python start.py

pause
