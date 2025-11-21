import axios from 'axios';
import { QAResponse, Message } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 60000,
  headers: {
    'Content-Type': 'application/json',
  }
});

export interface AskQuestionRequest {
  user_id: string;
  course_id: string;
  chapter_id?: string;
  session_id?: string;
  question_text: string;
  options?: Record<string, any>;
}

export const qaApi = {
  /**
   * 发送问题到后端
   */
  async askQuestion(request: AskQuestionRequest): Promise<QAResponse> {
    const response = await apiClient.post<QAResponse>('/qa/ask', request);
    return response.data;
  },

  /**
   * 获取会话历史
   */
  async getSessionHistory(sessionId: string): Promise<any> {
    const response = await apiClient.get(`/qa/sessions/${sessionId}`);
    return response.data;
  }
};

export default apiClient;
