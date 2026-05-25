import { DailyChallenge, Player, SubmissionResult } from "@/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

async function apiFetch<T>(path: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error(`API error ${res.status}: ${text}`);
  }
  return res.json() as Promise<T>;
}

export async function getTodayChallenge(): Promise<DailyChallenge> {
  return apiFetch<DailyChallenge>("/api/challenges/today");
}

export async function searchPlayers(query: string, limit = 8): Promise<Player[]> {
  if (!query.trim()) return [];
  const params = new URLSearchParams({ q: query, limit: String(limit) });
  return apiFetch<Player[]>(`/api/players/search?${params}`);
}

export async function submitLineup(
  challengeId: number,
  playerIds: number[]
): Promise<SubmissionResult> {
  return apiFetch<SubmissionResult>("/api/submissions", {
    method: "POST",
    body: JSON.stringify({ challenge_id: challengeId, player_ids: playerIds }),
  });
}
