"""
数据库初始化脚本
创建所有表并插入测试数据
"""
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
backend_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(backend_dir))

from uuid import uuid4
from app.core.database import engine, Base, SessionLocal
from app.models import (
    User, Course, CourseChapter, KnowledgePoint,
    QASession, QAMessage, Document, DocumentChunk
)
from app.models.user import UserRole
from app.models.document import SourceType

# 简单的密码哈希（仅用于演示）
def hash_password(password: str) -> str:
    """简单的密码哈希，仅用于测试数据"""
    try:
        import bcrypt
        # 截断到 72 字节以避免 bcrypt 限制
        password_bytes = password.encode('utf-8')[:72]
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password_bytes, salt).decode('utf-8')
    except Exception as e:
        print(f"密码哈希失败，使用明文: {e}")
        # 测试环境直接返回明文也可以
        return password

def init_database():
    """创建所有表"""
    print("创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("✓ 数据库表创建完成")

def seed_test_data():
    """插入测试数据"""
    db = SessionLocal()
    
    try:
        # 1. 创建测试用户（使用固定 ID 以匹配前端配置）
        print("\n创建测试用户...")
        user_id = "demo_user_001"  # 固定 ID
        test_user = User(
            id=user_id,
            name="测试学生",
            email="student@test.com",
            hashed_password=hash_password("password123"),
            role=UserRole.STUDENT
        )
        db.add(test_user)
        
        # 2. 创建测试课程（使用固定 ID）
        print("创建测试课程...")
        course_id = "c001"  # 固定 ID，匹配前端配置
        test_course = Course(
            id=course_id,
            name="数据结构与算法 (CS101)",
            description="计算机科学核心基础课程",
            teacher="张教授"
        )
        db.add(test_course)
        
        # 3. 创建章节（使用固定 ID）
        print("创建课程章节...")
        chapters_data = [
            {"id": "ch001", "title": "第1章 绪论", "order": 1},
            {"id": "ch002", "title": "第2章 线性表", "order": 2},
            {"id": "ch003", "title": "第3章 栈与队列", "order": 3},
            {"id": "ch004", "title": "第4章 树与二叉树", "order": 4},
            {"id": "ch005", "title": "第5章 图", "order": 5},
        ]
        
        chapter_ids = {}
        for ch_data in chapters_data:
            chapter = CourseChapter(
                id=ch_data["id"],  # 使用固定 ID
                course_id=course_id,
                title=ch_data["title"],
                order=ch_data["order"]
            )
            db.add(chapter)
            chapter_ids[ch_data["title"]] = ch_data["id"]
        
        # 4. 创建知识点
        print("创建知识点...")
        knowledge_points = [
            {
                "name": "二叉搜索树",
                "chapter": "第4章 树与二叉树",
                "description": "一种特殊的二叉树，左子树所有结点小于根结点，右子树所有结点大于根结点"
            },
            {
                "name": "AVL树",
                "chapter": "第4章 树与二叉树",
                "description": "自平衡的二叉搜索树，任意结点的两个子树高度差不超过1"
            },
            {
                "name": "顺序表",
                "chapter": "第2章 线性表",
                "description": "用一段连续的存储单元存储线性表的数据元素"
            }
        ]
        
        for kp_data in knowledge_points:
            kp = KnowledgePoint(
                id=str(uuid4()),
                course_id=course_id,
                chapter_id=chapter_ids.get(kp_data["chapter"]),
                name=kp_data["name"],
                description=kp_data["description"]
            )
            db.add(kp)
        
        # 5. 创建示例文档（用于 RAG）
        print("创建课程资料...")
        doc1_id = str(uuid4())
        doc1 = Document(
            id=doc1_id,
            course_id=course_id,
            chapter_id=chapter_ids["第4章 树与二叉树"],
            source_type=SourceType.TEXTBOOK,
            path_or_url="/materials/textbook_chapter4.pdf"
        )
        db.add(doc1)
        
        # 文档切片
        chunks = [
            "二叉搜索树（Binary Search Tree，BST）是一种特殊的二叉树。对于树中的任意结点，其左子树上所有结点的关键字均小于该结点的关键字，右子树上所有结点的关键字均大于该结点的关键字。",
            "二叉搜索树的查找操作：从根结点开始，若待查关键字等于当前结点关键字则查找成功；若小于当前结点则在左子树中继续查找；若大于当前结点则在右子树中继续查找。",
            "二叉搜索树的插入操作：若树为空，则新结点作为根结点；否则从根结点开始比较，小于当前结点则向左子树插入，大于当前结点则向右子树插入。"
        ]
        
        for idx, text in enumerate(chunks):
            chunk = DocumentChunk(
                id=str(uuid4()),
                document_id=doc1_id,
                chunk_index=idx,
                text=text,
                metadata_json={"page": idx + 1}
            )
            db.add(chunk)
        
        db.commit()
        print("\n✓ 测试数据创建完成")
        print(f"  - 用户: student@test.com (密码: password123)")
        print(f"  - 课程: 数据结构与算法 (CS101)")
        print(f"  - 章节: 5个")
        print(f"  - 知识点: 3个")
        
    except Exception as e:
        print(f"\n✗ 错误: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 50)
    print("知悟 - 数据库初始化")
    print("=" * 50)
    
    init_database()
    
    print("\n是否插入测试数据？(y/n): ", end="")
    if input().lower() == 'y':
        seed_test_data()
    
    print("\n" + "=" * 50)
    print("初始化完成！")
    print("=" * 50)
