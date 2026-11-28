"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState, type ReactNode } from "react";
import {
  BookOpenText, Boxes, ChartNoAxesCombined, ChevronRight, CircleHelp, FlaskConical,
  FolderGit2, Gauge, GitFork, GraduationCap, LibraryBig, ListTodo, LogOut, Menu, Moon, Network, NotebookPen, Route, ShieldCheck, Sparkles, SquareTerminal, Sun,
} from "lucide-react";
import { api, get, getToken, setToken, type User } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Separator } from "@/components/ui/separator";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import { cn } from "@/lib/utils";

const NAV = [
  { group: "Workspace", items: [
    { href: "/", label: "Overview", icon: Gauge },
    { href: "/paths", label: "Learning Paths", icon: Route },
  ] },
  { group: "Disciplines", items: [
    { href: "/university", label: "Research University", icon: GraduationCap },
    { href: "/domains", label: "Research Domains", icon: GraduationCap },
    { href: "/knowledge-graph", label: "Knowledge Graph", icon: GitFork },
    { href: "/coverage", label: "Coverage Audit", icon: ShieldCheck },
    { href: "/workspace", label: "Research Workspace", icon: NotebookPen },
    { href: "/first-principles", label: "First Principles", icon: Sparkles },
    { href: "/evals", label: "Evals Engineering", icon: FlaskConical },
    { href: "/rl", label: "Reinforcement Learning", icon: Network },
    { href: "/rlhf", label: "RLHF & Post-Training", icon: Boxes },
    { href: "/papers", label: "Research Papers", icon: LibraryBig },
  ] },
  { group: "Laboratory", items: [
    { href: "/experiments", label: "Experiments", icon: ChartNoAxesCombined },
    { href: "/lab", label: "Coding Lab", icon: SquareTerminal },
    { href: "/projects", label: "Projects", icon: FolderGit2 },
    { href: "/benchmarks", label: "Benchmarks", icon: BookOpenText },
  ] },
  { group: "Personal", items: [
    { href: "/tasks", label: "Task Board", icon: ListTodo },
    { href: "/progress", label: "My Progress", icon: CircleHelp },
    { href: "/portfolio", label: "Research Portfolio", icon: ChartNoAxesCombined },
  ] },
];

function ThemeToggle() {
  const [dark, setDark] = useState(false);
  useEffect(() => {
    const stored = window.localStorage.getItem("eurl_theme");
    const isDark = stored ? stored === "dark" : false;
    document.documentElement.classList.toggle("dark", isDark);
    setDark(isDark);
  }, []);
  function toggle() {
    const next = !dark;
    setDark(next);
    document.documentElement.classList.toggle("dark", next);
    window.localStorage.setItem("eurl_theme", next ? "dark" : "light");
  }
  return (
    <Tooltip>
      <TooltipTrigger asChild>
        <Button variant="ghost" size="icon" onClick={toggle} aria-label="Toggle theme">
          {dark ? <Moon className="h-4 w-4" /> : <Sun className="h-4 w-4" />}
        </Button>
      </TooltipTrigger>
      <TooltipContent>{dark ? "Switch to light" : "Switch to dark"}</TooltipContent>
    </Tooltip>
  );
}

