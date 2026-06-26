"use client";
import { useQuery } from "@tanstack/react-query";
import { GlassCard } from "../../components/GlassCard";
import { api } from "../../lib/api";

type CVE = { cve_id: string; description: string; cvss_v3?: number | null; severity?: string | null; kev: boolean };

export default function CVEsPage() {
  const { data, error, isLoading } = useQuery<CVE[]>({
    queryKey: ["cves"], queryFn: () => api<CVE[]>("/api/v1/cves"),
  });
  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-bold">CVEs</h1>
      <GlassCard>
        {isLoading && <div className="text-slate-400">Loading…</div>}
        {error && <div className="text-rose-400 text-sm">{(error as Error).message}</div>}
        <ul className="divide-y divide-white/5">
          {(data ?? []).map((c) => (
            <li key={c.cve_id} className="py-3">
              <div className="flex items-center gap-3">
                <span className="font-mono text-accent">{c.cve_id}</span>
                {c.kev && <span className="text-[10px] px-1.5 py-0.5 rounded bg-rose-500/20 text-rose-300">KEV</span>}
                {c.severity && <span className="text-[10px] px-1.5 py-0.5 rounded bg-white/5 text-slate-300">{c.severity}</span>}
                {c.cvss_v3 != null && <span className="text-xs text-slate-400">CVSS {c.cvss_v3}</span>}
              </div>
              <div className="text-sm text-slate-300 mt-1">{c.description}</div>
            </li>
          ))}
        </ul>
      </GlassCard>
    </div>
  );
}
