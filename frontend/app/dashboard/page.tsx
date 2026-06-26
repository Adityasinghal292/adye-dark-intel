"use client";
import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { LineChart, Line, ResponsiveContainer, XAxis, YAxis, Tooltip, BarChart, Bar } from "recharts";
import { StatTile } from "../../components/StatTile";
import { GlassCard } from "../../components/GlassCard";
import { apiStats, apiTimeline, apiMitre } from "../../lib/api";

export default function DashboardPage() {
  const stats = useQuery({ queryKey: ["stats"], queryFn: apiStats });
  const timeline = useQuery({ queryKey: ["timeline"], queryFn: apiTimeline });
  const mitre = useQuery({ queryKey: ["mitre"], queryFn: apiMitre });

  return (
    <div className="space-y-6">
      <motion.h1 initial={{ opacity: 0, y: 6 }} animate={{ opacity: 1, y: 0 }}
                 className="text-2xl font-bold">Dashboard</motion.h1>

      <div className="grid grid-cols-2 md:grid-cols-5 gap-4">
        <StatTile label="IOCs" value={stats.data?.total_iocs ?? "—"} />
        <StatTile label="CVEs" value={stats.data?.total_cves ?? "—"} />
        <StatTile label="KEV CVEs" value={stats.data?.kev_cves ?? "—"} hint="Actively exploited" />
        <StatTile label="Searches 24h" value={stats.data?.searches_24h ?? "—"} />
        <StatTile label="Events 24h" value={stats.data?.events_24h ?? "—"} />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <GlassCard>
          <div className="font-semibold mb-3">IOC Volume (14d)</div>
          <div className="h-56">
            <ResponsiveContainer>
              <LineChart data={timeline.data ?? []}>
                <XAxis dataKey="date" stroke="#64748b" fontSize={11} />
                <YAxis stroke="#64748b" fontSize={11} />
                <Tooltip contentStyle={{ background: "#0a0e1a", border: "1px solid #1f2937" }} />
                <Line type="monotone" dataKey="count" stroke="#22d3ee" strokeWidth={2} dot={false} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </GlassCard>

        <GlassCard>
          <div className="font-semibold mb-3">MITRE ATT&CK Tactics</div>
          <div className="h-56">
            <ResponsiveContainer>
              <BarChart data={mitre.data?.tactics ?? []}>
                <XAxis dataKey="name" stroke="#64748b" fontSize={10} angle={-30} textAnchor="end" height={70} />
                <YAxis stroke="#64748b" fontSize={11} />
                <Tooltip contentStyle={{ background: "#0a0e1a", border: "1px solid #1f2937" }} />
                <Bar dataKey="count" fill="#22d3ee" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </GlassCard>
      </div>
    </div>
  );
}
