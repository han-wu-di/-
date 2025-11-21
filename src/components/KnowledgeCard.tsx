import React from 'react';
import { BookOpen, ArrowRight } from 'lucide-react';
import { KnowledgePoint } from '../types';

export const KnowledgeCard: React.FC<{ point: KnowledgePoint }> = ({ point }) => {
  return (
    <div className="group relative overflow-hidden rounded-lg border border-slate-200 bg-white p-4 hover:border-primary/50 hover:shadow-md transition-all cursor-pointer">
      <div className="flex items-start justify-between">
        <div className="flex items-center gap-2 text-primary mb-2">
          <BookOpen size={16} />
          <span className="font-medium text-sm">相关知识点</span>
        </div>
        <ArrowRight size={16} className="text-slate-300 group-hover:text-primary transition-colors" />
      </div>
      
      <h4 className="font-bold text-slate-900 mb-1">{point.name}</h4>
      <p className="text-sm text-slate-600 line-clamp-2 mb-3">{point.description}</p>
      
      <div className="inline-flex items-center rounded bg-slate-100 px-2 py-1 text-xs text-slate-500">
        📌 {point.chapter_hint}
      </div>
    </div>
  );
};
