import React, { useState, KeyboardEvent } from 'react';
import { Send, Mic, Image as ImageIcon } from 'lucide-react';

interface Props {
  onSend: (text: string) => void;
  isLoading: boolean;
}

export const QuestionInput: React.FC<Props> = ({ onSend, isLoading }) => {
  const [input, setInput] = useState('');

  const handleSend = () => {
    if (input.trim() && !isLoading) {
      onSend(input);
      setInput('');
    }
  };

  const handleKeyDown = (e: KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="border-t bg-white p-4 shadow-sm">
      <div className="mx-auto max-w-4xl relative">
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="输入你的问题，例如：'二叉树的遍历方式有哪些？'"
          className="w-full resize-none rounded-xl border border-slate-200 bg-slate-50 p-4 pr-32 text-slate-900 focus:border-primary focus:outline-none focus:ring-1 focus:ring-primary"
          rows={3}
          disabled={isLoading}
        />
        
        <div className="absolute bottom-3 right-3 flex items-center gap-2">
          <button
            className="rounded-lg p-2 text-slate-400 hover:bg-slate-200 hover:text-slate-600 transition-colors"
            title="语音输入 (演示功能)"
          >
            <Mic size={20} />
          </button>
          <button
            className="rounded-lg p-2 text-slate-400 hover:bg-slate-200 hover:text-slate-600 transition-colors"
            title="上传图片 (演示功能)"
          >
            <ImageIcon size={20} />
          </button>
          <button
            onClick={handleSend}
            disabled={!input.trim() || isLoading}
            className="flex items-center justify-center rounded-lg bg-primary px-4 py-2 text-white transition-colors hover:bg-blue-600 disabled:bg-slate-300"
          >
            <Send size={18} />
          </button>
        </div>
      </div>
    </div>
  );
};
