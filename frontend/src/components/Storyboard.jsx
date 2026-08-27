import React, { useState } from 'react';
import {
  Play, Download, HelpCircle, Layers, ArrowLeft
} from 'lucide-react';
import SceneCard from './SceneCard';
import CharacterGallery from './CharacterGallery';
import LearningObjectives from './LearningObjectives';
import LearningSummary from './LearningSummary';
import SceneDetailModal from './SceneDetailModal';
import ExplainSceneDrawer from './ExplainSceneDrawer';
import StoryModePlayer from './StoryModePlayer';
import QuizModal from './QuizModal';
import { api } from '../services/api';

export default function Storyboard({
  story,
  onBackToCreate,
  onRefreshStory,
}) {
  const [selectedScene, setSelectedScene] = useState(null);
  const [explainScene, setExplainScene] = useState(null);
  const [isStoryModeOpen, setIsStoryModeOpen] = useState(false);
  const [isQuizOpen, setIsQuizOpen] = useState(false);
  const [quizData, setQuizData] = useState(null);
  const [isDownloadingPdf, setIsDownloadingPdf] = useState(false);
  const [isFetchingQuiz, setIsFetchingQuiz] = useState(false);

  if (!story) return null;

  const handleOpenQuiz = async () => {
    setIsFetchingQuiz(true);
    try {
      const quiz = await api.getQuiz(story.id);
      setQuizData(quiz);
      setIsQuizOpen(true);
    } catch (err) {
      alert('Failed to load quiz: ' + err.message);
    } finally {
      setIsFetchingQuiz(false);
    }
  };

  const handleDownloadPdf = async () => {
    setIsDownloadingPdf(true);
    try {
      const pdfUrl = api.getPdfUrl(story.id);
      // Open or trigger download
      const link = document.createElement('a');
      link.href = pdfUrl;
      link.download = `${story.title.replace(/\s+/g, '_').toLowerCase()}_storyboard.pdf`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    } catch (err) {
      alert('Failed to download PDF: ' + err.message);
    } finally {
      setIsDownloadingPdf(false);
    }
  };

  const handleRetryImage = async (sceneNumber) => {
    try {
      await api.retrySceneImage(story.id, sceneNumber);
      if (onRefreshStory) onRefreshStory(story.id);
    } catch (err) {
      alert(`Error retrying visual: ${err.message}`);
    }
  };

  const handleRetryAudio = async (sceneNumber) => {
    try {
      await api.retrySceneAudio(story.id, sceneNumber);
      if (onRefreshStory) onRefreshStory(story.id);
    } catch (err) {
      alert(`Error retrying audio: ${err.message}`);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 animate-fadeIn">
      
      {/* Back to Studio Navigation Bar */}
      <div className="flex flex-wrap items-center justify-between gap-4 pb-6 mb-8 border-b border-slate-800/80">
        <button
          onClick={onBackToCreate}
          className="flex items-center gap-2 text-xs font-semibold text-slate-400 hover:text-white transition-colors bg-slate-900/80 hover:bg-slate-800 px-3.5 py-2 rounded-xl border border-slate-800"
        >
          <ArrowLeft className="w-4 h-4" />
          <span>Create Another Storyboard</span>
        </button>

        {/* Action Button Bar */}
        <div className="flex flex-wrap items-center gap-2.5">
          {/* Play Story Mode */}
          <button
            id="play-story-mode-btn"
            onClick={() => setIsStoryModeOpen(true)}
            className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-gradient-to-r from-brand-600 to-indigo-600 hover:from-brand-500 hover:to-indigo-500 text-white font-bold text-xs shadow-glow transition-all active:scale-95"
          >
            <Play className="w-4 h-4 fill-white" />
            <span>Play Story</span>
          </button>

          {/* Test Yourself Quiz */}
          <button
            id="quiz-modal-btn"
            onClick={handleOpenQuiz}
            disabled={isFetchingQuiz}
            className="flex items-center gap-2 px-3.5 py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 text-slate-200 hover:text-white font-semibold text-xs border border-slate-800 hover:border-slate-700 transition-all"
          >
            <HelpCircle className="w-4 h-4 text-indigo-400" />
            <span>{isFetchingQuiz ? 'Loading Quiz...' : 'Test Yourself'}</span>
          </button>

          {/* Download PDF */}
          <button
            id="download-pdf-btn"
            onClick={handleDownloadPdf}
            disabled={isDownloadingPdf}
            className="flex items-center gap-2 px-3.5 py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 text-slate-200 hover:text-white font-semibold text-xs border border-slate-800 hover:border-slate-700 transition-all"
          >
            <Download className="w-4 h-4 text-accent-cyan" />
            <span>{isDownloadingPdf ? 'Generating PDF...' : 'Download PDF'}</span>
          </button>
        </div>
      </div>

      {/* Story Header Hero Card */}
      <div className="p-6 sm:p-8 rounded-2xl glass-panel border border-brand-500/20 shadow-glow mb-10 relative overflow-hidden">
        <div className="absolute top-0 right-0 w-80 h-80 bg-brand-600/10 rounded-full blur-3xl pointer-events-none -z-10" />

        <div className="flex flex-wrap items-center gap-2.5 mb-3">
          <span className="text-xs font-bold text-brand-300 bg-brand-500/15 px-3 py-1 rounded-full border border-brand-500/30">
            {story.learner_profile?.age_group || 'All Ages'}
          </span>
          <span className="text-xs font-semibold text-accent-emerald bg-accent-emerald/10 px-2.5 py-1 rounded-full border border-accent-emerald/20">
            {story.learner_profile?.difficulty || 'Beginner'} Level
          </span>
          <span className="text-xs font-semibold text-accent-amber bg-accent-amber/10 px-2.5 py-1 rounded-full border border-accent-amber/20">
            {story.learner_profile?.visual_style || 'Educational Comic'}
          </span>
          <span className="text-xs text-slate-400 ml-auto flex items-center gap-1">
            <Layers className="w-3.5 h-3.5" />
            {story.scenes?.length || 0} Panels
          </span>
        </div>

        <h1 className="text-3xl sm:text-4xl font-extrabold text-white tracking-tight leading-tight mb-3">
          {story.title}
        </h1>

        <p className="text-sm sm:text-base text-slate-300 max-w-3xl leading-relaxed">
          {story.summary}
        </p>
      </div>

      {/* Character Bible Gallery */}
      <CharacterGallery characters={story.characters} />

      {/* Learning Objectives Breakdown */}
      <LearningObjectives objectives={story.learning_objectives} />

      {/* Comic Storyboard Panels Grid */}
      <div className="mb-12">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-2">
            <div className="p-1.5 rounded-lg bg-accent-cyan/10 text-accent-cyan">
              <Layers className="w-4 h-4" />
            </div>
            <h3 className="text-sm font-bold uppercase tracking-wider text-slate-300">
              Interactive Storyboard Panels
            </h3>
          </div>
          <span className="text-xs text-slate-500">
            Click any panel to enlarge • Listen to narration voiceover
          </span>
        </div>

        {/* 2-Column / 3-Column Responsive Editorial Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {story.scenes?.map((scene, idx) => (
            <SceneCard
              key={scene.scene_number}
              scene={scene}
              totalScenes={story.scenes.length}
              visualStyle={story.learner_profile?.visual_style || 'Educational Comic'}
              onOpenDetail={(sc) => setSelectedScene(sc)}
              onExplainScene={(sc) => setExplainScene(sc)}
              onRetryImage={handleRetryImage}
              onRetryAudio={handleRetryAudio}
              isHeroLayout={idx === 0 && story.scenes.length % 2 !== 0}
            />
          ))}
        </div>
      </div>

      {/* "What You Learned" Educational Summary Card */}
      <LearningSummary
        summaryList={story.learning_summary}
        storyTitle={story.title}
        onOpenQuiz={handleOpenQuiz}
        onDownloadPdf={handleDownloadPdf}
      />

      {/* Modals & Drawers */}
      {selectedScene && (
        <SceneDetailModal
          scene={selectedScene}
          allScenes={story.scenes}
          onClose={() => setSelectedScene(null)}
          onNavigate={(sc) => setSelectedScene(sc)}
        />
      )}

      {explainScene && (
        <ExplainSceneDrawer
          scene={explainScene}
          isOpen={!!explainScene}
          onClose={() => setExplainScene(null)}
        />
      )}

      {isStoryModeOpen && (
        <StoryModePlayer
          story={story}
          isOpen={isStoryModeOpen}
          onClose={() => setIsStoryModeOpen(false)}
        />
      )}

      {isQuizOpen && quizData && (
        <QuizModal
          quiz={quizData}
          isOpen={isQuizOpen}
          onClose={() => setIsQuizOpen(false)}
        />
      )}

    </div>
  );
}
