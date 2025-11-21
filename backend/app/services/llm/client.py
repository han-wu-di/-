import json
import httpx
from typing import Optional
from app.core.config import settings
from app.schemas.qa import LLMResponse
from app.services.llm.prompts import MAIN_QA_SYSTEM_PROMPT, build_user_prompt

class LLMClient:
    """
    LLM 调用客户端
    支持 OpenAI API 格式（包括兼容接口如 Azure、本地部署等）
    """
    
    def __init__(self):
        self.api_key = settings.OPENAI_API_KEY
        self.api_base = settings.OPENAI_API_BASE
        self.model = settings.OPENAI_MODEL
    
    async def call_qa_model(
        self,
        course_name: str,
        chapter_name: str,
        question_text: str,
        history_summary: str = "",
        retrieved_context: str = ""
    ) -> LLMResponse:
        """
        调用主问答模型
        严格按照 README 定义的 Prompt 和输出结构
        """
        user_prompt = build_user_prompt(
            course_name=course_name,
            chapter_name=chapter_name,
            question_text=question_text,
            history_summary=history_summary,
            retrieved_context=retrieved_context
        )
        
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{self.api_base}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": MAIN_QA_SYSTEM_PROMPT},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.7,
                    "response_format": {"type": "json_object"}  # 强制 JSON 输出
                }
            )
            
            response.raise_for_status()
            result = response.json()
            
            # 解析 LLM 返回的 JSON
            content = result["choices"][0]["message"]["content"]
            llm_json = json.loads(content)
            
            # 验证并转为 Pydantic 模型
            return LLMResponse(**llm_json)

# 单例
llm_client = LLMClient()
