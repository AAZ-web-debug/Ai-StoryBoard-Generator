import React from 'react';
import { X, History, Sparkles, Trash2, Calendar, Layers, ArrowRight, BookOpen } from 'lucide-react';
import { resolveAssetUrl } from '../services/api';

export default function StoriesHistoryDrawer({
  isOpen,
  onClose,
  stories = [],
  onSelectStory,
  onDeleteStory,
}) {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 overflow-hidden bg-slate-950/70 backdrop-blur-sm flex justify-end">
      
      {/* Backdrop click */}
      <div className="fixed inset-0 cursor-pointer" onClick={onClose} />

      {/* Drawer Panel */}
      <div className="relative w-full max-w-md bg-slate-900 border-l border-slate-800 shadow-2xl z-10 flex flex-col h-full overflow-hidden">
        
        {/* Header */}
        <div className="p-5 border-b border-slate-800 flex items-center justify-between bg-slate-950/60">
          <div className="flex items-center gap-2.5">
            <div className="p-2 rounded-lg bg-brand-500/10 text-brand-400">
              <History className="w-5 h-5" />
            </div>
            <div>
              <h3 className="text-base font-bold text-white leading-tight">
                My Saved Storyboards
              </h3>
              <p className="text-[11px] text-slate-400">
                {stories.length} stories generated & saved locally
              </p>
            </div>
          </div>

          <button
            onClick={onClose}
            className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Stories List */}
        <div className="p-4 space-y-3 flex-1 overflow-y-auto">
          {stories.length === 0 ? (
            <div className="text-center py-16 space-y-3">
              <div className="w-12 h-12 rounded-xl bg-slate-800 flex items-center justify-center mx-auto text-slate-500">
                <BookOpen className="w-6 h-6" />
              </div>
              <p className="text-sm font-semibold text-slate-300">No storyboards yet</p>
              <p className="text-xs text-slate-500 max-w-xs mx-auto">
                Create your first visual storyboard above to see it preserved here.
              </p>
            </div>
          ) : (
            stories.map((s) => {
              const formattedDate = new Date(s.created_at).toLocaleDateString(undefined, {
                month: 'short',
                day: 'numeric',
                year: 'numeric'
              });

              return (
                <div
                  key={s.id}
                  onClick={() => {
                    onSelectStory(s.id);
                    onClose();
                  }}
                  className="p-3.5 rounded-xl bg-slate-950/60 border border-slate-800 hover:border-brand-500/50 transition-all cursor-pointer group shadow-sm flex flex-col justify-between space-y-3"
                >
                  <div className="flex items-start gap-3">
                    {/* Thumbnail */}
                    <div className="w-16 h-16 rounded-lg bg-slate-900 border border-slate-800 overflow-hidden shrink-0 flex items-center justify-center">
                      {s.thumbnail_url ? (
                        <img
                          src={resolveAssetUrl(s.thumbnail_url)}
                          alt={s.title}
                          className="w-full h-full object-cover"
                        />
                      ) : (
                        <Sparkles className="w-5 h-5 text-brand-400" />
                      )}
                    </div>

                    <div className="min-w-0 flex-1">
                      <div className="flex items-center gap-2 mb-1">
                        <span className="text-[10px] font-bold text-accent-cyan bg-accent-cyan/10 px-1.5 py-0.5 rounded border border-accent-cyan/20 truncate">
                          {s.learner_profile?.age_group || 'All Ages'}
                        </span>
                        <span className="text-[10px] text-slate-500 flex items-center gap-1">
                          <Layers className="w-3 h-3" />
                          {s.scenes_count} Panels
                        </span>
                      </div>

                      <h4 className="text-sm font-bold text-white truncate group-hover:text-brand-300 transition-colors">
                        {s.title}
                      </h4>
                      <p className="text-xs text-slate-400 truncate mt-0.5">
                        {s.topic}
                      </p>
                    </div>
                  </div>

                  {/* Bottom Footer: Date & Delete */}
                  <div className="pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-slate-500">
                    <span className="flex items-center gap-1">
                      <Calendar className="w-3 h-3" />
                      {formattedDate}
                    </span>

                    <div className="flex items-center gap-2">
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          if (confirm(`Delete storyboard "${s.title}"?`)) {
                            onDeleteStory(s.id);
                          }
                        }}
                        className="p-1 rounded text-slate-500 hover:text-rose-400 hover:bg-slate-800 transition-colors"
                        title="Delete Storyboard"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>

                      <span className="text-xs font-semibold text-brand-400 flex items-center gap-0.5 group-hover:translate-x-0.5 transition-transform">
                        Open <ArrowRight className="w-3 h-3" />
                      </span>
                    </div>
                  </div>

                </div>
              );
            })
          )}
        </div>

        {/* Footer */}
        <div className="p-4 border-t border-slate-800 bg-slate-950/60 text-center">
          <button
            onClick={onClose}
            className="w-full py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-bold text-white border border-slate-700 transition-colors"
          >
            Close History
          </button>
        </div>

      </div>

    </div>
  );
}
