"use client";
import { useState } from "react";
import { motion } from "framer-motion";
import { SearchBar } from "../../components/SearchBar";
import { GlassCard } from "../../components/GlassCard";
import { RiskBadge } from "../../components/RiskBadge";
import { apiSearch, SearchResp } from "../../lib/api";

export default function SearchPage() {
  const [resp, setResp] = useState<SearchResp | null>(null);
  const [loading, setLoading] = useState(false);
  const [err, setErr] = useState<string | null>(null);

  async function go(q: string, t: string) {
    setLoading(true); setErr(null);
    try { setResp(await apiSearch(q, t)); }
    catch (e: any) { setErr(e.message); }
    finally { setLoading(false); }
  }

  return (
    <div className="space-y-5">
      <motion.h1 initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }}
                 className="text-2xl font-bold">Search Intel</motion.h1>
      <SearchBar onSearch={go} loading={loading} />
      {err && <div className="text-rose-400 text-sm">{err}</div>}
      {resp && (
        <GlassCard>
          <div className="flex justify-between items-baseline mb-3">
            <div className="text-sm text-slate-400">
              Query: <span className="font-mono text-slate-200">{resp.query}</span>
            </div>
            <div className="text-xs text-slate-500">{resp.total} results · {resp.took_ms} ms</div>
          </div>
          <div className="divide-y divide-white/5">
            {resp.hits.map((h, i) => (
              <motion.div key={i} initial={{ opacity: 0, x: -6 }} animate={{ opacity: 1, x: 0 }}
                          transition={{ delay: i * 0.02 }}
                          className="py-3 flex items-center gap-3 flex-wrap">
                <div className="font-mono text-sm truncate max-w-[40ch]">{h.value}</div>
                <span className="text-xs px-2 py-0.5 rounded-md bg-white/5 text-slate-300">{h.type}</span>
                <span className="text-xs text-slate-400">via <span className="text-accent">{h.source}</span></span>
                <RiskBadge score={h.risk_score} />
                <div className="flex gap-1 flex-wrap">
                  {(h.tags || []).slice(0, 6).map((t) => (
                    <span key={t} className="text-[10px] px-1.5 py-0.5 rounded bg-white/5 text-slate-400">{t}</span>
                  ))}
                </div>
              </motion.div>
            ))}
            {resp.hits.length === 0 && <div className="py-6 text-slate-500 text-sm">No hits.</div>}
          </div>
        </GlassCard>
      )}
    </div>
  );
}
