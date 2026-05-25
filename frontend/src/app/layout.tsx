import type { Metadata, Viewport } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Starting 5 — Daily NBA Lineup Game",
  description: "Pick 5 NBA players whose combined career stats hit the target. A new challenge every day.",
  openGraph: {
    title: "Starting 5",
    description: "Daily NBA stats guessing game. Build your Starting 5.",
    type: "website",
  },
};

export const viewport: Viewport = {
  themeColor: "#080d18",
  width: "device-width",
  initialScale: 1,
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-[#080d18]">
        {children}
      </body>
    </html>
  );
}
