"use client";
import Link from "next/link";
import { motion } from "framer-motion";
import { Radar, ShieldAlert, Search, Activity } from "lucide-react";
import { GlassCard } from "../components/GlassCard";

export default function Home() {
  return (
    <div className="space-y-8">
      <motion.div initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.5 }}>
        <h1 className="text-4xl md:text-5xl font-bold tracking-tight">
          ADYE <span className="text-accent">Dark Intel</span>
        </h1>
        <p className="mt-3 text-slate-300 max-w-2xl">
          OSINT threat intelligence search for SOC, DFIR, CERT and security researchers.
          Aggregates public sources (NVD, CISA KEV, URLHaus, MalwareBazaar, MITRE ATT&CK and more).
        </p>
        <div className="mt-5 flex gap-3">
          <Link href="/search" className="px-4 py-2 rounded-lg bg-accent text-ink-950 font-semibold shadow-glow">
            Search Intel
          </Link>
          <Link href="/dashboard" className="px-4 py-2 rounded-lg glass">Open Dashboard</Link>
        </div>
      </motion.div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { icon: Radar, title: "Live Feeds", body: "CISA KEV, URLHaus, OpenPhish auto-refresh." },
          { icon: ShieldAlert, title: "IOC Search", body: "Domain, IP, hash, email, URL, CVE." },
          { icon: Search, title: "Multi-source", body: "16+ adapters aggregated and ranked." },
          { icon: Activity, title: "MITRE ATT&CK", body: "Tactic & technique mapping." },
        ].map((c, i) => (
          <motion.div key={c.title} initial={{ opacity: 0, y: 12 }} animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: 0.05 * i }}>
            <GlassCard>
              <div className="flex items-start gap-3">
                <c.icon className="text-accent" size={22} />
                <div>
                  <div className="font-semibold">{c.title}</div>
                  <div className="text-sm text-slate-400 mt-1">{c.body}</div>
                </div>
              </div>
            </GlassCard>
          </motion.div>
        ))}
      </div>
    </div>
  );
}
