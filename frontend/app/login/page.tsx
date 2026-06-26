"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { motion } from "framer-motion";
import { GlassCard } from "../../components/GlassCard";
import { apiLogin } from "../../lib/api";
import { useAuth } from "../../lib/store";

export default function LoginPage() {
  const router = useRouter();
  const setTokens = useAuth((s) => s.setTokens);
  const [email, setEmail] = useState("admin@adye.local");
  const [password, setPassword] = useState("ChangeMe123!");
  const [err, setErr] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setErr(null); setLoading(true);
    try {
      const r = await apiLogin(email, password);
      setTokens(r.access_token, r.refresh_token);
      router.push("/dashboard");
    } catch (e: any) { setErr(e.message); }
    finally { setLoading(false); }
  }

  return (
    <div className="grid place-items-center min-h-[70vh]">
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }} className="w-full max-w-md">
        <GlassCard className="glow-border">
          <h1 className="text-2xl font-bold">Sign in</h1>
          <p className="text-sm text-slate-400 mt-1">Access the threat intelligence console.</p>
          <form onSubmit={submit} className="mt-5 space-y-3">
            <div>
              <label className="text-xs text-slate-400">Email</label>
              <input value={email} onChange={(e) => setEmail(e.target.value)} type="email"
                     className="w-full mt-1 px-3 py-2 rounded-lg bg-ink-800 border border-white/5 outline-none focus:border-accent" />
            </div>
            <div>
              <label className="text-xs text-slate-400">Password</label>
              <input value={password} onChange={(e) => setPassword(e.target.value)} type="password"
                     className="w-full mt-1 px-3 py-2 rounded-lg bg-ink-800 border border-white/5 outline-none focus:border-accent" />
            </div>
            {err && <div className="text-sm text-rose-400">{err}</div>}
            <button disabled={loading} className="w-full py-2 rounded-lg bg-accent text-ink-950 font-semibold disabled:opacity-50">
              {loading ? "Signing in…" : "Sign in"}
            </button>
          </form>
          <div className="text-xs text-slate-500 mt-4">
            Default admin: <span className="font-mono">admin@adye.local / ChangeMe123!</span>
          </div>
        </GlassCard>
      </motion.div>
    </div>
  );
}
