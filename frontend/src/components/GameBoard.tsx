"use client";

import { useState } from "react";
import { DailyChallenge, Player, SubmissionResult } from "@/types";
import { submitLineup } from "@/lib/api";
import PlayerSearch from "./PlayerSearch";
import LineupSlots from "./LineupSlots";
import RunningTotal from "./RunningTotal";
import ResultsCard from "./ResultsCard";

interface Props {
  challenge: DailyChallenge;
}

export default function GameBoard({ challenge }: Props) {
  const [lineup, setLineup] = useState<(Player | null)[]>([null, null, null, null, null]);
  const [submittedResult, setSubmittedResult] = useState<SubmissionResult | null>(null);
  const [showResult, setShowResult] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [submitted, setSubmitted] = useState(false);

  const selectedIds = lineup.filter(Boolean).map((p) => p!.id);
  const filledCount = lineup.filter(Boolean).length;
  const canSubmit = filledCount === 5 && !submitted;

  function handleAddPlayer(player: Player) {
    setLineup((prev) => {
      const next = [...prev];
      const emptyIdx = next.findIndex((p) => p === null);
      if (emptyIdx === -1) return prev;
      next[emptyIdx] = player;
      return next;
    });
    setError(null);
  }

  function handleRemovePlayer(index: number) {
    setLineup((prev) => {
      const next = [...prev];
      next[index] = null;
      const filled = next.filter(Boolean);
      while (filled.length < 5) filled.push(null);
      return filled;
    });
  }

  async function handleSubmit() {
    if (!canSubmit) return;
    setSubmitting(true);
    setError(null);
    try {
      const playerIds = lineup.filter(Boolean).map((p) => p!.id);
      const res = await submitLineup(challenge.id, playerIds);
      setSubmittedResult(res);
      setShowResult(true);
      setSubmitted(true);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Submission failed. Please try again.");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <div className="flex flex-col gap-4">
      <RunningTotal players={lineup} category={challenge.category} target={challenge.target_number} />

      <PlayerSearch
        onSelect={handleAddPlayer}
        selectedIds={selectedIds}
        disabled={filledCount >= 5 || submitted}
      />

      <LineupSlots
        players={lineup}
        category={challenge.category}
        onRemove={handleRemovePlayer}
        submitted={submitted}
      />

      {!submitted && (
        <button
          onClick={handleSubmit}
          disabled={!canSubmit || submitting}
          className="w-full bg-orange-500 hover:bg-orange-400 active:bg-orange-600 disabled:bg-slate-700 disabled:text-slate-500 disabled:cursor-not-allowed text-white font-bold rounded-xl py-4 transition-all text-base flex items-center justify-center gap-2"
        >
          {submitting ? (
            <>
              <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
              Submitting…
            </>
          ) : (
            filledCount < 5
              ? `Add ${5 - filledCount} more player${5 - filledCount !== 1 ? "s" : ""}`
              : "Lock In Lineup"
          )}
        </button>
      )}

      {submitted && (
        <button
          onClick={() => setShowResult(true)}
          className="w-full bg-slate-700 hover:bg-slate-600 text-slate-200 font-bold rounded-xl py-4 text-base transition-colors"
        >
          View Results
        </button>
      )}

      {error && (
        <div className="bg-red-900/30 border border-red-800 text-red-300 text-sm rounded-xl px-4 py-3">
          {error}
        </div>
      )}

      {showResult && submittedResult && (
        <ResultsCard
          result={submittedResult}
          challenge={challenge}
          onClose={() => setShowResult(false)}
        />
      )}
    </div>
  );
}
