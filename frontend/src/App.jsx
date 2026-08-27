import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import Hero from './components/Hero';
import TopicForm from './components/TopicForm';
import GenerationProgress from './components/GenerationProgress';
import Storyboard from './components/Storyboard';
import StoriesHistoryDrawer from './components/StoriesHistoryDrawer';
import ErrorState from './components/ErrorState';
import { api } from './services/api';
import { EXAMPLE_PRESETS } from './components/ExampleTopics';

export default function App() {
  const [activeView, setActiveView] = useState('create'); // 'create' | 'generating' | 'storyboard' | 'error'
  const [formData, setFormData] = useState({
    topic: '',
    age_group: 'Ages 9–12',
    difficulty: 'Beginner',
    visual_style: 'Educational Comic',
    scenes_count: 6,
    learning_goal: '',
  });

  const [currentStory, setCurrentStory] = useState(null);
  const [generationStatus, setGenerationStatus] = useState(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [savedStories, setSavedStories] = useState([]);
  const [isHistoryDrawerOpen, setIsHistoryDrawerOpen] = useState(false);
  const [errorMessage, setErrorMessage] = useState('');
  const [errorDetails, setErrorDetails] = useState(null);

  // Load saved stories on mount
  useEffect(() => {
    loadSavedStories();
  }, []);

  const loadSavedStories = async () => {
    try {
      const list = await api.listStories();
      setSavedStories(list || []);
    } catch (err) {
      console.warn('Could not fetch saved stories:', err);
    }
  };

  const handleStartCreating = () => {
    setActiveView('create');
    const el = document.getElementById('create-studio');
    if (el) {
      el.scrollIntoView({ behavior: 'smooth' });
    }
  };

  const handleSeeExample = async () => {
    const photoPreset = EXAMPLE_PRESETS[0]; // Photosynthesis preset
    const newForm = {
      topic: photoPreset.topic,
      age_group: photoPreset.age_group,
      difficulty: photoPreset.difficulty,
      visual_style: photoPreset.visual_style,
      scenes_count: photoPreset.scenes_count,
      learning_goal: photoPreset.learning_goal,
    };
    setFormData(newForm);
    await startStoryGeneration(newForm);
  };

  const handleFormSubmit = async (e) => {
    if (e) e.preventDefault();
    if (!formData.topic.trim()) return;
    await startStoryGeneration(formData);
  };

  const startStoryGeneration = async (data) => {
    setIsGenerating(true);
    setActiveView('generating');
    setErrorMessage('');
    setErrorDetails(null);

    // Initial status
    setGenerationStatus({
      stage: 'analyzing',
      progress_percent: 15,
      current_step_label: '01 — Understanding the concept',
      completed_steps: []
    });

    try {
      const payload = {
        topic: data.topic.trim(),
        learner_profile: {
          age_group: data.age_group,
          difficulty: data.difficulty,
          visual_style: data.visual_style,
          scenes_count: data.scenes_count,
          learning_goal: data.learning_goal || null,
        }
      };

      const story = await api.generateStory(payload);
      
      if (!story || !story.id) {
        throw new Error('Server returned an invalid story object.');
      }

      setCurrentStory(story);
      setGenerationStatus(story.status);
      setActiveView('storyboard');
      loadSavedStories(); // Refresh history
    } catch (err) {
      console.error('Story generation failed:', err);
      setErrorMessage(err.message || 'Generation pipeline encountered an issue.');
      setErrorDetails(err);
      setActiveView('error');
    } finally {
      setIsGenerating(false);
    }
  };

  const handleSelectStory = async (storyId) => {
    try {
      const story = await api.getStory(storyId);
      if (story) {
        setCurrentStory(story);
        setActiveView('storyboard');
      }
    } catch (err) {
      alert('Could not open story: ' + err.message);
    }
  };

  const handleDeleteStory = async (storyId) => {
    try {
      await api.deleteStory(storyId);
      if (currentStory && currentStory.id === storyId) {
        setCurrentStory(null);
        setActiveView('create');
      }
      loadSavedStories();
    } catch (err) {
      alert('Could not delete story: ' + err.message);
    }
  };

  const handleRefreshStory = async (storyId) => {
    try {
      const refreshed = await api.getStory(storyId);
      if (refreshed) {
        setCurrentStory(refreshed);
      }
    } catch (err) {
      console.error('Could not refresh story:', err);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100 flex flex-col justify-between selection:bg-brand-500 selection:text-white">
      
      {/* Top Brand Header */}
      <Header
        onCreateNew={() => {
          setActiveView('create');
          window.scrollTo({ top: 0, behavior: 'smooth' });
        }}
        onOpenHistory={() => setIsHistoryDrawerOpen(true)}
        storyCount={savedStories.length}
        currentStory={currentStory}
      />

      {/* Main View Router */}
      <main className="flex-1">
        {activeView === 'create' && (
          <div className="animate-fadeIn">
            <Hero
              onStartCreating={handleStartCreating}
              onSeeExample={handleSeeExample}
            />
            <TopicForm
              formData={formData}
              setFormData={setFormData}
              onSubmit={handleFormSubmit}
              isGenerating={isGenerating}
            />
          </div>
        )}

        {activeView === 'generating' && (
          <GenerationProgress
            currentStatus={generationStatus}
            topic={formData.topic}
          />
        )}

        {activeView === 'storyboard' && currentStory && (
          <Storyboard
            story={currentStory}
            onBackToCreate={() => setActiveView('create')}
            onRefreshStory={handleRefreshStory}
          />
        )}

        {activeView === 'error' && (
          <ErrorState
            errorMessage={errorMessage}
            errorDetails={errorDetails}
            onRetry={() => startStoryGeneration(formData)}
            onGoHome={() => setActiveView('create')}
          />
        )}
      </main>

      {/* Slide-over Stories History Drawer */}
      <StoriesHistoryDrawer
        isOpen={isHistoryDrawerOpen}
        onClose={() => setIsHistoryDrawerOpen(false)}
        stories={savedStories}
        onSelectStory={handleSelectStory}
        onDeleteStory={handleDeleteStory}
      />

      {/* Clean Footer */}
      <footer className="border-t border-slate-800/80 py-8 px-4 sm:px-6 lg:px-8 text-center text-xs text-slate-500">
        <div className="max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2 font-display font-semibold text-slate-400">
            <span>StoryboardAI</span>
            <span>•</span>
            <span className="text-[11px] font-normal text-slate-500">Turn any concept into an adaptive visual story</span>
          </div>

          <div className="flex items-center gap-4 text-[11px]">
            <span>FastAPI + React + OpenAI GenAI</span>
            <span>•</span>
            <span>Adaptive Pedagogical Architecture</span>
          </div>
        </div>
      </footer>

    </div>
  );
}
