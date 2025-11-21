from sqlalchemy import Column, String, Text, ForeignKey, DateTime, Enum, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

class SenderType(str, enum.Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

class QASession(Base):
    __tablename__ = "qa_sessions"
    
    id = Column(String(36), primary_key=True, index=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    course_id = Column(String(36), ForeignKey("courses.id"), nullable=False)
    chapter_id = Column(String(36), ForeignKey("course_chapters.id"))
    title = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    messages = relationship("QAMessage", back_populates="session", order_by="QAMessage.created_at")

class QAMessage(Base):
    __tablename__ = "qa_messages"
    
    id = Column(String(36), primary_key=True, index=True)
    session_id = Column(String(36), ForeignKey("qa_sessions.id"), nullable=False)
    sender_type = Column(Enum(SenderType), nullable=False)
    content = Column(Text, nullable=False)
    raw_model_response_json = Column(JSON)  # 存储完整的 LLM 响应
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    session = relationship("QASession", back_populates="messages")
