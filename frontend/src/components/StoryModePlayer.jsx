import React, { useState, useEffect } from 'react';
import { X, ChevronLeft, ChevronRight, Sparkles } from 'lucide-react';
import AudioPlayer from './AudioPlayer';
import { resolveAssetUrl } from '../services/api';

export default function StoryModePlayer({
  story,
  isOpen,
  onClose,
}) {
  const scenes = story?.scenes || [];
  const [currentSceneIndex, setCurrentSceneIndex] = useState(0);
  const [autoAdvance, setAutoAdvance] = useState(true);
  const [isAudioPlaying, setIsAudioPlaying] = useState(false);

  const currentScene = scenes[currentSceneIndex];
  const isFirst = currentSceneIndex === 0;
  const isLast = currentSceneIndex === scenes.length - 1;

  const handleNext = () => {
    if (!isLast) {
      setCurrentSceneIndex((prev) => prev + 1);
    }
  };

  const handlePrev = () => {
    if (!isFirst) {
      setCurrentSceneIndex((prev) => prev - 1);
    }
  };

  const handleAudioEnded = () => {
    if (autoAdvance && !isLast) {
      setTimeout(() => {
        setCurrentSceneIndex((prev) => prev + 1);
      }, 1000);
    }
  };

  // Keyboard navigation
  useEffect(() => {
    if (!isOpen) return;
    const handleKeyDown = (e) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'ArrowRight' && !isLast) handleNext();
      if (e.key === 'ArrowLeft' && !isFirst) handlePrev();
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, currentSceneIndex, isLast, isFirst, onClose]);

  if (!isOpen || !story || !story.scenes || story.scenes.length === 0 || !currentScene) return null;

  const imageUrl = resolveAssetUrl(currentScene.image_url);

  return (
    <div className="fixed inset-0 z-50 bg-slate-950/95 backdrop-blur-xl flex flex-col justify-between overflow-hidden">
      
      {/* Top Navbar */}
      <div className="p-4 sm:p-6 flex items-center justify-between border-b border-slate-800/80 glass-panel">
        <div className="flex items-center gap-3">
          <span className="w-2.5 h-2.5 rounded-full bg-accent-cyan animate-ping" />
          <div>
            <h2 className="text-base sm:text-lg font-bold text-white leading-tight truncate max-w-[280px] sm:max-w-md">
              {story.title}
            </h2>
            <p className="text-xs text-slate-400">
              Presentation Cinema Mode • Panel {currentSceneIndex + 1} of {scenes.length}
            </p>
          </div>
        </div>

        {/* Controls: Auto-advance & Close */}
        <div className="flex items-center gap-3">
          <label className="hidden sm:flex items-center gap-2 text-xs text-slate-300 bg-slate-900 px-3 py-1.5 rounded-lg border border-slate-800 cursor-pointer">
            <input
              type="checkbox"
              checked={autoAdvance}
              onChange={(e) => setAutoAdvance(e.target.checked)}
              className="rounded accent-brand-500"
            />
            <span>Auto-Advance Story</span>
          </label>

          <button
            onClick={onClose}
            className="p-2 rounded-xl text-slate-400 hover:text-white bg-slate-900 hover:bg-slate-800 border border-slate-800 transition-colors flex items-center gap-1.5 text-xs font-semibold"
            title="Exit Presentation (Esc)"
          >
            <X className="w-4 h-4" />
            <span className="hidden sm:inline">Exit Mode</span>
          </button>
        </div>
      </div>

      {/* Main Presentation Stage */}
      <div className="flex-1 max-w-6xl w-full mx-auto p-4 sm:p-8 flex flex-col lg:flex-row items-center justify-center gap-8 overflow-y-auto">
        
        {/* Left Side: Artwork Cinema Display with Ken Burns Motion */}
        <div className="w-full lg:w-3/5 aspect-[16/10] rounded-2xl overflow-hidden bg-slate-900 border-2 border-slate-800 shadow-2xl relative group flex items-center justify-center">
          {imageUrl ? (
            <img
              src={imageUrl}
              alt={currentScene.title}
              className={`w-full h-full object-contain bg-slate-950 transition-transform duration-1000 ease-out ${
                isAudioPlaying ? 'scale-105' : 'scale-100'
              }`}
            />
          ) : (
            <div className="text-slate-500 text-sm flex items-center gap-2">
              <Sparkles className="w-5 h-5 animate-pulse" />
              <span>Visual rendering...</span>
            </div>
          )}

          {/* Panel Overlay Label */}
          <div className="absolute top-4 left-4 bg-slate-950/80 backdrop-blur-md px-3 py-1 rounded-lg text-xs font-black tracking-wider text-brand-400 border border-white/10 uppercase">
            PANEL {currentScene.scene_number.toString().padStart(2, '0')}
          </div>

          {/* Audio Live Indicator Badge */}
          {isAudioPlaying && (
            <div className="absolute top-4 right-4 bg-brand-600/90 text-white backdrop-blur-md px-3 py-1 rounded-full text-xs font-bold flex items-center gap-2 shadow-lg border border-brand-400">
              <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse" />
              <span>LIVE NARRATION</span>
            </div>
          )}
        </div>

        {/* Right Side: Narrative, Dialogue & Live Audio */}
        <div className="w-full lg:w-2/5 space-y-5">
          
          {/* Title & Concept */}
          <div>
            <span className="text-xs font-semibold text-accent-cyan bg-accent-cyan/10 px-2.5 py-1 rounded-full border border-accent-cyan/20">
              {currentScene.learning_concept}
            </span>
            <h3 className="text-2xl font-extrabold text-white tracking-tight mt-2">
              {currentScene.title}
            </h3>
          </div>

          {/* Narration Script with dynamic live highlight */}
          <div className={`p-4 rounded-xl transition-all duration-300 border ${
            isAudioPlaying
              ? 'bg-brand-950/40 border-brand-500 shadow-glow'
              : 'bg-slate-900/80 border-slate-800'
          }`}>
            <div className="flex items-center justify-between mb-1.5">
              <span className="text-[10px] font-bold text-brand-400 uppercase tracking-wider">
                Narration Voiceover
              </span>
              {isAudioPlaying && (
                <span className="text-[10px] text-emerald-400 font-semibold animate-pulse">
                  Speaking...
                </span>
              )}
            </div>
            <p className="text-sm text-slate-200 leading-relaxed italic">
              "{currentScene.narration}"
            </p>
          </div>

          {/* Dialogues */}
          {currentScene.dialogue && currentScene.dialogue.length > 0 && (
            <div className="space-y-2">
              {currentScene.dialogue.map((d, idx) => (
                <div key={idx} className="p-2.5 rounded-lg bg-slate-950/70 border border-slate-800">
                  <span className="text-xs font-bold text-accent-cyan mr-1.5">{d.speaker}:</span>
                  <span className="text-xs text-slate-300">"{d.text}"</span>
                </div>
              ))}
            </div>
          )}

          {/* Audio Player with active timeline */}
          <div className="pt-2">
            <AudioPlayer
              key={`story-mode-${currentScene.scene_number}`}
              audioUrl={currentScene.audio_url}
              narrationText={`${currentScene.narration} ${currentScene.dialogue?.map((d) => `${d.speaker} says ${d.text}`).join(' ') || ''}`}
              autoPlay={true}
              onEnded={handleAudioEnded}
              onPlayStateChange={(playing) => setIsAudioPlaying(playing)}
            />
          </div>

          {/* Takeaway */}
          {currentScene.explanation?.key_takeaway && (
            <div className="p-3 rounded-lg bg-emerald-500/10 border border-emerald-500/20 text-xs text-emerald-300">
              <span className="font-bold text-white">Takeaway: </span>
              {currentScene.explanation.key_takeaway}
            </div>
          )}

        </div>

      </div>

      {/* Bottom Navigation & Panel Thumbnail Dots */}
      <div className="p-4 sm:p-6 border-t border-slate-800/80 glass-panel">
        <div className="max-w-4xl mx-auto flex items-center justify-between gap-4">
          
          {/* Previous Button */}
          <button
            onClick={handlePrev}
            disabled={isFirst}
            className={`flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-bold border transition-all ${
              isFirst
                ? 'bg-slate-900 text-slate-600 border-slate-800 cursor-not-allowed'
                : 'bg-slate-800 hover:bg-slate-700 text-white border-slate-700 cursor-pointer'
            }`}
          >
            <ChevronLeft className="w-4 h-4" />
            <span>Previous</span>
          </button>

          {/* Step Pill Indicators */}
          <div className="flex items-center gap-2">
            {scenes.map((s, idx) => (
              <button
                key={s.scene_number}
                onClick={() => setCurrentSceneIndex(idx)}
                className={`h-2.5 rounded-full transition-all ${
                  idx === currentSceneIndex
                    ? 'w-8 bg-brand-500 shadow-glow'
                    : idx < currentSceneIndex
                    ? 'w-2.5 bg-emerald-500'
                    : 'w-2.5 bg-slate-800 hover:bg-slate-700'
                }`}
                title={`Jump to Panel ${s.scene_number}: ${s.title}`}
              />
            ))}
          </div>

          {/* Next / Finish Button */}
          <button
            onClick={isLast ? onClose : handleNext}
            className="flex items-center gap-1.5 px-5 py-2 rounded-xl text-xs font-bold text-white bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 border border-brand-500 shadow-glow cursor-pointer"
          >
            <span>{isLast ? 'Complete Story' : 'Next Panel'}</span>
            <ChevronRight className="w-4 h-4" />
          </button>

        </div>
      </div>

    </div>
  );
}
