from sqlalchemy import Column, String, Text, Integer, ForeignKey, DateTime, JSON, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

class SourceType(str, enum.Enum):
    TEXTBOOK = "textbook"
    PPT = "ppt"
    EXERCISE = "exercise"
    SOLUTION = "solution"

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(String(36), primary_key=True, index=True)
    course_id = Column(String(36), ForeignKey("courses.id"), nullable=False)
    chapter_id = Column(String(36), ForeignKey("course_chapters.id"))
    source_type = Column(Enum(SourceType), nullable=False)
    path_or_url = Column(String(512))
    metadata_json = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    chunks = relationship("DocumentChunk", back_populates="document")

class DocumentChunk(Base):
    __tablename__ = "document_chunks"
    
    id = Column(String(36), primary_key=True, index=True)
    document_id = Column(String(36), ForeignKey("documents.id"), nullable=False)
    chunk_index = Column(Integer, nullable=False)
    text = Column(Text, nullable=False)
    # embedding_vector 的类型取决于数据库（PostgreSQL 可用 vector 类型）
    # 这里用 JSON 存储，实际使用时可用 pgvector
    embedding_vector = Column(JSON)
    metadata_json = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    document = relationship("Document", back_populates="chunks")
