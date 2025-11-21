import React from 'react';
import { GraduationCap, History, Menu } from 'lucide-react';

interface Props {
  courseName: string;
  toggleSidebar: () => void;
}

export const Header: React.FC<Props> = ({ courseName, toggleSidebar }) => {
  return (
    <header className="sticky top-0 z-10 flex h-16 items-center justify-between border-b border-slate-200 bg-white px-4 shadow-sm">
      <div className="flex items-center gap-3">
        <button 
          onClick={toggleSidebar}
          className="rounded-lg p-2 text-slate-500 hover:bg-slate-100 lg:hidden"
        >
          <Menu size={24} />
        </button>
        
        <div className="flex items-center gap-2 text-primary">
          <div className="rounded-lg bg-blue-50 p-2">
            <GraduationCap size={24} />
          </div>
          <div>
            <h1 className="font-bold text-lg leading-none">知悟</h1>
            <p className="text-xs text-slate-500 mt-0.5">课程辅助答疑智能体</p>
          </div>
        </div>
      </div>

      <div className="flex items-center gap-4">
        <div className="hidden md:block px-3 py-1 bg-slate-100 rounded-full text-sm font-medium text-slate-600">
          正在学习：<span className="text-primary">{courseName}</span>
        </div>
        <button className="rounded-full bg-slate-100 p-2 text-slate-600 hover:bg-slate-200">
          <div className="h-5 w-5 rounded-full bg-slate-400" /> 
        </button>
      </div>
    </header>
  );
};
