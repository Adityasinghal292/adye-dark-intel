"use client";
import { Search } from "lucide-react";
import { useState } from "react";
import { Autocomplete } from "./Autocomplete";
import { useUi } from "../lib/store";

const TYPES = ["all", "domain", "ip", "hash", "email", "url", "cve", "asn", "org", "actor", "malware"];

export function SearchBar({ onSearch, loading }: { onSearch: (q: string, t: string) => void; loading?: boolean }) {
  const [q, setQ] = useState("");
  const { searchType, setSearchType } = useUi();
  return (
    <form onSubmit={(e) => { e.preventDefault(); if (q.trim()) onSearch(q.trim(), searchType); }}
          className="glass rounded-2xl p-2 flex flex-wrap items-center gap-2 relative scan-line">
      <Search className="ml-2 text-slate-400" size={18} />
      <div className="flex-1 min-w-[200px] relative">
        <input value={q} onChange={(e) => setQ(e.target.value)}
               placeholder="domain, ip, hash, CVE-..., email, url, AS#"
               className="w-full bg-transparent outline-none px-2 py-2 text-base placeholder:text-slate-500" />
        <Autocomplete value={q} onPick={(s) => { setQ(s.value); setSearchType(s.type); onSearch(s.value, s.type); }} />
      </div>
      <select value={searchType} onChange={(e) => setSearchType(e.target.value)}
              className="bg-ink-800 border border-white/5 rounded-md px-2 py-2 text-sm">
        {TYPES.map((x) => <option key={x}>{x}</option>)}
      </select>
      <button type="submit" disabled={loading}
              className="px-4 py-2 rounded-lg bg-accent text-ink-950 font-semibold disabled:opacity-60">
        {loading ? "Searching…" : "Search"}
      </button>
    </form>
  );
}
