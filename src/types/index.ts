export interface KnowledgePoint {
  name: string;
  description: string;
  chapter_hint: string;
}

export interface QAResponse {
  session_id: string;
  answer_markdown: string; // Markdown 格式的回答
  knowledge_points: KnowledgePoint[];
  suggested_follow_up_questions: string[];
  need_image: boolean;
  image_description: string;
}

export interface Message {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: number;
  // 助手回复可能包含额外信息
  knowledgePoints?: KnowledgePoint[];
  suggestedQuestions?: string[];
  imageDescription?: string;
}

export interface Course {
  id: string;
  name: string;
  chapters: Chapter[];
}

export interface Chapter {
  id: string;
  title: string;
}
