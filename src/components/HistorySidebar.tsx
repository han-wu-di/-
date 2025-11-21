import React from 'react';
import { MessageSquare, Search, X } from 'lucide-react';
import clsx from 'clsx';

interface Props {
  isOpen: boolean;
  onClose: () => void;
}

export const HistorySidebar: React.FC<Props> = ({ isOpen, onClose }) => {
  const historyItems = [
    { id: '1', title: '二叉树的遍历方式', time: '10分钟前', preview: '二叉树的遍历主要有前序、中序、后序...' },
    { id: '2', title: '线性表的时间复杂度', time: '昨天', preview: '在顺序存储结构中，查找的时间复杂度是...' },
    { id: '3', title: '图的最短路径算法', time: '2天前', preview: 'Dijkstra算法主要用于解决单源最短路径...' },
  ];

  return (
    <>
      {/* Mobile Overlay */}
      {isOpen && (
        <div 
          className="fixed inset-0 z-20 bg-black/20 backdrop-blur-sm lg:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <aside className={clsx(
        "fixed inset-y-0 left-0 z-30 w-80 flex flex-col border-r border-slate-200 bg-white transition-transform duration-300 lg:translate-x-0 lg:static",
        isOpen ? "translate-x-0" : "-translate-x-full"
      )}>
        <div className="flex h-16 items-center justify-between border-b border-slate-200 px-4">
          <h2 className="font-bold text-slate-800">历史记录</h2>
          <button onClick={onClose} className="text-slate-400 hover:text-slate-600 lg:hidden">
            <X size={20} />
          </button>
        </div>

        <div className="p-4">
          <div className="relative">
            <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400" size={16} />
            <input 
              type="text" 
              placeholder="搜索历史问题..." 
              className="w-full rounded-lg bg-slate-100 py-2 pl-9 pr-4 text-sm outline-none focus:ring-2 focus:ring-primary/20"
            />
          </div>
        </div>

        <div className="flex-1 overflow-y-auto px-2">
          <div className="space-y-1">
            {historyItems.map((item) => (
              <button
                key={item.id}
                className="w-full rounded-lg p-3 text-left hover:bg-slate-50 transition-colors group"
              >
                <div className="flex items-center justify-between mb-1">
                  <span className="font-medium text-slate-700 truncate group-hover:text-primary">
                    {item.title}
                  </span>
                  <span className="text-xs text-slate-400 shrink-0">{item.time}</span>
                </div>
                <p className="text-xs text-slate-500 truncate">{item.preview}</p>
              </button>
            ))}
          </div>
        </div>

        <div className="border-t border-slate-200 p-4">
          <button className="flex w-full items-center justify-center gap-2 rounded-lg border border-dashed border-slate-300 py-3 text-sm font-medium text-slate-600 hover:border-primary hover:text-primary hover:bg-blue-50 transition-colors">
            <MessageSquare size={16} />
            新对话
          </button>
        </div>
      </aside>
    </>
  );
};
