from pydantic import BaseModel, Field
from typing import List, Optional

# === 知识点相关 ===
class KnowledgePoint(BaseModel):
    name: str
    description: str
    chapter_hint: str

# === 问答请求 ===
class QARequest(BaseModel):
    user_id: str
    course_id: str
    chapter_id: Optional[str] = None
    session_id: Optional[str] = None
    question_text: str
    options: Optional[dict] = Field(default_factory=dict)

# === LLM 原始响应（严格按 README 定义）===
class LLMResponse(BaseModel):
    answer: str  # Markdown 格式
    knowledge_points: List[KnowledgePoint]
    suggested_follow_up_questions: List[str]
    need_image: bool
    image_description: str

# === API 响应 ===
class QAResponse(BaseModel):
    session_id: str
    answer_markdown: str
    knowledge_points: List[KnowledgePoint]
    suggested_follow_up_questions: List[str]
    need_image: bool
    image_description: str
    
    class Config:
        from_attributes = True
