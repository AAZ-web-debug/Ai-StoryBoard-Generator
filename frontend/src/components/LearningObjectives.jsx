import React from 'react';
import { Target, CheckCircle2 } from 'lucide-react';

export default function LearningObjectives({ objectives = [] }) {
  if (!objectives || objectives.length === 0) return null;

  return (
    <div className="mb-10 p-5 rounded-2xl glass-panel border border-slate-800">
      <div className="flex items-center gap-2 mb-3">
        <div className="p-1.5 rounded-lg bg-accent-emerald/10 text-accent-emerald">
          <Target className="w-4 h-4" />
        </div>
        <h3 className="text-sm font-bold uppercase tracking-wider text-slate-300">
          Core Pedagogical Objectives
        </h3>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
        {objectives.map((obj, idx) => (
          <div
            key={obj.id || idx}
            className="flex items-start gap-3 p-3 rounded-xl bg-slate-900/60 border border-slate-800/80"
          >
            <CheckCircle2 className="w-4 h-4 text-accent-emerald shrink-0 mt-0.5" />
            <div>
              <div className="flex items-center gap-2">
                <span className="text-xs font-bold text-white">{obj.concept}</span>
                {obj.bloom_level && (
                  <span className="text-[9px] uppercase font-bold text-indigo-400 bg-indigo-500/10 px-1.5 py-0.5 rounded border border-indigo-500/20">
                    {obj.bloom_level}
                  </span>
                )}
              </div>
              <p className="text-[11px] text-slate-400 mt-0.5 leading-relaxed">
                {obj.description}
              </p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
