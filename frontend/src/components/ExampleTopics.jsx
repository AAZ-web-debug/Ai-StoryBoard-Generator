import React from 'react';
import { Sparkles, Leaf, Cpu, Droplets, Zap, Dna, ArrowUpDown, ShieldCheck } from 'lucide-react';

export const EXAMPLE_PRESETS = [
  {
    title: 'Photosynthesis',
    topic: 'How does photosynthesis work?',
    age_group: 'Ages 9–12',
    difficulty: 'Beginner',
    visual_style: 'Educational Comic',
    scenes_count: 6,
    learning_goal: 'Understand how plants turn sunlight, water, and CO2 into sugar and oxygen.',
    icon: Leaf,
    color: 'from-emerald-500/20 to-teal-500/10 text-emerald-400 border-emerald-500/30'
  },
  {
    title: 'Neural Networks',
    topic: 'Explain how neural networks learn patterns and make predictions.',
    age_group: 'Ages 13–15',
    difficulty: 'Intermediate',
    visual_style: 'Educational Comic',
    scenes_count: 6,
    learning_goal: 'Discover how weights, activation sparks, and backpropagation train an AI.',
    icon: Cpu,
    color: 'from-cyan-500/20 to-blue-500/10 text-cyan-400 border-cyan-500/30'
  },
  {
    title: 'Water Cycle',
    topic: 'How does the water cycle travel from oceans to clouds and back?',
    age_group: 'Ages 6–8',
    difficulty: 'Beginner',
    visual_style: 'Storybook',
    scenes_count: 5,
    learning_goal: 'Follow a water droplet through evaporation, condensation, and precipitation.',
    icon: Droplets,
    color: 'from-blue-500/20 to-sky-500/10 text-sky-400 border-sky-500/30'
  },
  {
    title: "Newton's Laws",
    topic: "Explain Newton's Three Laws of Motion with real examples.",
    age_group: 'Ages 13–15',
    difficulty: 'Intermediate',
    visual_style: 'Cartoon',
    scenes_count: 6,
    learning_goal: 'Understand inertia, F=ma, and equal-and-opposite reaction forces.',
    icon: Zap,
    color: 'from-amber-500/20 to-orange-500/10 text-amber-400 border-amber-500/30'
  },
  {
    title: 'DNA Replication',
    topic: 'How does DNA unzips and replicates inside living cells?',
    age_group: 'Ages 16–18',
    difficulty: 'Advanced',
    visual_style: 'Minimal Illustration',
    scenes_count: 6,
    learning_goal: 'Examine helicase, DNA polymerase, and complementary base pairing.',
    icon: Dna,
    color: 'from-purple-500/20 to-pink-500/10 text-purple-400 border-purple-500/30'
  },
  {
    title: 'Sorting Algorithms',
    topic: 'How does QuickSort divide and conquer an unsorted array?',
    age_group: 'College',
    difficulty: 'Intermediate',
    visual_style: 'Educational Comic',
    scenes_count: 6,
    learning_goal: 'Visualize pivot selection, partitioning steps, and recursive sorting.',
    icon: ArrowUpDown,
    color: 'from-indigo-500/20 to-violet-500/10 text-indigo-400 border-indigo-500/30'
  },
  {
    title: 'Blockchain',
    topic: 'How does blockchain create trust and consensus without a central authority?',
    age_group: 'Adult',
    difficulty: 'Intermediate',
    visual_style: 'Minimal Illustration',
    scenes_count: 5,
    learning_goal: 'Understand cryptographic hashing, distributed ledgers, and consensus.',
    icon: ShieldCheck,
    color: 'from-teal-500/20 to-emerald-500/10 text-teal-400 border-teal-500/30'
  },
];

export default function ExampleTopics({ onSelectPreset }) {
  return (
    <div className="mb-6">
      <div className="flex items-center gap-2 mb-3">
        <Sparkles className="w-3.5 h-3.5 text-brand-400" />
        <span className="text-xs font-semibold text-slate-300 uppercase tracking-wider">
          Instant Inspiration Presets
        </span>
      </div>

      <div className="flex flex-wrap gap-2.5">
        {EXAMPLE_PRESETS.map((preset) => {
          const Icon = preset.icon;
          return (
            <button
              key={preset.title}
              type="button"
              onClick={() => onSelectPreset(preset)}
              className={`group flex items-center gap-2 px-3.5 py-2 rounded-xl bg-gradient-to-r ${preset.color} bg-slate-900/60 hover:bg-slate-800/90 border transition-all text-left transform hover:-translate-y-0.5 active:translate-y-0 shadow-sm`}
            >
              <Icon className="w-3.5 h-3.5 shrink-0 transition-transform group-hover:scale-110" />
              <div>
                <div className="text-xs font-semibold text-white leading-tight flex items-center gap-1.5">
                  {preset.title}
                </div>
                <div className="text-[10px] text-slate-400 group-hover:text-slate-300">
                  {preset.age_group} • {preset.difficulty}
                </div>
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}
