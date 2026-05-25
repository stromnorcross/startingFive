"use client";

import { useState } from "react";
import { Player } from "@/types";

interface Props {
  player: Player;
  size?: "sm" | "md";
  className?: string;
}

export default function PlayerAvatar({ player, size = "md", className = "" }: Props) {
  const [imgError, setImgError] = useState(false);
  const dim = size === "sm" ? "w-8 h-8" : "w-10 h-10";
  const initials = player.name
    .split(" ")
    .map((n) => n[0])
    .join("")
    .slice(0, 2)
    .toUpperCase();

  if (player.headshot_url && !imgError) {
    return (
      <img
        src={player.headshot_url}
        alt={player.name}
        onError={() => setImgError(true)}
        className={`${dim} rounded-full object-cover object-top bg-slate-700 shrink-0 ${className}`}
      />
    );
  }

  return (
    <div
      className={`${dim} rounded-full bg-gradient-to-br from-slate-600 to-slate-700 flex items-center justify-center text-xs font-bold text-slate-200 shrink-0 ${className}`}
    >
      {initials}
    </div>
  );
}
