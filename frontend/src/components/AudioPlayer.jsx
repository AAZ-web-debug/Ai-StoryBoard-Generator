import React, { useState, useRef, useEffect } from 'react';
import { Play, Pause, RotateCcw, VolumeX, Sparkles, Mic } from 'lucide-react';
import { resolveAssetUrl } from '../services/api';

export default function AudioPlayer({
  audioUrl,
  narrationText = '',
  autoPlay = false,
  forceMode = null, // Optional testing override: 'openai' | 'webspeech' | 'unavailable'
  onEnded,
  onPlayStateChange,
}) {
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [playbackRate, setPlaybackRate] = useState(1);
  const [audioLoadFailed, setAudioLoadFailed] = useState(false);

  const audioRef = useRef(null);
  const timerRef = useRef(null);
  const startTimeRef = useRef(null);
  const pauseTimeRef = useRef(0);
  const speechUtteranceRef = useRef(null);

  // Estimate duration for Web Speech mode based on word count (~2.3 words/sec at 1x)
  const calculateEstimatedDuration = (text, rate = 1) => {
    if (!text || text.trim().length === 0) return 5;
    const words = text.trim().split(/\s+/).length;
    const rawSeconds = Math.max(3.0, words / (2.3 * rate));
    return parseFloat(rawSeconds.toFixed(1));
  };

  // Determine active audio mode
  const hasServerAudio = Boolean(audioUrl && audioUrl.trim().length > 0 && !audioLoadFailed);
  const isWebSpeechSupported = typeof window !== 'undefined' && 'speechSynthesis' in window;

  let activeMode = 'unavailable';
  if (forceMode) {
    activeMode = forceMode;
  } else if (hasServerAudio) {
    activeMode = 'openai';
  } else if (isWebSpeechSupported) {
    activeMode = 'webspeech';
  } else {
    activeMode = 'unavailable';
  }

  const currentDuration = duration || calculateEstimatedDuration(narrationText, playbackRate);

  // Clean up on unmount or mode change
  useEffect(() => {
    setIsPlaying(false);
    setCurrentTime(0);
    pauseTimeRef.current = 0;
    clearPlaybackTimer();

    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }

    if (audioRef.current) {
      audioRef.current.pause();
      audioRef.current.currentTime = 0;
    }

    if (autoPlay && activeMode !== 'unavailable') {
      setTimeout(() => {
        handlePlay();
      }, 100);
    }

    return () => {
      clearPlaybackTimer();
      if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
      }
    };
  }, [narrationText, audioUrl, autoPlay, activeMode]);

  const clearPlaybackTimer = () => {
    if (timerRef.current) {
      clearInterval(timerRef.current);
      timerRef.current = null;
    }
  };

  const handlePlay = () => {
    if (activeMode === 'unavailable') return;

    if (activeMode === 'openai' && audioRef.current) {
      audioRef.current.playbackRate = playbackRate;
      audioRef.current.play().then(() => {
        setIsPlaying(true);
        if (onPlayStateChange) onPlayStateChange(true);
      }).catch((err) => {
        console.warn('Audio element play failed, falling back to Web Speech:', err);
        setAudioLoadFailed(true);
      });
      return;
    }

    if (activeMode === 'webspeech' && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();

      const cleanText = narrationText
        .replace(/MEANWHILE.*?:/gi, '')
        .replace(/KABOOM!/gi, 'Kaboom!')
        .replace(/WHOOSH!/gi, 'Whoosh!')
        .replace(/\[.*?\]/g, '');

      const utterance = new SpeechSynthesisUtterance(cleanText);
      utterance.rate = Math.min(1.5, Math.max(0.8, playbackRate));
      utterance.pitch = 1.05;

      const voices = window.speechSynthesis.getVoices();
      const naturalVoice = voices.find(v => (v.name.includes('Natural') || v.name.includes('Google') || v.name.includes('Samantha') || v.lang.startsWith('en')));
      if (naturalVoice) utterance.voice = naturalVoice;

      utterance.onend = () => {
        finishPlayback();
      };
      utterance.onerror = (e) => {
        console.warn('Speech synthesis error:', e);
        finishPlayback();
      };

      speechUtteranceRef.current = utterance;
      window.speechSynthesis.speak(utterance);

      const totalDuration = calculateEstimatedDuration(narrationText, playbackRate);
      setDuration(totalDuration);
      setIsPlaying(true);
      if (onPlayStateChange) onPlayStateChange(true);

      startTimeRef.current = Date.now() - (pauseTimeRef.current * 1000);

      clearPlaybackTimer();
      timerRef.current = setInterval(() => {
        const elapsed = (Date.now() - startTimeRef.current) / 1000;
        if (elapsed >= totalDuration) {
          finishPlayback();
        } else {
          setCurrentTime(parseFloat(elapsed.toFixed(1)));
        }
      }, 50);
    }
  };

  const handlePause = () => {
    clearPlaybackTimer();
    pauseTimeRef.current = currentTime;

    if (activeMode === 'openai' && audioRef.current) {
      audioRef.current.pause();
    } else if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }

    setIsPlaying(false);
    if (onPlayStateChange) onPlayStateChange(false);
  };

  const finishPlayback = () => {
    clearPlaybackTimer();
    setCurrentTime(currentDuration);
    setIsPlaying(false);
    pauseTimeRef.current = 0;
    if (onPlayStateChange) onPlayStateChange(false);
    if (onEnded) onEnded();
  };

  const togglePlay = (e) => {
    e.stopPropagation();
    if (isPlaying) {
      handlePause();
    } else {
      if (currentTime >= currentDuration - 0.2) {
        setCurrentTime(0);
        pauseTimeRef.current = 0;
      }
      handlePlay();
    }
  };

  const handleRestart = (e) => {
    e.stopPropagation();
    handlePause();
    setCurrentTime(0);
    pauseTimeRef.current = 0;
    setTimeout(() => {
      handlePlay();
    }, 50);
  };

  const handleSeek = (e) => {
    e.stopPropagation();
    const seekTime = parseFloat(e.target.value);
    setCurrentTime(seekTime);
    pauseTimeRef.current = seekTime;

    if (activeMode === 'openai' && audioRef.current) {
      audioRef.current.currentTime = seekTime;
    } else if (isPlaying) {
      handlePause();
      setTimeout(() => {
        handlePlay();
      }, 50);
    }
  };

  const cycleSpeed = (e) => {
    e.stopPropagation();
    const nextRate = playbackRate === 1 ? 1.25 : playbackRate === 1.25 ? 1.5 : 1;
    setPlaybackRate(nextRate);

    if (activeMode === 'openai' && audioRef.current) {
      audioRef.current.playbackRate = nextRate;
    } else if (isPlaying) {
      handlePause();
    }
  };

  const formatTime = (secs) => {
    if (isNaN(secs) || secs === 0) return '0:00';
    const m = Math.floor(secs / 60);
    const s = Math.floor(secs % 60);
    return `${m}:${s < 10 ? '0' : ''}${s}`;
  };

  // State 3: Graceful Unavailable UI
  if (activeMode === 'unavailable') {
    return (
      <div className="flex items-center justify-between p-2 px-3 rounded-xl bg-slate-900/60 border border-slate-800 text-slate-400 text-xs select-none">
        <div className="flex items-center gap-2">
          <VolumeX className="w-3.5 h-3.5 text-slate-500 shrink-0" />
          <span className="text-[11px] font-medium text-slate-400">Narration unavailable</span>
        </div>
        <span className="text-[9px] uppercase tracking-wider font-mono text-slate-500 bg-slate-800/80 px-2 py-0.5 rounded border border-slate-700/50">
          Text Only
        </span>
      </div>
    );
  }

  const progressPercent = currentDuration > 0 ? Math.min(100, (currentTime / currentDuration) * 100) : 0;

  return (
    <div className="flex flex-col gap-1.5 p-2 rounded-xl bg-slate-900/90 border border-slate-800/90 shadow-inner select-none">
      
      {/* HTML5 Audio element for OpenAI TTS mode */}
      {hasServerAudio && (
        <audio
          ref={audioRef}
          src={resolveAssetUrl(audioUrl)}
          onTimeUpdate={() => {
            if (audioRef.current) {
              setCurrentTime(audioRef.current.currentTime);
              setDuration(audioRef.current.duration || currentDuration);
            }
          }}
          onEnded={finishPlayback}
          onError={() => setAudioLoadFailed(true)}
          preload="metadata"
        />
      )}

      {/* Mode Status Header Bar */}
      <div className="flex items-center justify-between px-1 text-[10px]">
        <div className="flex items-center gap-1.5">
          {activeMode === 'openai' ? (
            <span className="inline-flex items-center gap-1 font-semibold text-amber-400 bg-amber-500/10 px-2 py-0.5 rounded border border-amber-500/20">
              <Sparkles className="w-2.5 h-2.5 text-amber-400" />
              <span>AI Voiceover (HD)</span>
            </span>
          ) : (
            <span className="inline-flex items-center gap-1 font-semibold text-cyan-400 bg-cyan-500/10 px-2 py-0.5 rounded border border-cyan-500/20">
              <Mic className="w-2.5 h-2.5 text-cyan-400" />
              <span>Web Speech (Browser Fallback)</span>
            </span>
          )}
        </div>

        <span className="text-slate-400 font-mono">
          {formatTime(currentTime)} / {formatTime(currentDuration)}
        </span>
      </div>

      {/* Player Controls Bar */}
      <div className="flex items-center gap-2">
        {/* Play/Pause Button */}
        <button
          type="button"
          onClick={togglePlay}
          className="w-8 h-8 rounded-lg bg-brand-600 hover:bg-brand-500 text-white flex items-center justify-center transition-transform active:scale-95 shadow-sm shrink-0"
          title={isPlaying ? 'Pause Narration' : 'Play Narration'}
        >
          {isPlaying ? <Pause className="w-4 h-4 fill-white" /> : <Play className="w-4 h-4 fill-white ml-0.5" />}
        </button>

        {/* Replay Button */}
        <button
          type="button"
          onClick={handleRestart}
          className="w-7 h-7 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 flex items-center justify-center transition-colors shrink-0"
          title="Replay from start"
        >
          <RotateCcw className="w-3.5 h-3.5" />
        </button>

        {/* Animated Soundwave Equalizer Indicator when playing */}
        {isPlaying && (
          <div className="hidden sm:flex items-center gap-0.5 h-4 px-1 shrink-0" title="Audio playing">
            <span className="w-1 bg-accent-cyan rounded-full animate-[bounce_0.6s_ease-in-out_infinite]" style={{ height: '70%' }} />
            <span className="w-1 bg-brand-400 rounded-full animate-[bounce_0.8s_ease-in-out_infinite]" style={{ height: '100%' }} />
            <span className="w-1 bg-indigo-400 rounded-full animate-[bounce_0.5s_ease-in-out_infinite]" style={{ height: '50%' }} />
            <span className="w-1 bg-accent-cyan rounded-full animate-[bounce_0.7s_ease-in-out_infinite]" style={{ height: '85%' }} />
          </div>
        )}

        {/* Progress Timeline Slider */}
        <div className="flex-1 flex items-center gap-2 min-w-0">
          <div className="relative w-full flex items-center">
            <input
              type="range"
              min="0"
              max={currentDuration || 10}
              step="0.1"
              value={currentTime}
              onChange={handleSeek}
              className="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-brand-400 z-10"
            />
            {/* Active progress fill bar behind slider */}
            <div
              className="absolute left-0 top-1/2 -translate-y-1/2 h-1.5 bg-gradient-to-r from-brand-500 to-accent-cyan rounded-lg pointer-events-none transition-all duration-75"
              style={{ width: `${progressPercent}%` }}
            />
          </div>
        </div>

        {/* Speed Selector */}
        <button
          type="button"
          onClick={cycleSpeed}
          className="text-[10px] font-bold px-1.5 py-0.5 rounded bg-slate-800 text-slate-300 hover:text-white border border-slate-700 shrink-0"
          title="Playback Speed"
        >
          {playbackRate}x
        </button>
      </div>
    </div>
  );
}
