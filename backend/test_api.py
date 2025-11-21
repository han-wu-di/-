"""
快速 API 测试脚本
用于测试后端接口是否正常工作
"""
import asyncio
import httpx
import json

API_BASE = "http://localhost:8000/api"

async def test_ask_question():
    """测试问答接口"""
    print("=" * 50)
    print("测试问答接口 POST /api/qa/ask")
    print("=" * 50)
    
    payload = {
        "user_id": "test_user_001",
        "course_id": "c001",
        "chapter_id": "ch003",
        "question_text": "请问什么是二叉搜索树？它有什么特点？"
    }
    
    print(f"\n请求数据:")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.post(
                f"{API_BASE}/qa/ask",
                json=payload
            )
            
            print(f"\n响应状态: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print("\n✓ 请求成功！")
                print(f"\nSession ID: {result['session_id']}")
                print(f"\n回答:\n{result['answer_markdown'][:200]}...")
                print(f"\n知识点数量: {len(result['knowledge_points'])}")
                if result['knowledge_points']:
                    print(f"  - {result['knowledge_points'][0]['name']}")
                print(f"\n建议追问: {len(result['suggested_follow_up_questions'])}个")
            else:
                print(f"\n✗ 请求失败: {response.text}")
                
        except Exception as e:
            print(f"\n✗ 错误: {e}")

async def test_health():
    """测试健康检查接口"""
    print("\n" + "=" * 50)
    print("测试健康检查 GET /health")
    print("=" * 50)
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get("http://localhost:8000/health")
            print(f"\n状态: {response.status_code}")
            print(f"响应: {response.json()}")
        except Exception as e:
            print(f"\n✗ 连接失败: {e}")
            print("请确保后端服务正在运行 (uvicorn app.main:app --reload)")

async def main():
    await test_health()
    
    print("\n是否测试问答接口？(需要配置 LLM API) (y/n): ", end="")
    if input().lower() == 'y':
        await test_ask_question()
    
    print("\n" + "=" * 50)
    print("测试完成")
    print("=" * 50)

if __name__ == "__main__":
    asyncio.run(main())
