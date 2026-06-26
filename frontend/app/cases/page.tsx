"use client";
import { useQuery } from "@tanstack/react-query";
import { GlassCard } from "../../components/GlassCard";
import { api } from "../../lib/api";

type Case = { id: number; title: string; severity: string; status: string; created_at: string };

export default function CasesPage() {
  const { data, error, isLoading } = useQuery<Case[]>({
    queryKey: ["cases"], queryFn: () => api<Case[]>("/api/v1/cases"),
  });
  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-bold">Cases</h1>
      <GlassCard>
        {isLoading && <div className="text-slate-400">Loading…</div>}
        {error && <div className="text-rose-400 text-sm">{(error as Error).message}</div>}
        {(data ?? []).length === 0 && !isLoading && (
          <div className="text-slate-500 text-sm">No cases yet. Create one from the API.</div>
        )}
        <ul className="divide-y divide-white/5">
          {(data ?? []).map((c) => (
            <li key={c.id} className="py-3 flex justify-between">
              <div>
                <div className="font-medium">{c.title}</div>
                <div className="text-xs text-slate-500">{new Date(c.created_at).toLocaleString()}</div>
              </div>
              <div className="flex gap-2 text-xs">
                <span className="px-2 py-0.5 rounded bg-white/5 text-slate-300">{c.severity}</span>
                <span className="px-2 py-0.5 rounded bg-white/5 text-slate-300">{c.status}</span>
              </div>
            </li>
          ))}
        </ul>
      </GlassCard>
    </div>
  );
}
