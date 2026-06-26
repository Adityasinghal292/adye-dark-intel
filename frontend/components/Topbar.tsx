"use client";
import { Bell, LogIn } from "lucide-react";
import Link from "next/link";
import { useQuery } from "@tanstack/react-query";
import { apiNotifications } from "../lib/api";

export function Topbar() {
  const { data } = useQuery({
    queryKey: ["notifications"],
    queryFn: apiNotifications,
    retry: false,
    refetchInterval: 30_000,
  });
  const unread = (data ?? []).filter((n) => !n.read).length;
  return (
    <header className="h-14 px-4 md:px-6 flex items-center justify-between glass border-b border-white/5">
      <div className="text-sm text-slate-400">Threat Intelligence Console</div>
      <div className="flex items-center gap-2">
        <button className="p-2 rounded-lg hover:bg-white/5 relative">
          <Bell size={18} />
          {unread > 0 && (
            <span className="absolute top-1 right-1 text-[10px] bg-rose-500 text-white rounded-full px-1">
              {unread}
            </span>
          )}
        </button>
        <Link href="/login" className="flex items-center gap-1 px-3 py-1.5 rounded-lg bg-accent/15 text-accent text-sm">
          <LogIn size={16} /> Sign in
        </Link>
      </div>
    </header>
  );
}
