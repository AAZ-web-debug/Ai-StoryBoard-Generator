import React from 'react';
import { Maximize2, Sparkles, HelpCircle, RefreshCw, Check } from 'lucide-react';
import AudioPlayer from './AudioPlayer';
import { resolveAssetUrl } from '../services/api';

export default function SceneCard({
  scene,
  totalScenes,
  visualStyle = 'Educational Comic',
  onOpenDetail,
  onExplainScene,
  onRetryImage,
  onRetryAudio: _onRetryAudio,
  isHeroLayout = false,
}) {
  const imageUrl = resolveAssetUrl(scene.image_url);
  const styleNorm = visualStyle.toLowerCase();
  const isComic = styleNorm.includes('comic');
  const isStorybook = styleNorm.includes('storybook');
  const isCartoon = styleNorm.includes('cartoon');
  const isMinimal = styleNorm.includes('minimal');

  const comicSfxList = ['⚡ ZAP!', '💥 BOOM!', '🔬 ZOOM!', '✨ SPARK!', '💡 EUREKA!', '🌪️ FLOW!'];
  const currentSfx = comicSfxList[(scene.scene_number - 1) % comicSfxList.length];

  // Pick theme wrapper class
  let containerTheme = 'glass-card border-slate-800 text-slate-100';
  if (isComic) containerTheme = 'theme-comic';
  else if (isStorybook) containerTheme = 'theme-storybook';
  else if (isCartoon) containerTheme = 'theme-cartoon';
  else if (isMinimal) containerTheme = 'theme-minimal';

  return (
    <div
      className={`relative flex flex-col justify-between transition-all overflow-hidden group ${containerTheme} ${
        isHeroLayout ? 'md:col-span-2' : ''
      }`}
    >
      {/* Top Banner based on Visual Style */}
      {isComic ? (
        /* Comic Top Header */
        <div className="p-3.5 pb-2.5 flex items-start justify-between gap-2 border-b-4 border-black bg-amber-300">
          <div>
            <div className="flex items-center gap-2">
              <span className="comic-badge-tag px-2 py-0.5 text-xs font-black uppercase">
                PANEL #{scene.scene_number}
              </span>
              <span className="bg-black text-cyan-300 px-2 py-0.5 text-[11px] font-black uppercase tracking-wide border border-black">
                {scene.learning_concept}
              </span>
            </div>
            <h3 className="text-base sm:text-lg font-black text-black mt-1 font-display tracking-tight uppercase">
              {scene.title}
            </h3>
          </div>

          <div className="flex items-center gap-1.5 shrink-0">
            <span className="bg-rose-500 text-white font-black text-[10px] px-2 py-0.5 border-2 border-black rotate-3 shadow-[2px_2px_0px_#000]">
              {currentSfx}
            </span>
            <button
              type="button"
              onClick={() => onExplainScene(scene)}
              className="p-1 rounded bg-white hover:bg-black hover:text-white text-black border-2 border-black shadow-[2px_2px_0px_#000] transition-all"
              title="Explain this scene"
            >
              <HelpCircle className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => onOpenDetail(scene)}
              className="p-1 rounded bg-white hover:bg-black hover:text-white text-black border-2 border-black shadow-[2px_2px_0px_#000] transition-all"
              title="Open comic panel focus"
            >
              <Maximize2 className="w-4 h-4" />
            </button>
          </div>
        </div>
      ) : isStorybook ? (
        /* Storybook Top Header */
        <div className="p-4 pb-3 flex items-start justify-between gap-2 border-b border-amber-600/30 bg-amber-950/40">
          <div>
            <div className="flex items-center gap-2">
              <span className="text-[11px] font-serif italic text-amber-300 font-bold bg-amber-500/20 px-2.5 py-0.5 rounded-full border border-amber-500/30">
                Chapter {scene.scene_number} of {totalScenes}
              </span>
              <span className="text-[11px] text-amber-200/80 italic font-serif">
                • {scene.learning_concept}
              </span>
            </div>
            <h3 className="text-lg font-serif font-bold text-amber-100 mt-1 leading-snug">
              “{scene.title}”
            </h3>
          </div>

          <div className="flex items-center gap-1 shrink-0">
            <button
              type="button"
              onClick={() => onExplainScene(scene)}
              className="p-1.5 rounded-lg text-amber-300 hover:bg-amber-900/40 transition-colors"
              title="Explain this chapter"
            >
              <HelpCircle className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => onOpenDetail(scene)}
              className="p-1.5 rounded-lg text-amber-300 hover:bg-amber-900/40 transition-colors"
              title="Focus view"
            >
              <Maximize2 className="w-4 h-4" />
            </button>
          </div>
        </div>
      ) : isCartoon ? (
        /* Cartoon Top Header */
        <div className="p-4 pb-3 flex items-start justify-between gap-2 border-b-4 border-slate-900 bg-indigo-600">
          <div>
            <div className="flex items-center gap-2">
              <span className="bg-yellow-300 text-slate-900 font-extrabold text-xs px-2.5 py-0.5 rounded-full border-2 border-slate-900 shadow-sm">
                ★ SCENE {scene.scene_number} ★
              </span>
              <span className="bg-slate-900 text-yellow-300 font-bold text-[11px] px-2 py-0.5 rounded-full">
                {scene.learning_concept}
              </span>
            </div>
            <h3 className="text-lg font-extrabold text-white mt-1 leading-snug">
              {scene.title}
            </h3>
          </div>

          <div className="flex items-center gap-1 shrink-0">
            <button
              type="button"
              onClick={() => onExplainScene(scene)}
              className="p-1.5 rounded-full bg-white text-slate-900 hover:bg-yellow-300 transition-all border-2 border-slate-900"
              title="Explain this scene"
            >
              <HelpCircle className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => onOpenDetail(scene)}
              className="p-1.5 rounded-full bg-white text-slate-900 hover:bg-yellow-300 transition-all border-2 border-slate-900"
              title="Full screen"
            >
              <Maximize2 className="w-4 h-4" />
            </button>
          </div>
        </div>
      ) : (
        /* Minimalist Top Header */
        <div className="p-4 pb-3 flex items-start justify-between gap-2 border-b border-white/10 bg-slate-950/60">
          <div>
            <div className="flex items-center gap-2 font-mono text-[10px] text-cyan-400">
              <span>[MOD.0{scene.scene_number} / 0{totalScenes}]</span>
              <span className="text-slate-500">•</span>
              <span className="text-slate-300 font-semibold">{scene.learning_concept.toUpperCase()}</span>
            </div>
            <h3 className="text-base font-bold text-white mt-1">
              {scene.title}
            </h3>
          </div>

          <div className="flex items-center gap-1 shrink-0">
            <button
              type="button"
              onClick={() => onExplainScene(scene)}
              className="p-1.5 rounded text-slate-400 hover:text-cyan-400 hover:bg-slate-800 transition-colors"
              title="Inspect specification"
            >
              <HelpCircle className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => onOpenDetail(scene)}
              className="p-1.5 rounded text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
              title="Expand panel"
            >
              <Maximize2 className="w-4 h-4" />
            </button>
          </div>
        </div>
      )}

      {/* Visual Artwork Container */}
      <div
        onClick={() => onOpenDetail(scene)}
        className={`relative w-full aspect-[16/10] bg-slate-950 overflow-hidden cursor-pointer select-none ${
          isComic ? 'border-b-4 border-black' : isCartoon ? 'border-b-4 border-slate-900' : ''
        }`}
      >
        {imageUrl ? (
          <img
            src={imageUrl}
            alt={scene.title}
            className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-[1.03]"
            loading="lazy"
          />
        ) : (
          <div className="w-full h-full flex flex-col items-center justify-center p-6 text-center bg-slate-900/80">
            <Sparkles className="w-8 h-8 text-slate-600 mb-2 animate-pulse" />
            <p className="text-xs text-slate-400">Visual artwork rendering...</p>
            {onRetryImage && (
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  onRetryImage(scene.scene_number);
                }}
                className="mt-3 inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-white border border-slate-700"
              >
                <RefreshCw className="w-3.5 h-3.5" />
                <span>Retry Visual</span>
              </button>
            )}
          </div>
        )}

        {/* Hover zoom pill */}
        <div className="absolute bottom-2 right-2 opacity-0 group-hover:opacity-100 transition-opacity bg-slate-950/85 backdrop-blur-md px-2.5 py-1 rounded-lg text-[10px] font-semibold text-white border border-white/10 flex items-center gap-1.5">
          <Maximize2 className="w-3 h-3" />
          <span>Click to focus</span>
        </div>
      </div>

      {/* Narrative & Dialogue Content */}
      <div className={`p-4 space-y-3 flex-1 flex flex-col justify-between ${isComic ? 'bg-amber-50/70' : ''}`}>
        
        <div className="space-y-3">
          {/* Voiceover Narration Box */}
          {isComic ? (
            <div className="comic-caption-box p-3 rounded">
              <div className="text-[10px] font-black text-rose-600 tracking-wider uppercase mb-0.5">
                NARRATOR SAYS:
              </div>
              <p className="text-xs text-black font-medium leading-relaxed">
                "{scene.narration}"
              </p>
            </div>
          ) : isStorybook ? (
            <div className="storybook-caption-box p-3.5">
              <p className="text-xs font-serif italic text-amber-100/90 leading-relaxed">
                “{scene.narration}”
              </p>
            </div>
          ) : isCartoon ? (
            <div className="cartoon-caption-box p-3">
              <p className="text-xs font-bold text-slate-900 leading-relaxed">
                📢 "{scene.narration}"
              </p>
            </div>
          ) : (
            <div className="p-3 rounded-lg bg-slate-950/80 border border-white/10">
              <p className="text-xs text-slate-300 leading-relaxed font-mono">
                // {scene.narration}
              </p>
            </div>
          )}

          {/* Character Dialogue Speech Bubbles */}
          {scene.dialogue && scene.dialogue.length > 0 && (
            <div className="space-y-2">
              {scene.dialogue.map((line, idx) => (
                <div
                  key={idx}
                  className={
                    isComic
                      ? 'comic-speech-bubble p-2.5 relative'
                      : isStorybook
                      ? 'p-2.5 rounded-xl bg-amber-950/30 border border-amber-500/20 text-amber-100'
                      : isCartoon
                      ? 'p-2.5 rounded-2xl bg-yellow-300 text-slate-900 border-2 border-slate-900 shadow-sm'
                      : 'p-2.5 rounded-lg bg-slate-900/90 border border-slate-800'
                  }
                >
                  <div className="flex items-center gap-1.5 mb-0.5">
                    <span className={`text-[11px] font-black ${isComic ? 'text-blue-700' : isCartoon ? 'text-indigo-900' : isStorybook ? 'text-amber-300' : 'text-cyan-400'}`}>
                      {line.speaker}
                    </span>
                    {line.emotion && (
                      <span className="text-[9px] opacity-75 italic">
                        ({line.emotion})
                      </span>
                    )}
                  </div>
                  <p className={`text-xs ${isComic ? 'text-black font-semibold' : isCartoon ? 'text-slate-950 font-bold' : isStorybook ? 'text-amber-100' : 'text-slate-200'}`}>
                    "{line.text}"
                  </p>
                </div>
              ))}
            </div>
          )}

          {/* Key Takeaway */}
          {scene.explanation?.key_takeaway && (
            <div
              className={`flex items-start gap-1.5 p-2 rounded-lg text-[11px] ${
                isComic
                  ? 'bg-emerald-200 border-2 border-black text-black font-bold shadow-[2px_2px_0px_#000]'
                  : isStorybook
                  ? 'bg-amber-500/15 border border-amber-500/30 text-amber-200 font-serif italic'
                  : isCartoon
                  ? 'bg-emerald-400 text-slate-900 font-extrabold border-2 border-slate-900'
                  : 'bg-emerald-500/10 border border-emerald-500/20 text-emerald-300'
              }`}
            >
              <Check className="w-3.5 h-3.5 shrink-0 mt-0.5" />
              <div>
                <span className="font-bold">Takeaway: </span>
                <span>{scene.explanation.key_takeaway}</span>
              </div>
            </div>
          )}
        </div>

        {/* Audio Player & Deep-dive bottom bar */}
        <div className={`pt-2 space-y-2 ${isComic ? 'border-t-2 border-black' : 'border-t border-slate-800/80'}`}>
          <AudioPlayer
            audioUrl={scene.audio_url}
            narrationText={`${scene.narration} ${scene.dialogue?.map((d) => `${d.speaker} says ${d.text}`).join(' ') || ''}`}
          />

          <button
            type="button"
            onClick={() => onExplainScene(scene)}
            className={`w-full py-2 px-3 rounded-lg text-xs font-bold transition-all flex items-center justify-center gap-1.5 ${
              isComic
                ? 'bg-black text-white hover:bg-amber-400 hover:text-black border-2 border-black shadow-[2px_2px_0px_#000]'
                : isStorybook
                ? 'bg-amber-950/60 hover:bg-amber-900/80 text-amber-200 border border-amber-500/30'
                : isCartoon
                ? 'bg-slate-900 text-yellow-300 hover:bg-yellow-400 hover:text-slate-900 border-2 border-slate-900'
                : 'bg-slate-900 hover:bg-slate-800 text-slate-300 hover:text-white border border-slate-800'
            }`}
          >
            <HelpCircle className="w-3.5 h-3.5" />
            <span>Explain this scene</span>
          </button>
        </div>

      </div>
    </div>
  );
}
