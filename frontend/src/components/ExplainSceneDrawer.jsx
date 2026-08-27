import React from 'react';
import { X, HelpCircle, Lightbulb, Compass, Award, Sparkles, BookOpen } from 'lucide-react';

export default function ExplainSceneDrawer({ scene, isOpen, onClose }) {
  if (!isOpen || !scene) return null;

  const expl = scene.explanation;

  return (
    <div className="fixed inset-0 z-50 overflow-hidden bg-slate-950/70 backdrop-blur-sm flex justify-end">
      
      {/* Backdrop click to close */}
      <div className="fixed inset-0 cursor-pointer" onClick={onClose} />

      {/* Drawer Panel */}
      <div className="relative w-full max-w-md bg-slate-900 border-l border-slate-800 shadow-2xl z-10 flex flex-col h-full overflow-y-auto">
        
        {/* Top Header */}
        <div className="p-5 border-b border-slate-800 flex items-center justify-between bg-slate-950/60 sticky top-0">
          <div className="flex items-center gap-2.5">
            <div className="p-2 rounded-lg bg-accent-cyan/10 text-accent-cyan">
              <HelpCircle className="w-5 h-5" />
            </div>
            <div>
              <span className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">
                Panel {scene.scene_number} Deep-Dive
              </span>
              <h3 className="text-base font-bold text-white leading-tight">
                Explain This Scene
              </h3>
            </div>
          </div>

          <button
            onClick={onClose}
            className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Content Section */}
        <div className="p-6 space-y-6 flex-1">
          
          {/* Scene Title & Concept Tag */}
          <div className="p-4 rounded-xl bg-slate-950/70 border border-slate-800">
            <span className="text-[11px] font-semibold text-brand-400 uppercase tracking-wide">
              {scene.learning_concept}
            </span>
            <h4 className="text-lg font-bold text-white mt-0.5">
              {scene.title}
            </h4>
          </div>

          {/* 1. What is happening? */}
          <div className="space-y-1.5">
            <div className="flex items-center gap-2 text-xs font-bold text-slate-300 uppercase tracking-wider">
              <Compass className="w-4 h-4 text-accent-cyan" />
              <span>What is happening?</span>
            </div>
            <div className="p-3.5 rounded-xl bg-slate-950/40 border border-slate-800/80 text-xs text-slate-200 leading-relaxed">
              {expl?.what_is_happening || scene.purpose}
            </div>
          </div>

          {/* 2. What concept are you learning? */}
          <div className="space-y-1.5">
            <div className="flex items-center gap-2 text-xs font-bold text-slate-300 uppercase tracking-wider">
              <Lightbulb className="w-4 h-4 text-accent-amber" />
              <span>What concept are you learning?</span>
            </div>
            <div className="p-3.5 rounded-xl bg-slate-950/40 border border-slate-800/80 text-xs text-slate-200 leading-relaxed">
              {expl?.concept_learned || scene.learning_concept}
            </div>
          </div>

          {/* 3. Why does it matter? */}
          <div className="space-y-1.5">
            <div className="flex items-center gap-2 text-xs font-bold text-slate-300 uppercase tracking-wider">
              <BookOpen className="w-4 h-4 text-brand-400" />
              <span>Why does it matter?</span>
            </div>
            <div className="p-3.5 rounded-xl bg-slate-950/40 border border-slate-800/80 text-xs text-slate-200 leading-relaxed">
              {expl?.why_it_matters || 'Understanding this mechanism unlocks how the broader system operates.'}
            </div>
          </div>

          {/* 4. Key Takeaway */}
          <div className="space-y-1.5">
            <div className="flex items-center gap-2 text-xs font-bold text-emerald-400 uppercase tracking-wider">
              <Award className="w-4 h-4 text-emerald-400" />
              <span>Key Takeaway</span>
            </div>
            <div className="p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-xs text-emerald-200 font-medium leading-relaxed shadow-sm">
              {expl?.key_takeaway || 'Every step in this process contributes to the final outcome.'}
            </div>
          </div>

        </div>

        {/* Bottom Close Button */}
        <div className="p-4 border-t border-slate-800 bg-slate-950/60">
          <button
            onClick={onClose}
            className="w-full py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-bold text-white border border-slate-700 transition-colors"
          >
            Done Exploring
          </button>
        </div>

      </div>

    </div>
  );
}
