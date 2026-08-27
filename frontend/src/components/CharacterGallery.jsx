import React from 'react';
import { Users, Award } from 'lucide-react';

export default function CharacterGallery({ characters = [] }) {
  if (!characters || characters.length === 0) return null;

  return (
    <div className="mb-10">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-2">
          <div className="p-1.5 rounded-lg bg-brand-500/10 text-brand-400">
            <Users className="w-4 h-4" />
          </div>
          <h3 className="text-sm font-bold uppercase tracking-wider text-slate-300">
            Character Bible & Pedagogical Guides
          </h3>
        </div>
        <span className="text-[11px] text-slate-500">
          Visual continuity tokens maintained across all scene prompts
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {characters.map((char) => (
          <div
            key={char.id || char.name}
            className="p-4 rounded-xl glass-card border border-slate-800 hover:border-brand-500/40 transition-all flex flex-col justify-between shadow-subtle group"
          >
            <div>
              {/* Header: Name, Role & Color dots */}
              <div className="flex items-start justify-between gap-2 mb-2.5">
                <div>
                  <h4 className="text-base font-bold text-white group-hover:text-brand-300 transition-colors">
                    {char.name}
                  </h4>
                  <span className="inline-block text-[11px] font-semibold text-accent-cyan bg-accent-cyan/10 px-2 py-0.5 rounded-md border border-accent-cyan/20 mt-0.5">
                    {char.role}
                  </span>
                </div>

                {/* Color Palette swatches */}
                {char.color_palette && char.color_palette.length > 0 && (
                  <div className="flex items-center gap-1 bg-slate-900/80 p-1.5 rounded-lg border border-slate-800">
                    {char.color_palette.map((color, idx) => (
                      <span
                        key={idx}
                        className="w-3 h-3 rounded-full border border-white/20 shadow-sm"
                        style={{ backgroundColor: color }}
                        title={color}
                      />
                    ))}
                  </div>
                )}
              </div>

              {/* Personality & Appearance */}
              <div className="space-y-1.5 text-xs text-slate-300 mb-3">
                <p>
                  <span className="text-slate-500 font-semibold">Personality:</span> {char.personality}
                </p>
                <p>
                  <span className="text-slate-500 font-semibold">Appearance:</span> {char.appearance}
                </p>
                {char.clothing && (
                  <p>
                    <span className="text-slate-500 font-semibold">Attire:</span> {char.clothing}
                  </p>
                )}
              </div>
            </div>

            {/* Teaching Role Pill */}
            <div className="pt-2.5 border-t border-slate-800/80">
              <div className="flex items-start gap-1.5 text-[11px] text-brand-300 bg-brand-500/10 p-2 rounded-lg border border-brand-500/20">
                <Award className="w-3.5 h-3.5 shrink-0 mt-0.5 text-brand-400" />
                <div>
                  <span className="font-bold text-slate-200">Teaching Role: </span>
                  <span>{char.teaching_role}</span>
                </div>
              </div>
            </div>

          </div>
        ))}
      </div>
    </div>
  );
}
