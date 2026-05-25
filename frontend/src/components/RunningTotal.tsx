"use client";

import { Player, StatCategory } from "@/types";
import { getStatValue, formatStat, getProximityColor } from "@/lib/utils";

interface Props {
  players: (Player | null)[];
  category: StatCategory;
  target: number;
}

export default function RunningTotal({ players, category, target }: Props) {
  const filled = players.filter(Boolean) as Player[];
  const total = filled.reduce((sum, p) => sum + getStatValue(p, category), 0);
  const difference = Math.abs(total - target);
  const isOver = total > target;
  const pct = Math.min((total / target) * 100, 100);
  const proximityColor = filled.length > 0 ? getProximityColor(difference, target) : "text-slate-400";

  return (
    <div className="bg-slate-800/60 border border-slate-700 rounded-2xl p-5">
      <div className="flex items-end justify-between mb-4">
        <div>
          <div className="text-slate-400 text-xs uppercase tracking-widest mb-1">Your Total</div>
          <div className={`text-4xl font-black tabular-nums transition-colors ${proximityColor}`}>
            {formatStat(total)}
          </div>
        </div>
        <div className="text-right">
          <div className="text-slate-400 text-xs uppercase tracking-widest mb-1">Target</div>
          <div className="text-4xl font-black text-white tabular-nums">
            {formatStat(target)}
          </div>
        </div>
      </div>

      {/* Progress bar */}
      <div className="relative h-2 bg-slate-700 rounded-full overflow-hidden mb-3">
        <div
          className={`h-full rounded-full transition-all duration-500 ${
            isOver ? "bg-red-500" : "bg-gradient-to-r from-orange-500 to-emerald-400"
          }`}
          style={{ width: `${pct}%` }}
        />
        {/* Target marker */}
        <div className="absolute top-0 right-0 h-full w-0.5 bg-white/30" />
      </div>

      <div className="flex items-center justify-between text-sm">
        <div className="text-slate-400">
          {filled.length} / 5 players
        </div>
        {total > 0 && (
          <div className={`font-semibold ${proximityColor}`}>
            {difference === 0
              ? "Exact match!"
              : `${formatStat(difference)} ${isOver ? "over" : "under"}`}
          </div>
        )}
      </div>
    </div>
  );
}
