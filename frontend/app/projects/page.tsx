"use client";

import { useEffect, useState } from "react";
import { Check, FolderGit2 } from "lucide-react";
import { get, put, getToken } from "@/lib/api";
import { Badge, Button, Card, CardContent, CardHeader, CardTitle, ErrorBox, PageHeader } from "@/components/ui";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { ScrollArea } from "@/components/ui/scroll-area";

export default function ProjectsPage() {
  const [projects, setProjects] = useState<any[]>([]);
  const [level, setLevel] = useState("");
  const [active, setActive] = useState<any>(null);
  const [progress, setProgress] = useState<any[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { get<any[]>(`/api/projects/?level=${level}`).then(setProjects).catch((e) => setError(e.message)); }, [level]);
  useEffect(() => {
    if (!active || !getToken()) { setProgress([]); return; }
    get<any[]>(`/api/projects/${active.slug}/progress`).then(setProgress).catch(() => setProgress([]));
  }, [active]);

  async function complete(index: number) {
    try {
      await put(`/api/projects/${active.slug}/progress`, {
        milestone_index: index, status: "completed",
        evidence: `Verified locally at ${new Date().toISOString()}`, notes: "Implementation and tests reviewed.",
      });
      setProgress(await get<any[]>(`/api/projects/${active.slug}/progress`));
    } catch (e) { setError((e as Error).message); }
  }

  const FIELDS = [
    ["problem", "Problem statement"], ["motivation", "Real-world motivation"], ["prerequisites", "Prerequisites"],
    ["architecture", "Technical architecture"], ["math_foundations", "Mathematical foundations"],
    ["tests", "Test cases"], ["expected_outputs", "Expected outputs"], ["criteria", "Evaluation criteria"],
    ["debugging", "Debugging challenges"], ["extensions", "Extension tasks"], ["deliverable", "Final deliverable"],
    ["readme_template", "README template"], ["report_template", "Research report template"],
  ];
  const done = (i: number) => progress.some((p) => p.milestone_index === i && p.status === "completed");

  return (
    <div>
      <PageHeader eyebrow="Project marketplace" title="Engineering projects"
        description="Thirty project briefs with architecture, milestones, tests, debugging tasks, evaluation criteria and deliverables."
        action={<Badge variant="outline" className="font-mono">{projects.length} projects</Badge>} />
      <ErrorBox message={error} />
      <div className="mb-5 flex flex-wrap gap-2">
        {["", "beginner", "intermediate", "advanced", "research-grade"].map((l) => (
          <Button key={l} size="sm" variant={level === l ? "default" : "outline"} onClick={() => setLevel(l)}>{l || "all levels"}</Button>
        ))}
      </div>
      <div className="grid gap-6 lg:grid-cols-[320px_minmax(0,1fr)]">
        <Card className="p-2">
          <ScrollArea className="h-[72vh]">
            <div className="space-y-1.5 pr-2">
              {projects.map((p) => (
                <button key={p.id} onClick={() => { setActive(p); setProgress([]); }}
                  className={`block w-full rounded-md border p-3 text-left transition-colors ${active?.id === p.id ? "border-primary bg-accent" : "border-transparent hover:bg-accent/60"}`}>
                  <div className="text-sm font-medium leading-snug">{p.title}</div>
                  <div className="mt-2 flex gap-1.5">
                    <Badge variant="secondary" className="capitalize">{p.level}</Badge>
                    <Badge variant="muted">{p.milestones.length} milestones</Badge>
                  </div>
                </button>
              ))}
            </div>
          </ScrollArea>
        </Card>

        <div className="min-w-0">
          {!active ? (
            <Card className="grid place-items-center p-14 text-center text-sm text-muted-foreground">
              <div><FolderGit2 className="mx-auto mb-3 h-6 w-6" />Select a project to view its brief.</div>
            </Card>
          ) : (
            <Card className="p-6">
              <div className="space-y-2">
                <Badge variant="muted" className="capitalize">{active.level}</Badge>
                <h2 className="text-xl font-semibold tracking-tight">{active.title}</h2>
              </div>
              <Accordion type="multiple" className="mt-5">
                {FIELDS.filter(([k]) => active[k]).map(([key, label]) => (
                  <AccordionItem key={key} value={key}>
                    <AccordionTrigger>{label}</AccordionTrigger>
                    <AccordionContent className="whitespace-pre-wrap">{active[key]}</AccordionContent>
                  </AccordionItem>
                ))}
              </Accordion>
              <div className="mt-6 border-t border-border pt-5">
                <div className="label mb-3">Implementation milestones</div>
                <div className="space-y-2">
                  {active.milestones.map((m: string, i: number) => (
                    <div key={i} className="flex items-center justify-between gap-3 rounded-md border border-border bg-muted/30 px-3 py-2 text-sm">
                      <span className={done(i) ? "text-muted-foreground line-through" : ""}>{i + 1}. {m}</span>
                      <Button size="sm" variant={done(i) ? "outline" : "default"} disabled={done(i) || !getToken()} onClick={() => complete(i)}>
                        {done(i) ? <><Check className="h-3.5 w-3.5" /> done</> : "Mark evidence"}
                      </Button>
                    </div>
                  ))}
                </div>
              </div>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}
