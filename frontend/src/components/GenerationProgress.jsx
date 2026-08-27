import React from 'react';
import { Sparkles, CheckCircle2, Loader2, Brain, Film, Mic, Palette, BookOpen, Layers } from 'lucide-react';

const PIPELINE_STAGES = [
  { id: '01', title: 'Understanding the concept', icon: Brain, stageGroup: 'analyzing' },
  { id: '02', title: 'Defining learning goals', icon: BookOpen, stageGroup: 'analyzing' },
  { id: '03', title: 'Creating character bible', icon: Palette, stageGroup: 'creating_characters' },
  { id: '04', title: 'Writing narrative & dialogue', icon: Layers, stageGroup: 'writing_story' },
  { id: '05', title: 'Designing scene panels', icon: Film, stageGroup: 'creating_scenes' },
  { id: '06', title: 'Directing visual compositions', icon: Sparkles, stageGroup: 'creating_scenes' },
  { id: '07', title: 'Generating scene artwork', icon: Palette, stageGroup: 'generating_images' },
  { id: '08', title: 'Recording narration audio', icon: Mic, stageGroup: 'generating_audio' },
  { id: '09', title: 'Assembling storyboard', icon: CheckCircle2, stageGroup: 'assembling' },
];

export default function GenerationProgress({ currentStatus, topic }) {
  const stage = currentStatus?.stage || 'analyzing';
  const progressPercent = currentStatus?.progress_percent || 15;
  const completedSteps = currentStatus?.completed_steps || [];

  // Determine stage active index
  let activeIndex = 0;
  if (stage === 'analyzing') activeIndex = 0;
  else if (stage === 'creating_characters') activeIndex = 2;
  else if (stage === 'writing_story') activeIndex = 3;
  else if (stage === 'creating_scenes') activeIndex = 4;
  else if (stage === 'generating_images') activeIndex = 6;
  else if (stage === 'generating_audio') activeIndex = 7;
  else if (stage === 'assembling' || stage === 'completed') activeIndex = 8;

  return (
    <div className="max-w-3xl mx-auto px-4 py-12">
      <div className="glass-panel rounded-2xl p-6 sm:p-8 border border-brand-500/30 shadow-glow relative overflow-hidden">
        
        {/* Background glow ambient */}
        <div className="absolute top-0 right-0 w-64 h-64 bg-brand-600/10 rounded-full blur-3xl pointer-events-none -z-10" />

        {/* Top Header */}
        <div className="text-center mb-8">
          <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-brand-500/15 border border-brand-500/30 text-brand-300 text-xs font-semibold mb-3">
            <Loader2 className="w-3.5 h-3.5 animate-spin text-brand-400" />
            <span>AI Storyboard Synthesis Active</span>
          </div>

          <h2 className="text-2xl sm:text-3xl font-extrabold text-white tracking-tight">
            Transforming "{topic}"
          </h2>
          <p className="text-sm text-slate-400 mt-1">
            Adapting scientific mechanisms, characters, artwork, and voiceovers
          </p>

          {/* Progress Bar */}
          <div className="w-full bg-slate-900 rounded-full h-3 mt-6 p-0.5 border border-slate-800">
            <div
              className="bg-gradient-to-r from-brand-600 via-accent-cyan to-indigo-400 h-full rounded-full transition-all duration-500 shadow-sm"
              style={{ width: `${Math.max(8, progressPercent)}%` }}
            />
          </div>
          <div className="flex justify-between items-center text-[11px] text-slate-400 mt-2 font-medium">
            <span>{currentStatus?.current_step_label || 'Processing...'}</span>
            <span className="text-brand-300 font-bold">{progressPercent}%</span>
          </div>
        </div>

        {/* 9-Stage Pipeline Grid */}
        <div className="space-y-2.5">
          {PIPELINE_STAGES.map((step, idx) => {
            const isCompleted = idx < activeIndex || completedSteps.some((s) => s.includes(step.id));
            const isCurrent = idx === activeIndex && stage !== 'completed';
            const isPending = idx > activeIndex;
            const Icon = step.icon;

            return (
              <div
                key={step.id}
                className={`flex items-center justify-between p-3 rounded-xl border transition-all ${
                  isCurrent
                    ? 'bg-brand-600/20 border-brand-500/80 shadow-sm text-white ring-1 ring-brand-500/40'
                    : isCompleted
                    ? 'bg-slate-900/60 border-slate-800/80 text-slate-300'
                    : 'bg-slate-950/40 border-slate-900 text-slate-600'
                }`}
              >
                <div className="flex items-center gap-3">
                  <div
                    className={`w-7 h-7 rounded-lg flex items-center justify-center text-xs font-bold ${
                      isCompleted
                        ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'
                        : isCurrent
                        ? 'bg-brand-500 text-white shadow-glow'
                        : 'bg-slate-900 text-slate-600 border border-slate-800'
                    }`}
                  >
                    {isCompleted ? (
                      <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                    ) : (
                      <span>{step.id}</span>
                    )}
                  </div>

                  <div>
                    <span className={`text-xs font-semibold ${isCurrent ? 'text-white' : isCompleted ? 'text-slate-200' : 'text-slate-500'}`}>
                      {step.title}
                    </span>
                  </div>
                </div>

                <div className="flex items-center gap-2">
                  {isCurrent && (
                    <div className="flex items-center gap-1.5 text-[11px] text-accent-cyan font-medium animate-pulse">
                      <Loader2 className="w-3 h-3 animate-spin" />
                      <span>Generating</span>
                    </div>
                  )}
                  {isCompleted && (
                    <span className="text-[10px] text-emerald-400 font-semibold uppercase tracking-wider bg-emerald-500/10 px-2 py-0.5 rounded border border-emerald-500/20">
                      Done
                    </span>
                  )}
                </div>
              </div>
            );
          })}
        </div>

      </div>
    </div>
  );
}
