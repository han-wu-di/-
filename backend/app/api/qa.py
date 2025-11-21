from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import uuid4
from datetime import datetime

from app.core.database import get_db
from app.core.config import settings
from app.schemas.qa import QARequest, QAResponse
from app.services.llm.client import llm_client
from app.services.llm.mock_client import get_mock_response
from app.services.rag.retriever import rag_retriever
from app.models.qa import QASession, QAMessage, SenderType
from app.models.course import Course, CourseChapter

router = APIRouter()

@router.post("/ask", response_model=QAResponse)
async def ask_question(
    request: QARequest,
    db: Session = Depends(get_db)
):
    """
    主问答接口
    严格按照 README 第 5.1 节流程实现
    """
    # 1. 获取课程和章节信息
    course = db.query(Course).filter(Course.id == request.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="课程不存在")
    
    chapter_name = "全部章节"
    if request.chapter_id:
        chapter = db.query(CourseChapter).filter(
            CourseChapter.id == request.chapter_id
        ).first()
        if chapter:
            chapter_name = chapter.title
    
    # 2. 创建或获取会话
    session_id = request.session_id or str(uuid4())
    session = db.query(QASession).filter(QASession.id == session_id).first()
    
    if not session:
        session = QASession(
            id=session_id,
            user_id=request.user_id,
            course_id=request.course_id,
            chapter_id=request.chapter_id,
            title=request.question_text[:50]  # 用问题前50字作为标题
        )
        db.add(session)
        db.commit()
    
    # 3. 保存用户问题
    user_message = QAMessage(
        id=str(uuid4()),
        session_id=session_id,
        sender_type=SenderType.USER,
        content=request.question_text
    )
    db.add(user_message)
    db.commit()
    
    # 4. RAG 检索相关资料
    try:
        retrieved_docs = await rag_retriever.retrieve(
            query=request.question_text,
            course_id=request.course_id,
            chapter_id=request.chapter_id,
            top_k=3
        )
        retrieved_context = "\n\n---\n\n".join(retrieved_docs) if retrieved_docs else ""
    except Exception as e:
        print(f"RAG 检索失败: {e}")
        retrieved_context = ""
    
    # 5. 获取历史对话摘要（简化版：取最近3条）
    recent_messages = db.query(QAMessage).filter(
        QAMessage.session_id == session_id
    ).order_by(QAMessage.created_at.desc()).limit(4).all()  # 包含刚才的用户消息
    
    history_summary = ""
    if len(recent_messages) > 1:
        history_texts = []
        for msg in reversed(recent_messages[1:]):  # 排除刚才的消息
            role = "学生" if msg.sender_type == SenderType.USER else "助手"
            history_texts.append(f"{role}: {msg.content[:100]}")
        history_summary = "\n".join(history_texts)
    
    # 6. 调用 LLM
    try:
        if settings.USE_DEMO_MODE:
            # 演示模式：使用 mock 数据
            print("⚠️  演示模式：使用 Mock LLM 响应（未调用真实 API）")
            llm_response = get_mock_response(
                question=request.question_text,
                course_name=course.name
            )
        else:
            # 生产模式：调用真实 LLM API
            llm_response = await llm_client.call_qa_model(
                course_name=course.name,
                chapter_name=chapter_name,
                question_text=request.question_text,
                history_summary=history_summary,
                retrieved_context=retrieved_context
            )
    except Exception as e:
        # 如果真实 API 失败，自动降级到演示模式
        print(f"⚠️  LLM 调用失败，自动降级到演示模式: {str(e)}")
        llm_response = get_mock_response(
            question=request.question_text,
            course_name=course.name
        )
    
    # 7. 保存助手回复
    assistant_message = QAMessage(
        id=str(uuid4()),
        session_id=session_id,
        sender_type=SenderType.ASSISTANT,
        content=llm_response.answer,
        raw_model_response_json=llm_response.dict()
    )
    db.add(assistant_message)
    db.commit()
    
    # 8. 返回响应
    return QAResponse(
        session_id=session_id,
        answer_markdown=llm_response.answer,
        knowledge_points=llm_response.knowledge_points,
        suggested_follow_up_questions=llm_response.suggested_follow_up_questions,
        need_image=llm_response.need_image,
        image_description=llm_response.image_description
    )


@router.get("/sessions/{session_id}")
async def get_session_history(
    session_id: str,
    db: Session = Depends(get_db)
):
    """
    获取会话历史记录
    """
    session = db.query(QASession).filter(QASession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="会话不存在")
    
    messages = db.query(QAMessage).filter(
        QAMessage.session_id == session_id
    ).order_by(QAMessage.created_at).all()
    
    return {
        "session_id": session_id,
        "title": session.title,
        "messages": [
            {
                "id": msg.id,
                "role": msg.sender_type.value,
                "content": msg.content,
                "timestamp": msg.created_at.isoformat(),
                "extra_data": msg.raw_model_response_json
            }
            for msg in messages
        ]
    }
