import { StatCategory, Player } from "@/types";

export const CATEGORY_LABELS: Record<StatCategory, string> = {
  career_points: "Career Points",
  career_assists: "Career Assists",
  career_rebounds: "Career Rebounds",
  career_3pm: "Career 3-Pointers Made",
  career_blocks: "Career Blocks",
  career_steals: "Career Steals",
};

export function getStatValue(player: Player, category: StatCategory): number {
  return player.stats[category];
}

export function formatStat(value: number): string {
  return value.toLocaleString();
}

export function getScoreLabel(difference: number, target: number): string {
  const pct = (difference / target) * 100;
  if (difference === 0) return "PERFECT";
  if (pct <= 0.1) return "ELITE";
  if (pct <= 0.5) return "GREAT";
  if (pct <= 2) return "GOOD";
  if (pct <= 5) return "DECENT";
  if (pct <= 10) return "CLOSE";
  return "MISS";
}

export function getScoreColor(label: string): string {
  switch (label) {
    case "PERFECT": return "text-yellow-400";
    case "ELITE": return "text-emerald-400";
    case "GREAT": return "text-green-400";
    case "GOOD": return "text-lime-400";
    case "DECENT": return "text-orange-400";
    case "CLOSE": return "text-amber-500";
    default: return "text-red-400";
  }
}

export function getProximityColor(difference: number, target: number): string {
  const pct = (difference / target) * 100;
  if (pct <= 0.5) return "text-emerald-400";
  if (pct <= 2) return "text-green-400";
  if (pct <= 5) return "text-lime-400";
  if (pct <= 10) return "text-yellow-400";
  if (pct <= 20) return "text-orange-400";
  return "text-red-400";
}

function getShareEmojis(difference: number, target: number): string {
  const pct = (difference / target) * 100;
  if (pct === 0) return "🟩🟩🟩🟩🟩";
  if (pct <= 0.1) return "🟩🟩🟩🟩🟨";
  if (pct <= 0.5) return "🟩🟩🟩🟨⬜";
  if (pct <= 2) return "🟩🟩🟨⬜⬜";
  if (pct <= 5) return "🟩🟨⬜⬜⬜";
  if (pct <= 10) return "🟨⬜⬜⬜⬜";
  return "⬜⬜⬜⬜⬜";
}

export function buildShareText(
  puzzleNumber: number,
  category: string,
  target: number,
  total: number,
  difference: number,
  scoreLabel: string
): string {
  const emojis = getShareEmojis(difference, target);
  const direction = total > target ? "over" : total < target ? "under" : "exact";
  const diffLine =
    difference === 0
      ? "EXACT MATCH!"
      : `${direction === "exact" ? "" : direction === "over" ? "+" : "-"}${formatStat(difference)} off`;

  return [
    `Starting 5 🏀 #${puzzleNumber}`,
    category,
    ``,
    `Target: ${formatStat(target)}`,
    `My Total: ${formatStat(total)}`,
    diffLine,
    ``,
    emojis,
    ``,
    `Score: ${scoreLabel}`,
  ].join("\n");
}
