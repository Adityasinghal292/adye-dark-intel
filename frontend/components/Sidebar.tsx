"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Home, Search, ShieldAlert, FileSearch, Briefcase, Settings, Bug } from "lucide-react";
import clsx from "clsx";

const ITEMS = [
  { href: "/", label: "Overview", icon: Home },
  { href: "/dashboard", label: "Dashboard", icon: ShieldAlert },
  { href: "/search", label: "Search", icon: Search },
  { href: "/iocs", label: "IOCs", icon: FileSearch },
  { href: "/cves", label: "CVEs", icon: Bug },
  { href: "/cases", label: "Cases", icon: Briefcase },
  { href: "/settings", label: "Settings", icon: Settings },
];

export function Sidebar() {
  const path = usePathname();
  return (
    <aside className="w-60 hidden md:flex flex-col p-4 border-r border-white/5 glass">
      <div className="flex items-center gap-2 px-2 py-3">
        <div className="w-8 h-8 rounded-lg bg-accent/20 grid place-items-center text-accent font-black">A</div>
        <div className="font-bold tracking-wide">ADYE</div>
      </div>
      <nav className="mt-4 space-y-1">
        {ITEMS.map(({ href, label, icon: Icon }) => {
          const active = path === href || (href !== "/" && path?.startsWith(href));
          return (
            <Link key={href} href={href}
              className={clsx(
                "flex items-center gap-2 px-3 py-2 rounded-lg text-sm",
                active ? "bg-accent/15 text-accent" : "text-slate-300 hover:bg-white/5"
              )}>
              <Icon size={16} /> {label}
            </Link>
          );
        })}
      </nav>
      <div className="mt-auto text-xs text-slate-500 px-2 py-3">
        v0.1.0 · OSINT only · Legal sources
      </div>
    </aside>
  );
}