export default function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const [user, setUser] = useState<User | null>(null);
  const [ready, setReady] = useState(false);
  const [open, setOpen] = useState(false);

  useEffect(() => {
    if (!getToken()) { setReady(true); return; }
    get<User>("/api/auth/me").then(setUser).catch(() => setToken(null)).finally(() => setReady(true));
  }, [pathname]);

  if (pathname === "/login" || pathname === "/register") return <>{children}</>;

  return (
    <div className="min-h-screen lg:grid lg:grid-cols-[250px_1fr]">
      {open && <button className="fixed inset-0 z-30 bg-black/60 lg:hidden" onClick={() => setOpen(false)} aria-label="Close navigation" />}
      <aside className={cn(
        "fixed inset-y-0 left-0 z-40 w-[250px] border-r border-border bg-card lg:sticky lg:top-0 lg:h-screen lg:translate-x-0",
        open ? "translate-x-0" : "-translate-x-full"
      )}>
        <div className="flex h-full flex-col">
          <div className="flex items-center gap-3 px-4 py-5">
            <div className="grid h-9 w-9 place-items-center rounded-md bg-primary font-mono text-sm font-bold text-primary-foreground">Σ</div>
            <div className="min-w-0">
              <div className="truncate text-[13px] font-semibold leading-tight">Evals &amp; RL University</div>
              <div className="truncate text-[10px] uppercase tracking-widest text-muted-foreground">Engineering Laboratory</div>
            </div>
          </div>
          <Separator />
          <ScrollArea className="min-h-0 flex-1 px-3 py-4">
            <nav className="space-y-5">
              {NAV.map((section) => (
                <div key={section.group}>
                  <div className="label mb-1.5 px-2">{section.group}</div>
                  <div className="space-y-0.5">
                    {section.items.map((item) => {
                      const active = item.href === "/" ? pathname === "/" : pathname.startsWith(item.href);
                      const Icon = item.icon;
                      return (
                        <Link key={item.href} href={item.href} onClick={() => setOpen(false)}
                          className={cn(
                            "group flex items-center gap-2.5 rounded-md px-2.5 py-2 text-[13px] transition-colors",
                            active ? "bg-primary text-primary-foreground" : "text-muted-foreground hover:bg-accent hover:text-accent-foreground"
                          )}>
                          <Icon className="h-4 w-4 shrink-0" />
                          <span className="truncate">{item.label}</span>
                          {active && <ChevronRight className="ml-auto h-3.5 w-3.5 opacity-70" />}
                        </Link>
                      );
                    })}
                  </div>
                </div>
              ))}
            </nav>
          </ScrollArea>
          <div className="border-t border-border px-4 py-4">
            <Badge variant="outline" className="font-mono">EVIDENCE &gt; CLICKS</Badge>
            <p className="mt-2 text-[10px] leading-4 text-muted-foreground">Code · experiments · explanations · reproductions</p>
          </div>
        </div>
      </aside>

      <div className="flex min-w-0 flex-col">
        <header className="sticky top-0 z-30 flex h-14 items-center gap-2 border-b border-border bg-background/90 px-4 backdrop-blur lg:px-8">
          <Button variant="ghost" size="icon" className="lg:hidden" onClick={() => setOpen(!open)} aria-label="Toggle navigation">
            <Menu className="h-5 w-5" />
          </Button>
          <div className="min-w-0 flex-1 truncate font-mono text-xs text-muted-foreground">
            {pathname === "/" ? "overview" : pathname.replace(/^\//, "")}
          </div>
          <ThemeToggle />
          <Separator orientation="vertical" className="mx-1 h-5" />
          {ready && (user ? (
            <div className="flex items-center gap-2">
              <span className="hidden text-xs text-muted-foreground sm:inline">{user.display_name}</span>
              <Tooltip>
                <TooltipTrigger asChild>
                  <Button variant="ghost" size="icon" onClick={async () => {
                    const token = getToken();
                    if (token) await api(`/api/auth/logout?token=${encodeURIComponent(token)}`, { method: "POST" }).catch(() => {});
                    setToken(null); setUser(null); window.location.href = "/login";
                  }} aria-label="Sign out"><LogOut className="h-4 w-4" /></Button>
                </TooltipTrigger>
                <TooltipContent>Sign out</TooltipContent>
              </Tooltip>
            </div>
          ) : (
            <Button asChild size="sm"><Link href="/login">Sign in</Link></Button>
          ))}
        </header>
        <main className="mx-auto w-full max-w-[1180px] flex-1 px-4 py-7 lg:px-8 lg:py-10">{children}</main>
      </div>
    </div>
  );
}
