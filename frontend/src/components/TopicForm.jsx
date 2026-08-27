import React from 'react';
import { Sparkles, Sliders, Users, Palette, BookOpen, Layers, ArrowRight } from 'lucide-react';
import ExampleTopics from './ExampleTopics';

const AUDIENCE_OPTIONS = [
  { label: 'Ages 6–8', desc: 'Playful metaphors, simple everyday concepts' },
  { label: 'Ages 9–12', desc: 'Engaging stories with cause-and-effect science' },
  { label: 'Ages 13–15', desc: 'Technical mechanisms and real systems' },
  { label: 'Ages 16–18', desc: 'Rigorous terminology and logic foundations' },
  { label: 'College', desc: 'Academic precision, formulas, and trade-offs' },
  { label: 'Adult', desc: 'High-signal mental models and practical insights' },
];

const DIFFICULTY_OPTIONS = [
  { label: 'Beginner', desc: 'Intuitive & approachable' },
  { label: 'Intermediate', desc: 'Balanced depth & mechanism' },
  { label: 'Advanced', desc: 'Deep-dive & thorough nuance' },
];

const STYLE_OPTIONS = [
  { label: 'Educational Comic', desc: 'Inked lines, vibrant panels, speech bubbles' },
  { label: 'Storybook', desc: 'Warm gouache, whimsical, inviting atmosphere' },
  { label: 'Cartoon', desc: 'Modern 2D animation style, fluid character poses' },
  { label: 'Minimal Illustration', desc: 'Clean vector aesthetics, elegant simplicity' },
];

