"use client";
import { useEffect, useRef, useState } from "react";
import { apiAutocomplete, Suggestion } from "../lib/api";

export function Autocomplete({ value, onPick }: { value: string; onPick: (s: Suggestion) => void }) {
  const [items, setItems] = useState<Suggestion[]>([]);
  const [open, setOpen] = useState(false);
  const debounceRef = useRef<any>();

  useEffect(() => {
    clearTimeout(debounceRef.current);
    if (value.trim().length < 2) { setItems([]); return; }
    debounceRef.current = setTimeout(async () => {
      try {
        const r = await apiAutocomplete(value.trim());
        setItems(r.suggestions ?? []);
        setOpen(true);
      } catch { setItems([]); }
    }, 200);
  }, [value]);

  if (!open || items.length === 0) return null;
  return (
    <div className="absolute left-0 right-0 top-full mt-1 glass rounded-lg overflow-hidden z-10 max-h-64 overflow-y-auto">
      {items.map((s, i) => (
        <button key={i} onClick={() => { onPick(s); setOpen(false); }}
                className="w-full text-left px-3 py-1.5 text-sm hover:bg-white/5 flex items-center gap-2">
          <span className="font-mono">{s.value}</span>
          <span className="text-xs text-slate-500">{s.kind}</span>
        </button>
      ))}
    </div>
  );
}
