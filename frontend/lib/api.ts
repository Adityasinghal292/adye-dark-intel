const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "";

export type SearchHit = {
  value: string; type: string; source: string;
  risk_score: number; tags: string[]; meta: Record<string, any>;
};
export type SearchResp = { query: string; total: number; took_ms: number; hits: SearchHit[] };
export type Suggestion = { value: string; type: string; kind: string };
export type Bookmark = { id: number; label: string; target_type: string; target_value: string; created_at: string };
export type NotificationItem = { id: number; title: string; body?: string; severity: string; read: boolean; created_at: string };

async function refresh(): Promise<string | null> {
  if (typeof window === "undefined") return null;
  const rt = localStorage.getItem("adye_refresh");
  if (!rt) return null;
  const r = await fetch(`${API_BASE}/api/v1/auth/refresh`, {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh_token: rt }),
  });
  if (!r.ok) return null;
  const j = await r.json();
  localStorage.setItem("adye_token", j.access_token);
  localStorage.setItem("adye_refresh", j.refresh_token);
  return j.access_token;
}

export async function api<T>(path: string, init: RequestInit = {}, retry = true): Promise<T> {
  const token = typeof window !== "undefined" ? localStorage.getItem("adye_token") : null;
  const headers: Record<string, string> = { "Content-Type": "application/json",
    ...(init.headers as Record<string, string> | undefined) };
  if (token) headers.Authorization = `Bearer ${token}`;
  const r = await fetch(`${API_BASE}${path}`, { ...init, headers });
  if (r.status === 401 && retry) {
    const fresh = await refresh();
    if (fresh) return api(path, init, false);
  }
  if (!r.ok) throw new Error(`${r.status} ${await r.text()}`);
  return r.json();
}

export const apiSearch = (query: string, type: string) =>
  api<SearchResp>("/api/v1/search", { method: "POST", body: JSON.stringify({ query, type }) });

export const apiAutocomplete = (q: string) =>
  api<{ suggestions: Suggestion[] }>(`/api/v1/search/autocomplete?q=${encodeURIComponent(q)}`);

export const apiLogin = (email: string, password: string) =>
  api<{ access_token: string; refresh_token: string; expires_in: number }>(
    "/api/v1/auth/login", { method: "POST", body: JSON.stringify({ email, password }) });

export const apiStats = () => api<Record<string, number>>("/api/v1/dashboard/stats");
export const apiTimeline = () => api<{ date: string; count: number }[]>("/api/v1/dashboard/timeline");
export const apiMitre = () => api<{ tactics: { id: string; name: string; count: number }[] }>("/api/v1/dashboard/mitre");
export const apiBookmarks = () => api<Bookmark[]>("/api/v1/bookmarks");
export const apiNotifications = () => api<NotificationItem[]>("/api/v1/notifications");
