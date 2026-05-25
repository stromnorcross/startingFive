import { getTodayChallenge } from "@/lib/api";
import { DailyChallenge } from "@/types";
import GameBoard from "@/components/GameBoard";

async function fetchChallenge(): Promise<DailyChallenge | null> {
  try {
    return await getTodayChallenge();
  } catch {
    return null;
  }
}

export const revalidate = 3600; // Revalidate every hour

export default async function HomePage() {
  const challenge = await fetchChallenge();

  return (
    <main className="min-h-screen flex flex-col">
      {/* Nav */}
      <header className="border-b border-slate-800 sticky top-0 z-40 bg-[#080d18]/90 backdrop-blur-md">
        <div className="max-w-lg mx-auto px-4 py-3 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <span className="text-2xl">🏀</span>
            <span className="font-black text-white text-lg tracking-tight">STARTING 5</span>
          </div>
          {challenge && (
            <span className="text-slate-500 text-xs font-mono">
              #{challenge.puzzle_number} ·{" "}
              {new Date(challenge.date + "T00:00:00").toLocaleDateString("en-US", {
                month: "short",
                day: "numeric",
              })}
            </span>
          )}
        </div>
      </header>

      <div className="flex-1 max-w-lg mx-auto w-full px-4 py-6">
        {!challenge ? (
          <NoChallenge />
        ) : (
          <>
            {/* Challenge header */}
            <div className="mb-6 text-center">
              <p className="text-slate-400 text-xs uppercase tracking-widest mb-2">
                Today&rsquo;s Category
              </p>
              <h1 className="text-2xl sm:text-3xl font-black text-white mb-3">
                {challenge.display_name}
              </h1>
              <div className="inline-flex items-center gap-2 bg-slate-800 border border-slate-700 rounded-2xl px-5 py-3">
                <span className="text-slate-400 text-sm">Target</span>
                <span className="text-orange-400 text-3xl font-black tabular-nums">
                  {challenge.target_number.toLocaleString()}
                </span>
              </div>
              <p className="text-slate-500 text-xs mt-3">
                Pick 5 NBA players whose combined {challenge.display_name.toLowerCase()} total this number.
              </p>
            </div>

            <GameBoard challenge={challenge} />
          </>
        )}
      </div>

      <footer className="text-center py-4 text-slate-600 text-xs border-t border-slate-800/50">
        Starting 5 — A daily NBA stats game
      </footer>
    </main>
  );
}

function NoChallenge() {
  return (
    <div className="text-center py-20">
      <div className="text-5xl mb-4">🏀</div>
      <h2 className="text-white font-bold text-xl mb-2">No challenge today</h2>
      <p className="text-slate-400 text-sm max-w-xs mx-auto">
        Make sure the backend is running and the database is seeded.
        Run <code className="text-orange-400">python -m app.seeds.seed</code> in the backend directory.
      </p>
    </div>
  );
}
