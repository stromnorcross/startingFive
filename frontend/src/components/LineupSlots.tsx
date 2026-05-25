"use client";

import { Player, StatCategory } from "@/types";
import { getStatValue, formatStat, CATEGORY_LABELS } from "@/lib/utils";
import PlayerAvatar from "./PlayerAvatar";

interface Props {
  players: (Player | null)[];
  category: StatCategory;
  onRemove: (index: number) => void;
  submitted: boolean;
}

export default function LineupSlots({ players, category, onRemove, submitted }: Props) {
  return (
    <div className="flex flex-col gap-2">
      {players.map((player, i) => (
        <div
          key={i}
          className={`rounded-xl border transition-all ${
            player
              ? "bg-slate-800 border-slate-600"
              : "bg-slate-900/50 border-slate-700/50 border-dashed"
          }`}
        >
          {player ? (
            <div className="flex items-center gap-3 px-4 py-2.5">
              <span className="text-slate-500 text-xs font-bold w-4 shrink-0">{i + 1}</span>
              <PlayerAvatar player={player} size="md" />
              <div className="flex-1 min-w-0">
                <div className="text-white font-semibold text-sm truncate">{player.name}</div>
                <div className="text-slate-400 text-xs">
                  {player.positions.length > 0
                    ? player.positions.join(" / ")
                    : player.active ? "Active" : "Retired"}
                </div>
              </div>
              <div className="text-right shrink-0">
                <div className="text-orange-400 font-bold text-sm">
                  {formatStat(getStatValue(player, category))}
                </div>
                <div className="text-slate-500 text-xs">{CATEGORY_LABELS[category]}</div>
              </div>
              {!submitted && (
                <button
                  onClick={() => onRemove(i)}
                  className="ml-1 w-6 h-6 rounded-full bg-slate-700 hover:bg-red-900/60 text-slate-400 hover:text-red-400 flex items-center justify-center transition-colors shrink-0"
                  aria-label="Remove player"
                >
                  <svg width="10" height="10" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round">
                    <path d="M18 6 6 18M6 6l12 12" />
                  </svg>
                </button>
              )}
            </div>
          ) : (
            <div className="flex items-center gap-3 px-4 py-3">
              <span className="text-slate-600 text-xs font-bold w-4 shrink-0">{i + 1}</span>
              <div className="w-10 h-10 rounded-full bg-slate-800 border-2 border-dashed border-slate-700 shrink-0" />
              <span className="text-slate-600 text-sm">Add player</span>
            </div>
          )}
        </div>
      ))}
    </div>
  );
}
