"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { Check, Circle, ListTodo, Search, Square } from "lucide-react";
import { get, put, getToken } from "@/lib/api";
import { Badge, Button, Card, ErrorBox, PageHeader, StatCard } from "@/components/ui";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "@/components/ui/dialog";
import { Label } from "@/components/ui/label";
import { ScrollArea } from "@/components/ui/scroll-area";

type Task = {
  id: string; title: string; category: string; role: string; level: string;
  description: string; deliverable: string; status: string; evidence: string; notes: string;
};

const STATUS_STYLE: Record<string, string> = {
  todo: "bg-muted text-muted-foreground",
  in_progress: "border-border bg-accent text-accent-foreground",
  done: "bg-primary text-primary-foreground",
  blocked: "border-destructive text-destructive",
};

export default function TasksPage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [summary, setSummary] = useState<any>(null);
  const [total, setTotal] = useState(0);
  const [allCategories, setAllCategories] = useState<string[]>([]);
  const [plan, setPlan] = useState<any>(null);
  const offsetRef = useRef(0);
  const [error, setError] = useState<string | null>(null);
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("");
  const [level, setLevel] = useState("");
  const [active, setActive] = useState<Task | null>(null);
  const [draft, setDraft] = useState({ status: "todo", evidence: "", notes: "" });
  const [saving, setSaving] = useState(false);

  const load = useCallback(async (reset: boolean) => {
    if (reset) offsetRef.current = 0;
    const params = new URLSearchParams({ role: "", category, level, q: query, limit: "100", offset: String(offsetRef.current) });
    try {
      const data = await get<{ items: Task[]; total: number }>(`/api/tasks/?${params}`);
      setTasks((prev) => reset ? data.items : [...prev, ...data.items]);
      setTotal(data.total);
      offsetRef.current += data.items.length;
    } catch (e) { setError((e as Error).message); }
    if (getToken()) get("/api/tasks/progress").then(setSummary).catch(() => {});
  }, [category, level, query]);

  useEffect(() => { load(true); }, [load]);
  useEffect(() => { get<string[]>("/api/tasks/categories").then(setAllCategories).catch(() => {}); }, []);
  useEffect(() => { if (getToken()) get("/api/tasks/plan?hours_per_day=2").then(setPlan).catch(() => {}); }, [summary]);

  const categories = allCategories;
  const grouped = useMemo(() => {
    const map = new Map<string, Task[]>();
    for (const t of tasks) map.set(t.category, [...(map.get(t.category) || []), t]);
    return Array.from(map.entries()).sort(([a], [b]) => a.localeCompare(b));
  }, [tasks]);

  function open(task: Task) {
    setActive(task);
    setDraft({ status: task.status, evidence: task.evidence, notes: task.notes });
  }

  async function save() {
    if (!active) return;
    setSaving(true); setError(null);
    try {
      await put(`/api/tasks/${active.id}`, draft);
      setActive(null);
      load(true);
    } catch (e) { setError((e as Error).message); }
    finally { setSaving(false); }
  }

  function renderList(list: Task[]) {
    if (!list.length) return <p className="py-6 text-sm text-muted-foreground">No tasks match these filters.</p>;
    const groups = new Map<string, Task[]>();
    for (const t of list) groups.set(t.category, [...(groups.get(t.category) || []), t]);
    return (
      <Accordion type="multiple" defaultValue={Array.from(groups.keys())}>
        {Array.from(groups.entries()).sort(([a], [b]) => a.localeCompare(b)).map(([name, items]) => (
          <AccordionItem key={name} value={name}>
            <AccordionTrigger className="text-sm">
              <span className="flex items-center gap-2">{name} <Badge variant="muted">{items.length}</Badge></span>
            </AccordionTrigger>
            <AccordionContent>
              <div className="space-y-2 pt-1">
                {items.map((t) => (
                  <button key={t.id} onClick={() => open(t)} className="flex w-full items-start gap-3 rounded-md border border-border bg-muted/20 p-3 text-left transition-colors hover:bg-accent">
                    <span className={`mt-0.5 grid h-5 w-5 shrink-0 place-items-center rounded-sm ${STATUS_STYLE[t.status]}`}>
                      {t.status === "done" ? <Check className="h-3 w-3" /> : t.status === "in_progress" ? <Square className="h-3 w-3" /> : <Circle className="h-3 w-3" />}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span className="flex flex-wrap items-center gap-2">
                        <span className={`text-sm font-medium ${t.status === "done" ? "text-muted-foreground line-through" : ""}`}>{t.title}</span>
                        <Badge variant="outline" className="capitalize">{t.level}</Badge>
                        {t.status !== "todo" && <Badge variant="muted" className="capitalize">{t.status.replace("_", " ")}</Badge>}
                      </span>
                      <span className="mt-1 block text-xs leading-5 text-muted-foreground">{t.description}</span>
                      <span className="mt-1 block font-mono text-[10px] text-muted-foreground">Deliverable: {t.deliverable}</span>
                    </span>
                  </button>
                ))}
              </div>
            </AccordionContent>
          </AccordionItem>
        ))}
      </Accordion>
    );
  }

  return (
    <div>
      <PageHeader eyebrow="Career backlog" title="RL Engineer & Researcher Task Board"
        description="Every practical and research task in this field, organised by role and category. Completion requires an evidence artifact — never a click."
        action={<Badge variant="outline" className="font-mono">{total.toLocaleString()} tasks</Badge>} />
      <ErrorBox message={error} />
      {!getToken() && (
        <div className="mb-5 rounded-md border border-border bg-muted/30 px-4 py-3 text-sm">
          You can browse the backlog. <Link className="underline" href="/login">Sign in</Link> to track status and record evidence.
        </div>
      )}

      <div className="mb-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        <StatCard label="Engineer tasks" value={summary?.done_by_role?.engineer ?? 0} hint="with accepted evidence" />
        <StatCard label="Researcher tasks" value={summary?.done_by_role?.researcher ?? 0} hint="with accepted evidence" />
        <StatCard label="In progress" value={summary?.statuses?.in_progress ?? 0} />
        <StatCard label="Tracked" value={summary?.tracked ?? 0} />
      </div>

      {plan && (
        <Card className="mb-5 p-4">
          <div className="label mb-2">Today's suggested sequence · {plan.hours_per_day} h/day · {plan.remaining.toLocaleString()} remaining</div>
          <div className="space-y-1">
            {plan.daily.map((t: Task) => <div key={t.id} className="truncate text-xs text-muted-foreground">• {t.title}</div>)}
          </div>
        </Card>
      )}

      <div className="mb-5 flex flex-wrap gap-3">
        <div className="relative min-w-52 flex-1">
          <Search className="absolute left-2.5 top-2.5 h-4 w-4 text-muted-foreground" />
          <Input className="pl-9" placeholder="Search tasks…" value={query} onChange={(e) => setQuery(e.target.value)} />
        </div>
        <select className="input max-w-52" value={category} onChange={(e) => setCategory(e.target.value)}>
          <option value="">All categories ({categories.length})</option>
          {categories.map((c) => <option key={c}>{c}</option>)}
        </select>
        <select className="input max-w-40" value={level} onChange={(e) => setLevel(e.target.value)}>
          <option value="">All levels</option>
          {["beginner", "intermediate", "advanced", "research-grade"].map((l) => <option key={l}>{l}</option>)}
        </select>
      </div>

      <div className="mb-4 flex items-center justify-between text-xs text-muted-foreground">
        <span>Showing {tasks.length.toLocaleString()} of {total.toLocaleString()} tasks</span>
        {tasks.length < total && <Button variant="outline" size="sm" onClick={() => load(false)}>Load more</Button>}
      </div>

      <Tabs defaultValue="all">
        <TabsList>
          <TabsTrigger value="all"><ListTodo className="h-4 w-4" /> All</TabsTrigger>
          <TabsTrigger value="engineer">RL Engineer</TabsTrigger>
          <TabsTrigger value="researcher">RL Researcher</TabsTrigger>
        </TabsList>
        {(["all", "engineer", "researcher"] as const).map((role) => (
          <TabsContent key={role} value={role}>
            <Card className="p-4">
              <ScrollArea className="h-[70vh] pr-2">
                {renderList(role === "all" ? tasks : tasks.filter((t) => t.role === role))}
              </ScrollArea>
            </Card>
          </TabsContent>
        ))}
      </Tabs>

      <Dialog open={!!active} onOpenChange={(open) => !open && setActive(null)}>
        <DialogContent>
          <DialogHeader>
            <DialogTitle>{active?.title}</DialogTitle>
            <DialogDescription>{active?.description}</DialogDescription>
          </DialogHeader>
          <div className="space-y-4">
            <div className="space-y-2">
              <Label>Status</Label>
              <select className="input" value={draft.status} onChange={(e) => setDraft({ ...draft, status: e.target.value })}>
                {["todo", "ready", "learning", "theory_completed", "implementation_completed", "assessment_passed", "research_applied", "mastered", "in_progress", "done", "blocked"].map((s) => <option key={s}>{s}</option>)}
              </select>
            </div>
            <div className="space-y-2">
              <Label>Evidence (required for "done", 20+ characters)</Label>
              <Textarea rows={4} value={draft.evidence} onChange={(e) => setDraft({ ...draft, evidence: e.target.value })}
                placeholder="Link to a repo, experiment ID, report, or describe the artifact you produced." />
            </div>
            <div className="space-y-2">
              <Label>Notes</Label>
              <Textarea rows={2} value={draft.notes} onChange={(e) => setDraft({ ...draft, notes: e.target.value })} />
            </div>
            <p className="text-xs text-muted-foreground">Deliverable: {active?.deliverable}</p>
          </div>
          <DialogFooter>
            <Button variant="outline" onClick={() => setActive(null)}>Cancel</Button>
            <Button onClick={save} disabled={saving}>{saving ? "Saving…" : "Save progress"}</Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
    </div>
  );
}
