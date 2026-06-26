import { create } from "zustand";

type AuthState = {
  accessToken: string | null;
  refreshToken: string | null;
  user: { id: number; email: string; role: string } | null;
  setTokens: (a: string, r: string) => void;
  clear: () => void;
};

export const useAuth = create<AuthState>((set) => ({
  accessToken: typeof window !== "undefined" ? localStorage.getItem("adye_token") : null,
  refreshToken: typeof window !== "undefined" ? localStorage.getItem("adye_refresh") : null,
  user: null,
  setTokens: (accessToken, refreshToken) => {
    if (typeof window !== "undefined") {
      localStorage.setItem("adye_token", accessToken);
      localStorage.setItem("adye_refresh", refreshToken);
    }
    set({ accessToken, refreshToken });
  },
  clear: () => {
    if (typeof window !== "undefined") {
      localStorage.removeItem("adye_token");
      localStorage.removeItem("adye_refresh");
    }
    set({ accessToken: null, refreshToken: null, user: null });
  },
}));

type UiState = {
  searchType: string;
  setSearchType: (t: string) => void;
};
export const useUi = create<UiState>((set) => ({
  searchType: "all",
  setSearchType: (searchType) => set({ searchType }),
}));
