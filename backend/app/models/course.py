from sqlalchemy import Column, String, Text, Integer, ForeignKey, DateTime, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(String(36), primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    teacher = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    chapters = relationship("CourseChapter", back_populates="course")
    knowledge_points = relationship("KnowledgePoint", back_populates="course")

class CourseChapter(Base):
    __tablename__ = "course_chapters"
    
    id = Column(String(36), primary_key=True, index=True)
    course_id = Column(String(36), ForeignKey("courses.id"), nullable=False)
    title = Column(String(255), nullable=False)
    order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    course = relationship("Course", back_populates="chapters")
    knowledge_points = relationship("KnowledgePoint", back_populates="chapter")

class KnowledgePoint(Base):
    __tablename__ = "knowledge_points"
    
    id = Column(String(36), primary_key=True, index=True)
    course_id = Column(String(36), ForeignKey("courses.id"), nullable=False)
    chapter_id = Column(String(36), ForeignKey("course_chapters.id"))
    name = Column(String(255), nullable=False)
    description = Column(Text)
    extra_metadata_json = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    course = relationship("Course", back_populates="knowledge_points")
    chapter = relationship("CourseChapter", back_populates="knowledge_points")
