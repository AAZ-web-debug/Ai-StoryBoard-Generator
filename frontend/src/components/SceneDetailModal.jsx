import React, { useEffect } from 'react';
import { X, ChevronLeft, ChevronRight, HelpCircle, MessageSquareQuote, Check, BookOpen, Volume2 } from 'lucide-react';
import AudioPlayer from './AudioPlayer';
import { resolveAssetUrl } from '../services/api';

export default function SceneDetailModal({
  scene,
  allScenes = [],
  onClose,
  onNavigate,
}) {
  const currentIndex = scene ? allScenes.findIndex((s) => s.scene_number === scene.scene_number) : -1;
  const hasPrev = currentIndex > 0;
  const hasNext = currentIndex >= 0 && currentIndex < allScenes.length - 1;

  // Keyboard navigation support (Arrow keys + Escape)
  useEffect(() => {
    if (!scene) return;
    const handleKeyDown = (e) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'ArrowLeft' && hasPrev) onNavigate(allScenes[currentIndex - 1]);
      if (e.key === 'ArrowRight' && hasNext) onNavigate(allScenes[currentIndex + 1]);
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [scene, currentIndex, hasPrev, hasNext, allScenes, onClose, onNavigate]);

  if (!scene) return null;

  const imageUrl = resolveAssetUrl(scene.image_url);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 sm:p-6 bg-slate-950/85 backdrop-blur-md overflow-y-auto">
      
      {/* Modal Dialog Container */}
      <div className="relative w-full max-w-4xl glass-panel rounded-2xl border border-slate-800 shadow-2xl overflow-hidden flex flex-col max-h-[90vh]">
        
        {/* Top Header */}
        <div className="p-4 sm:p-5 flex items-center justify-between border-b border-slate-800/90 bg-slate-900/60">
          <div className="flex items-center gap-3">
            <span className="text-xs font-bold text-brand-400 bg-brand-500/10 px-2.5 py-1 rounded-md border border-brand-500/20 uppercase tracking-wider">
              PANEL {scene.scene_number.toString().padStart(2, '0')} / {allScenes.length.toString().padStart(2, '0')}
            </span>
            <span className="text-xs font-semibold text-accent-cyan bg-accent-cyan/10 px-2.5 py-0.5 rounded-full border border-accent-cyan/20">
              {scene.learning_concept}
            </span>
          </div>

          <button
            onClick={onClose}
            className="p-2 rounded-xl text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
            title="Close (Esc)"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Modal Scrollable Body */}
        <div className="p-6 overflow-y-auto space-y-6">
          
          {/* Title Banner */}
          <h2 className="text-2xl font-extrabold text-white tracking-tight">
            {scene.title}
          </h2>

          {/* High-Res Artwork */}
          <div className="w-full aspect-[16/9] rounded-xl overflow-hidden bg-slate-950 border border-slate-800 shadow-lg">
            {imageUrl ? (
              <img
                src={imageUrl}
                alt={scene.title}
                className="w-full h-full object-contain bg-slate-950"
              />
            ) : (
              <div className="w-full h-full flex items-center justify-center text-slate-500">
                Visual artwork rendering...
              </div>
            )}
          </div>

          {/* Audio Narration Bar */}
          <div>
            <AudioPlayer
              audioUrl={scene.audio_url}
              narrationText={`${scene.narration} ${scene.dialogue?.map((d) => `${d.speaker} says ${d.text}`).join(' ') || ''}`}
              autoPlay={false}
            />
          </div>

          {/* Narration & Dialogue Sections */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            
            {/* Narration */}
            <div className="p-4 rounded-xl bg-slate-900/80 border border-slate-800">
              <div className="flex items-center gap-1.5 text-xs font-bold text-slate-300 uppercase tracking-wider mb-2">
                <MessageSquareQuote className="w-4 h-4 text-brand-400" />
                <span>Voiceover Narration</span>
              </div>
              <p className="text-sm text-slate-200 leading-relaxed italic">
                "{scene.narration}"
              </p>
            </div>

            {/* Character Dialogue */}
            <div className="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2.5">
              <div className="flex items-center gap-1.5 text-xs font-bold text-slate-300 uppercase tracking-wider mb-2">
                <BookOpen className="w-4 h-4 text-accent-cyan" />
                <span>Scene Dialogue</span>
              </div>
              {scene.dialogue && scene.dialogue.length > 0 ? (
                scene.dialogue.map((d, idx) => (
                  <div key={idx} className="p-2 rounded-lg bg-slate-950/60 border border-slate-800/80">
                    <div className="text-xs font-bold text-accent-cyan">{d.speaker}</div>
                    <p className="text-xs text-slate-200">"{d.text}"</p>
                  </div>
                ))
              ) : (
                <p className="text-xs text-slate-500">No dialogue in this panel.</p>
              )}
            </div>

          </div>

          {/* Pedagogical Breakdown Grid */}
          {scene.explanation && (
            <div className="p-5 rounded-xl bg-brand-950/20 border border-brand-500/20 space-y-3">
              <h4 className="text-xs font-bold uppercase tracking-wider text-brand-300 flex items-center gap-2">
                <HelpCircle className="w-4 h-4 text-brand-400" />
                <span>Educational Deep-Dive</span>
              </h4>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
                <div>
                  <span className="font-bold text-slate-300">What is happening:</span>
                  <p className="text-slate-400 mt-0.5 leading-relaxed">{scene.explanation.what_is_happening}</p>
                </div>

                <div>
                  <span className="font-bold text-slate-300">Core Concept Learned:</span>
                  <p className="text-slate-400 mt-0.5 leading-relaxed">{scene.explanation.concept_learned}</p>
                </div>

                <div>
                  <span className="font-bold text-slate-300">Why it matters:</span>
                  <p className="text-slate-400 mt-0.5 leading-relaxed">{scene.explanation.why_it_matters}</p>
                </div>

                <div>
                  <span className="font-bold text-emerald-300">Key Takeaway:</span>
                  <p className="text-emerald-400 font-medium mt-0.5 leading-relaxed">{scene.explanation.key_takeaway}</p>
                </div>
              </div>
            </div>
          )}

        </div>

        {/* Modal Navigation Footer */}
        <div className="p-4 border-t border-slate-800/90 bg-slate-900/80 flex items-center justify-between">
          <button
            onClick={() => hasPrev && onNavigate(allScenes[currentIndex - 1])}
            disabled={!hasPrev}
            className={`flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-semibold border transition-all ${
              hasPrev
                ? 'bg-slate-800 hover:bg-slate-700 text-white border-slate-700 cursor-pointer'
                : 'bg-slate-900 text-slate-600 border-slate-800 cursor-not-allowed'
            }`}
          >
            <ChevronLeft className="w-4 h-4" />
            <span>Previous Panel</span>
          </button>

          <span className="text-xs text-slate-400 font-medium">
            Use <kbd className="px-1.5 py-0.5 bg-slate-800 rounded border border-slate-700 text-[10px]">←</kbd> / <kbd className="px-1.5 py-0.5 bg-slate-800 rounded border border-slate-700 text-[10px]">→</kbd> or <kbd className="px-1.5 py-0.5 bg-slate-800 rounded border border-slate-700 text-[10px]">Esc</kbd>
          </span>

          <button
            onClick={() => hasNext && onNavigate(allScenes[currentIndex + 1])}
            disabled={!hasNext}
            className={`flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-semibold border transition-all ${
              hasNext
                ? 'bg-brand-600 hover:bg-brand-500 text-white border-brand-500 cursor-pointer shadow-glow'
                : 'bg-slate-900 text-slate-600 border-slate-800 cursor-not-allowed'
            }`}
          >
            <span>Next Panel</span>
            <ChevronRight className="w-4 h-4" />
          </button>
        </div>

      </div>

    </div>
  );
}
