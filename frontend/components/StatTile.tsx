import { GlassCard } from "./GlassCard";

export function StatTile({ label, value, hint }: { label: string; value: string | number; hint?: string }) {
  return (
    <GlassCard>
      <div className="text-xs uppercase tracking-wider text-slate-400">{label}</div>
      <div className="mt-2 text-3xl font-bold">{value}</div>
      {hint && <div className="mt-1 text-xs text-slate-500">{hint}</div>}
    </GlassCard>
  );
}
