import React, { useState } from 'react';
import { X, HelpCircle, CheckCircle2, XCircle, Award, RotateCcw, ArrowRight, Sparkles } from 'lucide-react';
import confetti from 'canvas-confetti';

export default function QuizModal({
  quiz,
  isOpen,
  onClose,
}) {
  const [currentIndex, setCurrentIndex] = useState(0);
  const [selectedAnswers, setSelectedAnswers] = useState({});
  const [showResult, setShowResult] = useState(false);

  if (!isOpen || !quiz || !quiz.questions || quiz.questions.length === 0) return null;

  const questions = quiz.questions;
  const currentQ = questions[currentIndex];
  const isLast = currentIndex === questions.length - 1;
  const hasAnsweredCurrent = selectedAnswers[currentIndex] !== undefined;

  const handleSelectOption = (optIdx) => {
    if (hasAnsweredCurrent) return; // Prevent changing after revealing
    setSelectedAnswers({
      ...selectedAnswers,
      [currentIndex]: optIdx,
    });
  };

  const handleNext = () => {
    if (isLast) {
      setShowResult(true);
      // Trigger confetti celebration
      try {
        confetti({
          particleCount: 80,
          spread: 70,
          origin: { y: 0.6 },
        });
      } catch (err) {
        console.log('Confetti effect skipped:', err);
      }
    } else {
      setCurrentIndex((prev) => prev + 1);
    }
  };

  const handleRestart = () => {
    setSelectedAnswers({});
    setCurrentIndex(0);
    setShowResult(false);
  };

  // Calculate final score
  const correctCount = Object.keys(selectedAnswers).reduce((acc, qIdx) => {
    const q = questions[qIdx];
    return acc + (selectedAnswers[qIdx] === q.correct_answer_index ? 1 : 0);
  }, 0);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 sm:p-6 bg-slate-950/85 backdrop-blur-md overflow-y-auto">
      <div className="relative w-full max-w-2xl glass-panel rounded-2xl border border-slate-800 shadow-2xl overflow-hidden flex flex-col">
        
        {/* Top Header */}
        <div className="p-5 border-b border-slate-800 bg-slate-900/60 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="p-2 rounded-lg bg-indigo-500/10 text-indigo-400">
              <HelpCircle className="w-5 h-5" />
            </div>
            <div>
              <span className="text-[10px] uppercase font-bold text-slate-400 tracking-wider">
                Concept Checkpoint
              </span>
              <h3 className="text-base font-bold text-white leading-tight">
                Test Yourself
              </h3>
            </div>
          </div>

          <button
            onClick={onClose}
            className="p-1.5 rounded-lg text-slate-400 hover:text-white hover:bg-slate-800 transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Modal Body */}
        <div className="p-6 sm:p-8">
          {!showResult ? (
            <div className="space-y-6">
              
              {/* Question Progress Tracker */}
              <div className="flex items-center justify-between text-xs text-slate-400">
                <span className="font-semibold text-brand-300">
                  Question {currentIndex + 1} of {questions.length}
                </span>
                <span className="text-[11px] bg-slate-800 px-2 py-0.5 rounded text-slate-300">
                  {currentQ.concept_tested}
                </span>
              </div>

              {/* Progress Dots */}
              <div className="w-full bg-slate-900 h-1.5 rounded-full overflow-hidden">
                <div
                  className="bg-brand-500 h-full rounded-full transition-all duration-300"
                  style={{ width: `${((currentIndex + 1) / questions.length) * 100}%` }}
                />
              </div>

              {/* Question Headline */}
              <h4 className="text-lg sm:text-xl font-bold text-white leading-snug">
                {currentQ.question}
              </h4>

              {/* Options List */}
              <div className="space-y-2.5">
                {currentQ.options.map((opt, idx) => {
                  const isSelected = selectedAnswers[currentIndex] === idx;
                  const isCorrect = idx === currentQ.correct_answer_index;

                  let style = 'bg-slate-900/80 border-slate-800 text-slate-200 hover:bg-slate-800/90 hover:border-slate-700';

                  if (hasAnsweredCurrent) {
                    if (isCorrect) {
                      style = 'bg-emerald-500/20 border-emerald-500 text-emerald-100 ring-1 ring-emerald-500/50';
                    } else if (isSelected) {
                      style = 'bg-rose-500/20 border-rose-500 text-rose-100 ring-1 ring-rose-500/50';
                    } else {
                      style = 'bg-slate-900/40 border-slate-800/60 text-slate-500 opacity-60';
                    }
                  }

                  return (
                    <button
                      key={idx}
                      onClick={() => handleSelectOption(idx)}
                      disabled={hasAnsweredCurrent}
                      className={`w-full p-4 rounded-xl text-left border transition-all flex items-start justify-between gap-3 ${style}`}
                    >
                      <div className="flex items-start gap-3">
                        <span className="w-6 h-6 rounded-lg bg-slate-800 border border-slate-700 flex items-center justify-center text-xs font-bold shrink-0 mt-0.5">
                          {String.fromCharCode(65 + idx)}
                        </span>
                        <span className="text-sm font-medium leading-relaxed">{opt}</span>
                      </div>

                      {hasAnsweredCurrent && isCorrect && (
                        <CheckCircle2 className="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />
                      )}
                      {hasAnsweredCurrent && isSelected && !isCorrect && (
                        <XCircle className="w-5 h-5 text-rose-400 shrink-0 mt-0.5" />
                      )}
                    </button>
                  );
                })}
              </div>

              {/* Educational Explanation Box (Revealed after answering) */}
              {hasAnsweredCurrent && (
                <div className="p-4 rounded-xl bg-slate-900/90 border border-slate-800 space-y-1.5 animate-fadeIn">
                  <span className="text-[11px] font-bold uppercase tracking-wider text-accent-cyan flex items-center gap-1.5">
                    <Sparkles className="w-3.5 h-3.5" />
                    <span>Explanation</span>
                  </span>
                  <p className="text-xs text-slate-300 leading-relaxed">
                    {currentQ.explanation}
                  </p>
                </div>
              )}

              {/* Next Button */}
              {hasAnsweredCurrent && (
                <div className="pt-2 flex justify-end">
                  <button
                    onClick={handleNext}
                    className="flex items-center gap-2 px-6 py-3 rounded-xl bg-brand-600 hover:bg-brand-500 text-white text-xs font-bold shadow-glow transition-all"
                  >
                    <span>{isLast ? 'See Results' : 'Next Question'}</span>
                    <ArrowRight className="w-4 h-4" />
                  </button>
                </div>
              )}

            </div>
          ) : (
            /* Results Screen */
            <div className="text-center py-6 space-y-6">
              <div className="w-16 h-16 rounded-2xl bg-gradient-to-tr from-brand-600 to-accent-cyan p-1 mx-auto shadow-glow flex items-center justify-center">
                <div className="w-full h-full bg-slate-950 rounded-[14px] flex items-center justify-center">
                  <Award className="w-8 h-8 text-brand-400" />
                </div>
              </div>

              <div>
                <h4 className="text-2xl font-extrabold text-white">Quiz Completed!</h4>
                <p className="text-sm text-slate-400 mt-1">
                  You scored <span className="text-brand-300 font-bold">{correctCount}</span> out of <span className="text-white font-bold">{questions.length}</span> correct
                </p>
              </div>

              <div className="p-4 rounded-xl bg-slate-900/70 border border-slate-800 max-w-sm mx-auto text-xs text-slate-300">
                {correctCount === questions.length ? (
                  <p className="text-emerald-300 font-semibold">
                    🎉 Outstanding! You mastered all the core concepts in this story!
                  </p>
                ) : correctCount >= questions.length / 2 ? (
                  <p className="text-brand-300 font-semibold">
                    👍 Great effort! You grasped the essential mechanisms well.
                  </p>
                ) : (
                  <p className="text-slate-300">
                    💡 Good practice! Review the storyboard panels and try again to reinforce the principles.
                  </p>
                )}
              </div>

              <div className="flex items-center justify-center gap-3 pt-4">
                <button
                  onClick={handleRestart}
                  className="flex items-center gap-2 px-5 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white text-xs font-bold border border-slate-700 transition-colors"
                >
                  <RotateCcw className="w-4 h-4" />
                  <span>Try Again</span>
                </button>

                <button
                  onClick={onClose}
                  className="px-6 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-500 text-white text-xs font-bold shadow-glow transition-colors"
                >
                  Done
                </button>
              </div>

            </div>
          )}
        </div>

      </div>
    </div>
  );
}
