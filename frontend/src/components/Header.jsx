import React from 'react';
import { Sparkles, BookOpen, Layers, PlusCircle, History } from 'lucide-react';

export default function Header({ onCreateNew, onOpenHistory, storyCount = 0, currentStory = null }) {
  return (
    <header className="sticky top-0 z-40 w-full glass-panel border-b border-slate-800/80">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        
        {/* Brand Logo & Name */}
        <div 
          onClick={onCreateNew} 
          className="flex items-center gap-3 cursor-pointer group select-none"
        >
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-brand-600 to-accent-cyan p-0.5 shadow-glow transition-transform group-hover:scale-105">
            <div className="w-full h-full bg-slate-950 rounded-[10px] flex items-center justify-center">
              <Sparkles className="w-5 h-5 text-brand-400 group-hover:text-accent-cyan transition-colors" />
            </div>
          </div>
          <div>
            <span className="font-display font-bold text-lg text-white tracking-tight flex items-center gap-1.5">
              Storyboard<span className="text-brand-400">AI</span>
              <span className="text-[10px] uppercase font-semibold px-2 py-0.5 rounded-full bg-brand-500/10 text-brand-300 border border-brand-500/20">
                PRO
              </span>
            </span>
            <p className="text-[11px] text-slate-400 hidden sm:block">Turn complex concepts into visual stories</p>
          </div>
        </div>

        {/* Right Actions */}
        <div className="flex items-center gap-3">
          {/* History Drawer Toggle */}
          <button
            id="open-history-btn"
            onClick={onOpenHistory}
            className="flex items-center gap-2 px-3.5 py-2 text-xs font-medium text-slate-300 hover:text-white bg-slate-900/80 hover:bg-slate-800 rounded-lg border border-slate-700/60 transition-all"
            title="Saved Storyboards"
          >
            <History className="w-4 h-4 text-brand-400" />
            <span className="hidden sm:inline">My Stories</span>
            {storyCount > 0 && (
              <span className="px-1.5 py-0.2 rounded-full bg-brand-500/20 text-brand-300 text-[10px] font-bold">
                {storyCount}
              </span>
            )}
          </button>

          {/* New Story CTA */}
          <button
            id="create-new-header-btn"
            onClick={onCreateNew}
            className="flex items-center gap-2 px-4 py-2 text-xs font-semibold text-white bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 rounded-lg shadow-md shadow-brand-600/20 transition-all hover:shadow-brand-600/40 active:scale-95"
          >
            <PlusCircle className="w-4 h-4" />
            <span>Create Story</span>
          </button>
        </div>

      </div>
    </header>
  );
}
