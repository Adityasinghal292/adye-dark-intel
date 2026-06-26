"use client";
import { useState } from "react";
import { GlassCard } from "../../components/GlassCard";
import { api } from "../../lib/api";

export default function SettingsPage() {
  const [name, setName] = useState("personal");
  const [created, setCreated] = useState<string | null>(null);
  const [err, setErr] = useState<string | null>(null);

  async function create() {
    setErr(null);
    try {
      const r = await api<any>("/api/v1/api-keys", { method: "POST", body: JSON.stringify({ name }) });
      setCreated(r.key);
    } catch (e: any) { setErr(e.message); }
  }

  return (
    <div className="space-y-5">
      <h1 className="text-2xl font-bold">Settings</h1>
      <GlassCard>
        <div className="font-semibold mb-2">API Keys</div>
        <div className="flex gap-2 items-center">
          <input value={name} onChange={(e) => setName(e.target.value)}
                 className="px-3 py-2 rounded-lg bg-ink-800 border border-white/5 outline-none focus:border-accent" />
          <button onClick={create} className="px-3 py-2 rounded-lg bg-accent text-ink-950 font-semibold">
            Generate
          </button>
        </div>
        {created && (
          <div className="mt-3 text-sm">
            New key (shown once): <span className="font-mono text-accent break-all">{created}</span>
          </div>
        )}
        {err && <div className="mt-2 text-rose-400 text-sm">{err}</div>}
      </GlassCard>
    </div>
  );
}