export default function TopicForm({
  formData,
  setFormData,
  onSubmit,
  isGenerating,
}) {
  const handlePresetSelect = (preset) => {
    setFormData({
      topic: preset.topic,
      age_group: preset.age_group,
      difficulty: preset.difficulty,
      visual_style: preset.visual_style,
      scenes_count: preset.scenes_count,
      learning_goal: preset.learning_goal || '',
    });
  };

  const isFormValid = formData.topic.trim().length >= 3;

  return (
    <div id="create-studio" className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 mb-20 scroll-mt-24">
      <div className="glass-panel rounded-2xl p-6 sm:p-8 border border-slate-800 shadow-card">
        
        {/* Studio Header */}
        <div className="flex items-center justify-between pb-6 mb-6 border-b border-slate-800/80">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-lg bg-brand-500/10 border border-brand-500/20 flex items-center justify-center text-brand-400">
              <Sliders className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-xl font-bold text-white tracking-tight">Storyboard Creation Studio</h2>
              <p className="text-xs text-slate-400">Configure your concept, learner profile, and visual direction</p>
            </div>
          </div>

          <span className="text-[11px] font-semibold text-accent-cyan bg-accent-cyan/10 px-2.5 py-1 rounded-full border border-accent-cyan/20">
            Step 1 of 2
          </span>
        </div>

        {/* Quick Example Chips */}
        <ExampleTopics onSelectPreset={handlePresetSelect} />

        <form onSubmit={onSubmit} className="space-y-6">
          
          {/* Topic Input Field */}
          <div>
            <label htmlFor="topic-input" className="block text-sm font-semibold text-slate-200 mb-2 flex items-center justify-between">
              <span>What would you like to explain? <span className="text-rose-400">*</span></span>
              <span className="text-xs font-normal text-slate-400">{formData.topic.length}/300</span>
            </label>
            <div className="relative">
              <input
                id="topic-input"
                type="text"
                value={formData.topic}
                onChange={(e) => setFormData({ ...formData, topic: e.target.value })}
                placeholder="e.g. How does photosynthesis work? or Explain neural networks."
                maxLength={300}
                required
                className="w-full px-4 py-3.5 rounded-xl bg-slate-900/90 border border-slate-700/80 text-white placeholder-slate-500 text-sm focus:outline-none focus:ring-2 focus:ring-brand-500 focus:border-transparent transition-all shadow-inner"
              />
            </div>
          </div>

          {/* Target Learner Audience */}
          <div>
            <label className="block text-sm font-semibold text-slate-200 mb-2.5 flex items-center gap-2">
              <Users className="w-4 h-4 text-brand-400" />
              <span>Target Learner Audience</span>
            </label>
            <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
              {AUDIENCE_OPTIONS.map((opt) => {
                const isSelected = formData.age_group === opt.label;
                return (
                  <button
                    key={opt.label}
                    type="button"
                    onClick={() => setFormData({ ...formData, age_group: opt.label })}
                    className={`p-3 rounded-xl text-left border transition-all ${
                      isSelected
                        ? 'bg-brand-600/20 border-brand-500 text-white ring-1 ring-brand-500/50'
                        : 'bg-slate-900/60 border-slate-800 text-slate-300 hover:bg-slate-800/80 hover:border-slate-700'
                    }`}
                  >
                    <div className="text-xs font-bold leading-tight flex items-center justify-between">
                      <span>{opt.label}</span>
                      {isSelected && <span className="w-2 h-2 rounded-full bg-brand-400" />}
                    </div>
                    <p className="text-[10px] text-slate-400 mt-1 leading-snug">{opt.desc}</p>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Difficulty & Visual Style Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 pt-2">
            
            {/* Difficulty */}
            <div>
              <label className="block text-sm font-semibold text-slate-200 mb-2.5 flex items-center gap-2">
                <BookOpen className="w-4 h-4 text-accent-emerald" />
                <span>Explanation Depth</span>
              </label>
              <div className="grid grid-cols-3 gap-2">
                {DIFFICULTY_OPTIONS.map((opt) => {
                  const isSelected = formData.difficulty === opt.label;
                  return (
                    <button
                      key={opt.label}
                      type="button"
                      onClick={() => setFormData({ ...formData, difficulty: opt.label })}
                      className={`p-2.5 rounded-xl text-center border transition-all ${
                        isSelected
                          ? 'bg-accent-emerald/20 border-accent-emerald text-white ring-1 ring-accent-emerald/40'
                          : 'bg-slate-900/60 border-slate-800 text-slate-300 hover:bg-slate-800/80 hover:border-slate-700'
                      }`}
                    >
                      <div className="text-xs font-bold">{opt.label}</div>
                      <div className="text-[10px] text-slate-400 mt-0.5">{opt.desc}</div>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Visual Style */}
            <div>
              <label className="block text-sm font-semibold text-slate-200 mb-2.5 flex items-center gap-2">
                <Palette className="w-4 h-4 text-accent-amber" />
                <span>Visual Illustration Style</span>
              </label>
              <div className="grid grid-cols-2 gap-2">
                {STYLE_OPTIONS.map((opt) => {
                  const isSelected = formData.visual_style === opt.label;
                  return (
                    <button
                      key={opt.label}
                      type="button"
                      onClick={() => setFormData({ ...formData, visual_style: opt.label })}
                      className={`p-2.5 rounded-xl text-left border transition-all ${
                        isSelected
                          ? 'bg-accent-amber/20 border-accent-amber text-white ring-1 ring-accent-amber/40'
                          : 'bg-slate-900/60 border-slate-800 text-slate-300 hover:bg-slate-800/80 hover:border-slate-700'
                      }`}
                    >
                      <div className="text-xs font-bold truncate">{opt.label}</div>
                      <div className="text-[10px] text-slate-400 truncate mt-0.5">{opt.desc}</div>
                    </button>
                  );
                })}
              </div>
            </div>

          </div>

          {/* Scenes Count Slider & Custom Goal */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 pt-2">
            
            {/* Number of Scenes Slider */}
            <div className="md:col-span-1">
              <label htmlFor="scenes-slider" className="block text-sm font-semibold text-slate-200 mb-2 flex items-center justify-between">
                <span className="flex items-center gap-2">
                  <Layers className="w-4 h-4 text-brand-400" />
                  <span>Scenes:</span>
                </span>
                <span className="text-xs font-bold text-brand-400 bg-brand-500/10 px-2 py-0.5 rounded border border-brand-500/20">
                  {formData.scenes_count} Panels
                </span>
              </label>
              <div className="pt-2">
                <input
                  id="scenes-slider"
                  type="range"
                  min="4"
                  max="10"
                  step="1"
                  value={formData.scenes_count}
                  onChange={(e) => setFormData({ ...formData, scenes_count: parseInt(e.target.value, 10) })}
                  className="w-full h-2 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-brand-500"
                />
                <div className="flex justify-between text-[10px] text-slate-400 mt-1.5 px-0.5">
                  <span>4 (Concise)</span>
                  <span>6 (Standard)</span>
                  <span>10 (Comprehensive)</span>
                </div>
              </div>
            </div>

            {/* Optional Specific Learning Goal */}
            <div className="md:col-span-2">
              <label htmlFor="goal-input" className="block text-sm font-semibold text-slate-200 mb-2 flex items-center justify-between">
                <span>Specific Learning Goal <span className="text-slate-400 font-normal text-xs">(Optional)</span></span>
              </label>
              <input
                id="goal-input"
                type="text"
                value={formData.learning_goal || ''}
                onChange={(e) => setFormData({ ...formData, learning_goal: e.target.value })}
                placeholder="e.g. Help the learner understand why plants need sunlight to split water."
                maxLength={200}
                className="w-full px-4 py-2.5 rounded-xl bg-slate-900/90 border border-slate-700/80 text-white placeholder-slate-500 text-xs focus:outline-none focus:ring-2 focus:ring-brand-500 focus:border-transparent transition-all"
              />
            </div>

          </div>

          {/* Submit Button */}
          <div className="pt-4">
            <button
              id="create-story-submit-btn"
              type="submit"
              disabled={!isFormValid || isGenerating}
              className={`w-full py-4 px-6 rounded-xl font-bold text-base text-white flex items-center justify-center gap-3 transition-all shadow-glow ${
                isFormValid && !isGenerating
                  ? 'bg-gradient-to-r from-brand-600 via-indigo-600 to-accent-cyan hover:from-brand-500 hover:to-indigo-500 hover:shadow-brand-500/40 active:scale-[0.99] cursor-pointer'
                  : 'bg-slate-800 text-slate-500 cursor-not-allowed border border-slate-700'
              }`}
            >
              {isGenerating ? (
                <>
                  <div className="w-5 h-5 border-2 border-white/20 border-t-white rounded-full animate-spin" />
                  <span>Synthesizing Pedagogical Storyboard...</span>
                </>
              ) : (
                <>
                  <Sparkles className="w-5 h-5 text-accent-cyan" />
                  <span>Create Story</span>
                  <ArrowRight className="w-4 h-4" />
                </>
              )}
            </button>
          </div>

        </form>

      </div>
    </div>
  );
}
