export type StatCategory =
  | "career_points"
  | "career_assists"
  | "career_rebounds"
  | "career_3pm"
  | "career_blocks"
  | "career_steals";

export interface PlayerStats {
  career_points: number;
  career_assists: number;
  career_rebounds: number;
  career_3pm: number;
  career_blocks: number;
  career_steals: number;
}

export interface Player {
  id: number;
  name: string;
  positions: string[];
  active: boolean;
  headshot_url?: string;
  stats: PlayerStats;
}

export interface DailyChallenge {
  id: number;
  date: string;
  category: StatCategory;
  target_number: number;
  display_name: string;
  puzzle_number: number;
}

export interface SubmissionResult {
  total: number;
  difference: number;
  is_over: boolean;
  percentage_off: number;
  score_label: string;
  players: Player[];
}
