import React, { useState, useEffect } from 'react';
import { Header } from './components/Header';
import { HistorySidebar } from './components/HistorySidebar';
import { AnswerDisplay } from './components/AnswerDisplay';
import { QuestionInput } from './components/QuestionInput';
import { Message } from './types';
import { qaApi } from './services/api';

// 配置：是否使用真实 API（设为 false 则使用 mock 数据演示 UI）
const USE_REAL_API = true;

// 模拟 API（用于演示 UI，无需后端）
const mockApiCall = async (question: string) => {
  return new Promise<Message>((resolve) => {
    setTimeout(() => {
      resolve({
        id: Date.now().toString(),
        role: 'assistant',
        content: `这是针对问题 **"${question}"** 的模拟回答。\n\n根据课程资料，我们可以从以下几个方面来理解：\n\n1. **基本概念**：首先要明确核心定义...\n2. **关键特性**：注意这里的边界条件...\n\n\`\`\`python\n# 示例代码\ndef example():\n    return "Hello"\n\`\`\`\n\n> 提示：请参考教材第 3 章相关内容。`,
        timestamp: Date.now(),
        knowledgePoints: [
          { name: '核心定义', description: '该概念的基础定义与范畴', chapter_hint: '第1章 绪论' },
          { name: '应用场景', description: '在实际工程中的常见应用', chapter_hint: '第3章 实践' }
        ],
        suggestedQuestions: [
          '这个概念和之前学的有什么区别？',
          '能举个具体的代码例子吗？'
        ],
        imageDescription: '展示该算法执行流程的详细时序图'
      });
    }, 1500);
  });
};

function App() {
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 'welcome',
      role: 'assistant',
      content: USE_REAL_API 
        ? '你好！我是知悟，你的课程辅助答疑智能体。请直接提问，我会基于课程资料为你解答。' 
        : '你好！我是你的课程辅助答疑智能体（当前为演示模式，未连接后端）。',
      timestamp: Date.now()
    }
  ]);
  
  // 模拟用户和课程信息（实际应从登录状态获取）
  const userId = 'demo_user_001';
  const courseId = 'c001';
  const chapterId = 'ch003'; // 可选

  // 响应式侧边栏
  useEffect(() => {
    const handleResize = () => {
      if (window.innerWidth >= 1024) {
        setIsSidebarOpen(true);
      } else {
        setIsSidebarOpen(false);
      }
    };
    
    window.addEventListener('resize', handleResize);
    handleResize(); // init
    
    return () => window.removeEventListener('resize', handleResize);
  }, []);

  const handleSend = async (text: string) => {
    // 添加用户消息
    const userMsg: Message = {
      id: Date.now().toString(),
      role: 'user',
      content: text,
      timestamp: Date.now()
    };
    
    setMessages(prev => [...prev, userMsg]);
    setIsLoading(true);

    try {
      if (USE_REAL_API) {
        // 调用真实后端 API
        const response = await qaApi.askQuestion({
          user_id: userId,
          course_id: courseId,
          chapter_id: chapterId,
          session_id: sessionId || undefined,
          question_text: text
        });
        
        // 更新 session ID
        if (!sessionId) {
          setSessionId(response.session_id);
        }
        
        // 转换为前端 Message 格式
        const assistantMsg: Message = {
          id: Date.now().toString(),
          role: 'assistant',
          content: response.answer_markdown,
          timestamp: Date.now(),
          knowledgePoints: response.knowledge_points,
          suggestedQuestions: response.suggested_follow_up_questions,
          imageDescription: response.need_image ? response.image_description : undefined
        };
        
        setMessages(prev => [...prev, assistantMsg]);
      } else {
        // 使用模拟数据（演示 UI）
        const response = await mockApiCall(text);
        setMessages(prev => [...prev, response]);
      }
    } catch (error: any) {
      console.error('发送问题失败:', error);
      console.error('错误详情:', error.response?.data);
      console.error('请求配置:', error.config);
      
      // 构建详细的错误消息
      let errorDetail = '';
      if (error.response) {
        // 服务器返回了错误响应
        errorDetail = `服务器错误 (${error.response.status}): ${JSON.stringify(error.response.data)}`;
      } else if (error.request) {
        // 请求已发送但没有收到响应
        errorDetail = '无法连接到后端服务器。请确认后端是否在 http://localhost:8000 运行。';
      } else {
        // 其他错误
        errorDetail = error.message;
      }
      
      // 显示错误消息
      const errorMsg: Message = {
        id: Date.now().toString(),
        role: 'assistant',
        content: `❌ **请求失败**\n\n${errorDetail}\n\n### 🔍 排查步骤：\n\n1. **检查后端状态**\n   - 打开新标签页访问：http://localhost:8000/health\n   - 应该看到：\`{"status":"healthy"}\`\n\n2. **检查后端日志**\n   - 查看后端命令行窗口是否有错误信息\n\n3. **刷新页面重试**\n\n4. **临时解决方案**\n   - 如需演示 UI，可修改 \`src/App.tsx\` 第 10 行\n   - 将 \`USE_REAL_API = true\` 改为 \`USE_REAL_API = false\`\n   - 保存后页面会自动刷新`,
        timestamp: Date.now()
      };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex h-screen bg-slate-50 text-slate-900 font-sans">
      {/* 左侧历史记录 */}
      <HistorySidebar 
        isOpen={isSidebarOpen} 
        onClose={() => setIsSidebarOpen(false)} 
      />

      {/* 主内容区 */}
      <div className="flex flex-1 flex-col overflow-hidden h-screen">
        <Header 
          courseName="数据结构与算法 (CS101)" 
          toggleSidebar={() => setIsSidebarOpen(!isSidebarOpen)}
        />

        {/* 消息列表 */}
        <main className="flex-1 overflow-y-auto scroll-smooth">
          <div className="mx-auto max-w-4xl pb-4">
            {messages.map((msg) => (
              <AnswerDisplay key={msg.id} message={msg} />
            ))}
            {isLoading && (
              <div className="p-6 flex items-center gap-4">
                <div className="h-8 w-8 rounded-full bg-primary flex items-center justify-center">
                  <div className="h-2 w-2 bg-white rounded-full animate-bounce" style={{ animationDelay: '0s' }} />
                  <div className="h-2 w-2 bg-white rounded-full animate-bounce mx-1" style={{ animationDelay: '0.1s' }} />
                  <div className="h-2 w-2 bg-white rounded-full animate-bounce" style={{ animationDelay: '0.2s' }} />
                </div>
                <span className="text-slate-500 text-sm">知悟正在思考并检索课程资料...</span>
              </div>
            )}
            {/* 底部占位，防止内容被输入框遮挡 */}
            <div className="h-4" />
          </div>
        </main>

        {/* 底部输入框 */}
        <QuestionInput onSend={handleSend} isLoading={isLoading} />
      </div>
    </div>
  );
}

export default App;
