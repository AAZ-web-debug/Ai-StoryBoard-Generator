import React from 'react';
import { Sparkles, Play, ArrowDown, BookOpen, Film, Mic, FileDown } from 'lucide-react';

export default function Hero({ onStartCreating, onSeeExample }) {
  return (
    <section className="relative pt-12 pb-16 px-4 sm:px-6 lg:px-8 text-center overflow-hidden">
      {/* Background ambient lighting */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[300px] bg-gradient-to-tr from-brand-600/15 via-accent-cyan/10 to-transparent blur-3xl pointer-events-none -z-10 rounded-full" />

      <div className="max-w-4xl mx-auto">
        {/* Release / Innovation Pill */}
        <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-slate-900/90 border border-slate-700/60 text-xs font-medium text-slate-300 shadow-subtle mb-6 backdrop-blur-md">
          <span className="flex h-2 w-2 rounded-full bg-accent-cyan animate-ping" />
          <span className="text-white font-semibold">GenAI Pedagogical Engine</span>
          <span className="text-slate-500">•</span>
          <span className="text-brand-300">Adaptive Visual Storyboards</span>
        </div>

        {/* Main Product Headline */}
        <h1 className="text-4xl sm:text-5xl lg:text-6xl font-extrabold text-white tracking-tight leading-[1.15] mb-6">
          Turn complex ideas into{' '}
          <span className="bg-gradient-to-r from-brand-400 via-accent-cyan to-indigo-300 bg-clip-text text-transparent">
            visual stories.
          </span>
        </h1>

        {/* Subtitle */}
        <p className="text-base sm:text-lg text-slate-300 max-w-2xl mx-auto leading-relaxed mb-8">
          Transform any concept into an adaptive educational storyboard with AI-generated scenes, character consistency, voice narration, and interactive deep-dives.
        </p>

        {/* Primary CTA and Secondary Example Button */}
        <div className="flex flex-wrap items-center justify-center gap-4 mb-12">
          <button
            id="hero-create-story-btn"
            onClick={onStartCreating}
            className="flex items-center gap-2.5 px-6 py-3.5 rounded-xl bg-gradient-to-r from-brand-600 via-indigo-600 to-brand-700 hover:from-brand-500 hover:to-indigo-500 text-white font-semibold text-sm shadow-glow hover:shadow-brand-500/40 transition-all transform hover:-translate-y-0.5 active:translate-y-0"
          >
            <Sparkles className="w-4 h-4 text-accent-cyan" />
            <span>Create a Story</span>
          </button>

          <button
            id="hero-see-example-btn"
            onClick={onSeeExample}
            className="flex items-center gap-2 px-5 py-3.5 rounded-xl bg-slate-900/80 hover:bg-slate-800 text-slate-200 hover:text-white font-medium text-sm border border-slate-700/80 hover:border-slate-600 transition-all shadow-subtle"
          >
            <Play className="w-4 h-4 text-brand-400 fill-brand-400/20" />
            <span>See Example (Photosynthesis)</span>
          </button>
        </div>

        {/* Value Prop Badges */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 max-w-3xl mx-auto text-left">
          <div className="p-3.5 rounded-xl glass-card border border-slate-800/80 flex items-start gap-3">
            <div className="p-2 rounded-lg bg-brand-500/10 text-brand-400">
              <BookOpen className="w-4 h-4" />
            </div>
            <div>
              <h4 className="text-xs font-bold text-white">Adaptive Learning</h4>
              <p className="text-[11px] text-slate-400">Customized for 6yo to college</p>
            </div>
          </div>

          <div className="p-3.5 rounded-xl glass-card border border-slate-800/80 flex items-start gap-3">
            <div className="p-2 rounded-lg bg-accent-cyan/10 text-accent-cyan">
              <Film className="w-4 h-4" />
            </div>
            <div>
              <h4 className="text-xs font-bold text-white">Character Bible</h4>
              <p className="text-[11px] text-slate-400">Visual continuity across panels</p>
            </div>
          </div>

          <div className="p-3.5 rounded-xl glass-card border border-slate-800/80 flex items-start gap-3">
            <div className="p-2 rounded-lg bg-accent-emerald/10 text-accent-emerald">
              <Mic className="w-4 h-4" />
            </div>
            <div>
              <h4 className="text-xs font-bold text-white">Voice Narration</h4>
              <p className="text-[11px] text-slate-400">Sync narration per scene</p>
            </div>
          </div>

          <div className="p-3.5 rounded-xl glass-card border border-slate-800/80 flex items-start gap-3">
            <div className="p-2 rounded-lg bg-accent-amber/10 text-accent-amber">
              <FileDown className="w-4 h-4" />
            </div>
            <div>
              <h4 className="text-xs font-bold text-white">PDF Storyboards</h4>
              <p className="text-[11px] text-slate-400">Export printable comics</p>
            </div>
          </div>
        </div>

      </div>
    </section>
  );
}
