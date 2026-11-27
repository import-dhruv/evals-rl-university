"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState, type ReactNode } from "react";
import { api, get, getToken, setToken, type User } from "@/lib/api";

const NAV = [
  { group: "Workspace", items: [
    { href: "/", label: "Overview", icon: "◫" },
    { href: "/paths", label: "Learning Paths", icon: "◇" },
  ]},
  { group: "Disciplines", items: [
    { href: "/evals", label: "Evals Engineering", icon: "◎" },
    { href: "/rl", label: "Reinforcement Learning", icon: "↻" },
    { href: "/rlhf", label: "RLHF & Post-Training", icon: "⬡" },
    { href: "/papers", label: "Research Papers", icon: "▤" },
  ]},
  { group: "Laboratory", items: [
    { href: "/experiments", label: "Experiments", icon: "⌁" },
    { href: "/lab", label: "Coding Lab", icon: "⌨" },
    { href: "/projects", label: "Projects", icon: "⬗" },
    { href: "/benchmarks", label: "Benchmarks", icon: "▦" },
  ]},
  { group: "Personal", items: [
    { href: "/progress", label: "My Progress", icon: "◈" },
    { href: "/portfolio", label: "Research Portfolio", icon: "▧" },
  ]},
];

export default function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const [user, setUser] = useState<User | null>(null);
  const [ready, setReady] = useState(false);
  const [open, setOpen] = useState(false);

  useEffect(() => {
    if (!getToken()) { setReady(true); return; }
    get<User>("/api/auth/me").then(setUser).catch(() => setToken(null)).finally(() => setReady(true));
  }, [pathname]);

  const isAuthPage = pathname === "/login" || pathname === "/register";
  if (isAuthPage) return <>{children}</>;

  return (
    <div className="min-h-screen lg:grid lg:grid-cols-[248px_1fr]">
      <aside className={`${open ? "block" : "hidden"} lg:block fixed inset-y-0 left-0 z-40 w-[248px] overflow-y-auto border-r border-ink-700 bg-ink-950 px-3 py-5 lg:sticky lg:top-0 lg:h-screen`}>
        <Link href="/" className="mb-7 flex items-center gap-2.5 px-2">
          <span className="grid h-8 w-8 place-items-center rounded-md border border-accent-blue/40 bg-accent-blue/10 text-accent-blue">Σ</span>
          <span className="text-[13px] font-semibold leading-tight tracking-tight text-slate-100">
            Evals &amp; RL<br /><span className="muted font-normal">Engineering University</span>
          </span>
        </Link>
        <nav className="space-y-6">
          {NAV.map((section) => (
            <div key={section.group}>
              <div className="label mb-1.5 px-2">{section.group}</div>
              <div className="space-y-0.5">
                {section.items.map((item) => {
                  const active = item.href === "/" ? pathname === "/" : pathname.startsWith(item.href);
                  return (
                    <Link
                      key={item.href}
                      href={item.href}
                      onClick={() => setOpen(false)}
                      className={`flex items-center gap-2.5 rounded-md px-2.5 py-1.5 text-[13px] transition ${
                        active ? "bg-ink-800 text-slate-100" : "text-slate-400 hover:bg-ink-900 hover:text-slate-200"
                      }`}
                    >
                      <span className={`w-4 text-center ${active ? "text-accent-blue" : "text-slate-600"}`}>{item.icon}</span>
                      {item.label}
                    </Link>
                  );
                })}
              </div>
            </div>
          ))}
        </nav>
        <div className="mt-8 border-t border-ink-800 px-2 pt-4 text-[11px] leading-5 text-slate-600">
          Evidence-gated learning.<br />No click-through mastery.
        </div>
      </aside>

      <div className="min-w-0">
        <header className="sticky top-0 z-30 flex h-14 items-center gap-3 border-b border-ink-700 bg-ink-950/95 px-4 backdrop-blur lg:px-8">
          <button className="btn lg:hidden" onClick={() => setOpen(!open)} aria-label="Toggle navigation">☰</button>
          <div className="min-w-0 flex-1 truncate font-mono text-xs text-slate-500">
            {pathname === "/" ? "overview" : pathname.replace(/^\//, "")}
          </div>
          {ready && (user ? (
            <div className="flex items-center gap-3">
              <span className="hidden text-xs text-slate-400 sm:inline">{user.display_name}</span>
              <button className="btn" onClick={async () => {
                const token = getToken();
                if (token) await api(`/api/auth/logout?token=${encodeURIComponent(token)}`, { method: "POST" }).catch(() => {});
                setToken(null); setUser(null); window.location.href = "/login";
              }}>Sign out</button>
            </div>
          ) : (
            <Link href="/login" className="btn btn-primary">Sign in</Link>
          ))}
        </header>
        <main className="mx-auto max-w-[1180px] px-4 py-7 lg:px-8 lg:py-10">{children}</main>
      </div>
    </div>
  );
}
