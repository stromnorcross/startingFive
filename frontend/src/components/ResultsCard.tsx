"use client";

import { useState } from "react";
import { DailyChallenge, SubmissionResult } from "@/types";
import { formatStat, getScoreColor, buildShareText } from "@/lib/utils";
import PlayerAvatar from "./PlayerAvatar";

interface Props {
  result: SubmissionResult;
  challenge: DailyChallenge;
  onClose: () => void;
}

export default function ResultsCard({ result, challenge, onClose }: Props) {
  const [copied, setCopied] = useState(false);
  const scoreLabel = result.score_label;
  const scoreColor = getScoreColor(scoreLabel);

  async function handleShare() {
    const text = buildShareText(
      challenge.puzzle_number,
      challenge.display_name,
      challenge.target_number,
      result.total,
      result.difference,
      scoreLabel
    );
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      const el = document.createElement("textarea");
      el.value = text;
      document.body.appendChild(el);
      el.select();
      document.execCommand("copy");
      document.body.removeChild(el);
    }
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }

  return (
    <div className="fixed inset-0 z-50 flex items-end sm:items-center justify-center bg-black/70 backdrop-blur-sm p-4">
      <div className="bg-slate-900 border border-slate-700 rounded-2xl w-full max-w-md shadow-2xl overflow-hidden">
        {/* Header */}
        <div className="bg-gradient-to-r from-slate-800 to-slate-900 px-6 py-5 border-b border-slate-700">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-slate-400 text-xs uppercase tracking-widest">Starting 5 · #{challenge.puzzle_number}</p>
              <p className="text-white font-bold mt-0.5">{challenge.display_name}</p>
            </div>
            <button
              onClick={onClose}
              className="w-8 h-8 rounded-full bg-slate-700 hover:bg-slate-600 text-slate-400 hover:text-white flex items-center justify-center transition-colors"
            >
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round">
                <path d="M18 6 6 18M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <div className="px-6 py-5">
          {/* Score */}
          <div className="text-center mb-6">
            <div className={`text-5xl font-black ${scoreColor} mb-1`}>{scoreLabel}</div>
            <div className="text-slate-400 text-sm">
              {result.difference === 0
                ? "Perfect score — you nailed it!"
                : `${formatStat(result.difference)} ${result.is_over ? "over" : "under"} the target`}
            </div>
          </div>

          {/* Stats row */}
          <div className="grid grid-cols-2 gap-3 mb-5">
            <div className="bg-slate-800 rounded-xl px-4 py-3 text-center">
              <div className="text-slate-400 text-xs uppercase tracking-wider mb-1">Your Total</div>
              <div className="text-white text-2xl font-black">{formatStat(result.total)}</div>
            </div>
            <div className="bg-slate-800 rounded-xl px-4 py-3 text-center">
              <div className="text-slate-400 text-xs uppercase tracking-wider mb-1">Target</div>
              <div className="text-white text-2xl font-black">{formatStat(challenge.target_number)}</div>
            </div>
          </div>

          {/* Players breakdown */}
          <div className="space-y-2 mb-5">
            {result.players.map((player, i) => {
              const statVal = player.stats[challenge.category as keyof typeof player.stats] as number;
              return (
                <div key={player.id} className="flex items-center gap-3 bg-slate-800/60 rounded-lg px-3 py-2">
                  <span className="text-slate-500 text-xs w-4 shrink-0">{i + 1}</span>
                  <PlayerAvatar player={player} size="sm" />
                  <span className="text-white text-sm font-medium flex-1 truncate">{player.name}</span>
                  <span className="text-orange-400 text-sm font-bold tabular-nums">{formatStat(statVal)}</span>
                </div>
              );
            })}
          </div>

          {/* Share button */}
          <button
            onClick={handleShare}
            className="w-full bg-orange-500 hover:bg-orange-400 active:bg-orange-600 text-white font-bold rounded-xl py-3 transition-colors flex items-center justify-center gap-2"
          >
            {copied ? (
              <>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round">
                  <path d="M20 6 9 17l-5-5" />
                </svg>
                Copied!
              </>
            ) : (
              <>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round">
                  <path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8" />
                  <polyline points="16 6 12 2 8 6" />
                  <line x1="12" y1="2" x2="12" y2="15" />
                </svg>
                Share Result
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
