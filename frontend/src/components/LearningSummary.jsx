import React from 'react';
import { Award, CheckCircle2, Download, HelpCircle, Sparkles, BookOpen } from 'lucide-react';

export default function LearningSummary({
  summaryList = [],
  storyTitle,
  onOpenQuiz,
  onDownloadPdf,
}) {
  if (!summaryList || summaryList.length === 0) return null;

  return (
    <div className="my-12 p-6 sm:p-8 rounded-2xl glass-panel border border-brand-500/30 shadow-card">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-6 mb-6 border-b border-slate-800">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-emerald-500/10 border border-emerald-500/20 flex items-center justify-center text-emerald-400">
            <Award className="w-5 h-5" />
          </div>
          <div>
            <h3 className="text-xl font-bold text-white tracking-tight">
              What You Learned
            </h3>
            <p className="text-xs text-slate-400">
              Core conceptual mastery checklist from "{storyTitle}"
            </p>
          </div>
        </div>

        {/* Action Buttons: Quiz & PDF */}
        <div className="flex flex-wrap items-center gap-3">
          {onOpenQuiz && (
            <button
              onClick={onOpenQuiz}
              className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white font-bold text-xs shadow-md shadow-indigo-600/20 transition-all hover:shadow-indigo-600/40"
            >
              <HelpCircle className="w-4 h-4 text-indigo-200" />
              <span>Test Yourself</span>
            </button>
          )}

          {onDownloadPdf && (
            <button
              onClick={onDownloadPdf}
              className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-200 hover:text-white font-bold text-xs border border-slate-700 transition-all"
            >
              <Download className="w-4 h-4 text-accent-cyan" />
              <span>Download PDF</span>
            </button>
          )}
        </div>
      </div>

      {/* Bullet Checkpoints */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-3.5">
        {summaryList.map((item, idx) => (
          <div
            key={idx}
            className="flex items-start gap-3 p-3.5 rounded-xl bg-slate-900/60 border border-slate-800/80 hover:border-emerald-500/30 transition-colors"
          >
            <div className="w-5 h-5 rounded-full bg-emerald-500/20 text-emerald-400 flex items-center justify-center shrink-0 mt-0.5 border border-emerald-500/30">
              <CheckCircle2 className="w-3.5 h-3.5" />
            </div>
            <p className="text-xs sm:text-sm text-slate-200 font-medium leading-relaxed">
              {item}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
