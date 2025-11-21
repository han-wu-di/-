@echo off
chcp 65001 >nul
echo ====================================
echo 知悟前端服务 - 一键启动
echo ====================================
echo.

cd /d "%~dp0"

echo [1/2] 检查依赖...
if not exist "node_modules" (
    echo ⚠ 依赖未安装，正在安装...
    echo 使用国内镜像加速...
    call npm config set registry https://registry.npmmirror.com
    call npm install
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
echo [2/2] 启动开发服务器...
echo ✓ 前端将在 http://localhost:5173 运行
echo ✓ 请确保后端已在 http://localhost:8000 运行
echo.
echo 按 Ctrl+C 停止服务
echo ====================================
echo.

call npm run dev

pause
