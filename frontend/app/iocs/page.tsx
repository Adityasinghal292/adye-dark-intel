"use client";
import { useQuery } from "@tanstack/react-query";
import { GlassCard } from "../../components/GlassCard";
import { RiskBadge } from "../../components/RiskBadge";
import { api } from "../../lib/api";

type IOC = { id: number; value: string; type: string; source: string; risk_score: number; tags?: string[] };

export default function IOCsPage() {
  const { data, error, isLoading } = useQuery<IOC[]>({
    queryKey: ["iocs"], queryFn: () => api<IOC[]>("/api/v1/iocs"),
  });
  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-bold">IOC Catalog</h1>
      <GlassCard>
        {isLoading && <div className="text-slate-400">Loading…</div>}
        {error && <div className="text-rose-400 text-sm">{(error as Error).message}</div>}
        <table className="w-full text-sm">
          <thead className="text-left text-xs uppercase text-slate-500">
            <tr><th className="py-2">Value</th><th>Type</th><th>Source</th><th>Risk</th><th>Tags</th></tr>
          </thead>
          <tbody>
            {(data ?? []).map((r) => (
              <tr key={r.id} className="border-t border-white/5">
                <td className="py-2 font-mono">{r.value}</td>
                <td className="text-slate-300">{r.type}</td>
                <td className="text-slate-400">{r.source}</td>
                <td><RiskBadge score={r.risk_score} /></td>
                <td>{(r.tags ?? []).join(", ")}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </GlassCard>
    </div>
  );
}
