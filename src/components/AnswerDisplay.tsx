import React from 'react';
import ReactMarkdown from 'react-markdown';
import { Bot, User } from 'lucide-react';
import { Message } from '../types';
import { KnowledgeCard } from './KnowledgeCard';
import clsx from 'clsx';

interface Props {
  message: Message;
}

export const AnswerDisplay: React.FC<Props> = ({ message }) => {
  const isUser = message.role === 'user';

  return (
    <div className={clsx("flex gap-4 p-6", isUser ? "bg-white" : "bg-slate-50")}>
      <div className={clsx(
        "flex h-8 w-8 shrink-0 items-center justify-center rounded-full",
        isUser ? "bg-slate-200 text-slate-600" : "bg-primary text-white"
      )}>
        {isUser ? <User size={20} /> : <Bot size={20} />}
      </div>

      <div className="flex-1 overflow-hidden">
        <div className="font-medium text-slate-900 mb-1">
          {isUser ? "我" : "知悟助手"}
        </div>
        
        <div className="markdown-body text-slate-700 leading-relaxed">
          <ReactMarkdown>{message.content}</ReactMarkdown>
        </div>

        {!isUser && message.imageDescription && (
          <div className="mt-4 rounded-lg border border-slate-200 bg-white p-4">
            <div className="text-xs font-medium text-slate-500 uppercase tracking-wider mb-2">生成示意图</div>
            <div className="aspect-video w-full bg-slate-100 rounded flex items-center justify-center text-slate-400 text-sm">
              [此处展示生成的图片: {message.imageDescription}]
            </div>
          </div>
        )}

        {!isUser && message.knowledgePoints && message.knowledgePoints.length > 0 && (
          <div className="mt-6 grid gap-3 sm:grid-cols-2">
            {message.knowledgePoints.map((kp, idx) => (
              <KnowledgeCard key={idx} point={kp} />
            ))}
          </div>
        )}

        {!isUser && message.suggestedQuestions && message.suggestedQuestions.length > 0 && (
          <div className="mt-6">
            <div className="text-sm font-medium text-slate-500 mb-2">猜你想问：</div>
            <div className="flex flex-wrap gap-2">
              {message.suggestedQuestions.map((q, idx) => (
                <button
                  key={idx}
                  className="rounded-full border border-slate-200 bg-white px-3 py-1 text-sm text-slate-600 hover:border-primary hover:text-primary transition-colors"
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
