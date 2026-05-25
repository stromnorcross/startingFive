"use client";

import { useState, useEffect, useRef } from "react";
import { Player } from "@/types";
import { searchPlayers } from "@/lib/api";
import PlayerAvatar from "./PlayerAvatar";

interface Props {
  onSelect: (player: Player) => void;
  selectedIds: number[];
  disabled?: boolean;
}

export default function PlayerSearch({ onSelect, selectedIds, disabled }: Props) {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Player[]>([]);
  const [loading, setLoading] = useState(false);
  const [open, setOpen] = useState(false);
  const debounceRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (debounceRef.current) clearTimeout(debounceRef.current);
    if (!query.trim()) {
      setResults([]);
      setOpen(false);
      return;
    }
    debounceRef.current = setTimeout(async () => {
      setLoading(true);
      try {
        const data = await searchPlayers(query);
        setResults(data.filter((p) => !selectedIds.includes(p.id)));
        setOpen(true);
      } catch {
        setResults([]);
      } finally {
        setLoading(false);
      }
    }, 200);
    return () => {
      if (debounceRef.current) clearTimeout(debounceRef.current);
    };
  }, [query, selectedIds]);

  useEffect(() => {
    function handleClickOutside(e: MouseEvent) {
      if (containerRef.current && !containerRef.current.contains(e.target as Node)) {
        setOpen(false);
      }
    }
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  function handleSelect(player: Player) {
    onSelect(player);
    setQuery("");
    setResults([]);
    setOpen(false);
  }

  return (
    <div ref={containerRef} className="relative w-full">
      <div className="relative">
        <svg
          className="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400 pointer-events-none"
          width="18" height="18" viewBox="0 0 24 24" fill="none"
          stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"
        >
          <circle cx="11" cy="11" r="8" />
          <path d="m21 21-4.35-4.35" />
        </svg>
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onFocus={() => results.length > 0 && setOpen(true)}
          disabled={disabled}
          placeholder={disabled ? "Lineup full" : "Search NBA players…"}
          className="w-full bg-slate-800 border border-slate-600 rounded-xl pl-10 pr-4 py-3 text-white placeholder-slate-400 focus:outline-none focus:border-orange-500 focus:ring-1 focus:ring-orange-500/30 disabled:opacity-40 disabled:cursor-not-allowed transition-colors text-sm"
          autoComplete="off"
        />
        {loading && (
          <div className="absolute right-3 top-1/2 -translate-y-1/2">
            <div className="w-4 h-4 border-2 border-slate-400 border-t-orange-400 rounded-full animate-spin" />
          </div>
        )}
      </div>

      {open && results.length > 0 && (
        <ul className="absolute z-50 w-full mt-1 bg-slate-800 border border-slate-600 rounded-xl overflow-hidden shadow-2xl">
          {results.map((player) => (
            <li key={player.id}>
              <button
                onMouseDown={(e) => e.preventDefault()}
                onClick={() => handleSelect(player)}
                className="w-full px-4 py-2.5 flex items-center gap-3 hover:bg-slate-700 text-left transition-colors"
              >
                <PlayerAvatar player={player} size="sm" />
                <div className="min-w-0">
                  <div className="text-white text-sm font-medium truncate">{player.name}</div>
                  <div className="text-slate-400 text-xs">
                    {player.positions.length > 0
                      ? `${player.positions.join(" / ")} · `
                      : ""}
                    {player.active ? "Active" : "Retired"}
                  </div>
                </div>
              </button>
            </li>
          ))}
        </ul>
      )}

      {open && !loading && query.trim() && results.length === 0 && (
        <div className="absolute z-50 w-full mt-1 bg-slate-800 border border-slate-600 rounded-xl px-4 py-3 text-slate-400 text-sm shadow-2xl">
          No players found for &ldquo;{query}&rdquo;
        </div>
      )}
    </div>
  );
}
