import React, { useState } from 'react';
import { AlertTriangle, RefreshCw, ChevronDown, ChevronUp, Home } from 'lucide-react';

export default function ErrorState({
  errorMessage,
  errorDetails,
  onRetry,
  onGoHome,
}) {
  const [showDetails, setShowDetails] = useState(false);

  return (
    <div className="max-w-xl mx-auto my-16 p-8 rounded-2xl glass-panel border border-rose-500/30 text-center shadow-2xl">
      
      {/* Icon */}
      <div className="w-14 h-14 rounded-2xl bg-rose-500/10 border border-rose-500/20 text-rose-400 flex items-center justify-center mx-auto mb-5">
        <AlertTriangle className="w-7 h-7" />
      </div>

      <h3 className="text-xl font-bold text-white mb-2">
        Something went wrong while creating your story.
      </h3>

      <p className="text-sm text-slate-300 mb-6 leading-relaxed">
        {errorMessage || 'The pedagogical pipeline encountered an unexpected issue. Please try again or adjust your prompt.'}
      </p>

      {/* Action Buttons */}
      <div className="flex items-center justify-center gap-3 mb-6">
        {onRetry && (
          <button
            onClick={onRetry}
            className="flex items-center gap-2 px-5 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-500 text-white font-semibold text-xs shadow-glow transition-all active:scale-95"
          >
            <RefreshCw className="w-4 h-4" />
            <span>Try Again</span>
          </button>
        )}

        {onGoHome && (
          <button
            onClick={onGoHome}
            className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white font-semibold text-xs border border-slate-700 transition-colors"
          >
            <Home className="w-4 h-4" />
            <span>Back to Studio</span>
          </button>
        )}
      </div>

      {/* Expandable Technical Details (for development) */}
      {errorDetails && (
        <div className="text-left pt-4 border-t border-slate-800/80">
          <button
            onClick={() => setShowDetails(!showDetails)}
            className="text-xs text-slate-400 hover:text-slate-200 flex items-center gap-1 mx-auto"
          >
            <span>{showDetails ? 'Hide technical details' : 'View technical details'}</span>
            {showDetails ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
          </button>

          {showDetails && (
            <pre className="mt-3 p-3 rounded-lg bg-slate-950 text-[11px] text-rose-300 font-mono overflow-x-auto border border-rose-900/30 whitespace-pre-wrap">
              {typeof errorDetails === 'string' ? errorDetails : JSON.stringify(errorDetails, null, 2)}
            </pre>
          )}
        </div>
      )}

    </div>
  );
}
