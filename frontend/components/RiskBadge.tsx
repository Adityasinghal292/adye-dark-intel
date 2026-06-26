import clsx from "clsx";
export function RiskBadge({ score }: { score: number }) {
  const tier = score >= 75 ? "critical" : score >= 50 ? "high" : score >= 25 ? "medium" : "low";
  const map: Record<string, string> = {
    critical: "bg-rose-500/20 text-rose-300 border-rose-500/40",
    high: "bg-amber-500/20 text-amber-300 border-amber-500/40",
    medium: "bg-cyan-500/15 text-cyan-300 border-cyan-500/40",
    low: "bg-emerald-500/15 text-emerald-300 border-emerald-500/40",
  };
  return (
    <span className={clsx("px-2 py-0.5 text-xs rounded-md border font-mono", map[tier])}>
      {tier.toUpperCase()} · {score.toFixed(0)}
    </span>
  );
}
