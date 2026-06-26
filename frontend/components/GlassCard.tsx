import { ReactNode } from "react";
import clsx from "clsx";

export function GlassCard({ children, className }: { children: ReactNode; className?: string }) {
  return (
    <div className={clsx("glass rounded-2xl p-5 relative overflow-hidden", className)}>
      {children}
    </div>
  );
}
