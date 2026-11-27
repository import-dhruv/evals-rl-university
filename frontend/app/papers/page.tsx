"use client";

import { useEffect, useState } from "react";
import { ExternalLink, FileText, Search } from "lucide-react";
import { get, put, getToken } from "@/lib/api";
import { Badge, Button, Card, ErrorBox, PageHeader } from "@/components/ui";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Label } from "@/components/ui/label";

const SECTIONS = [
  ["problem", "Problem"], ["motivation", "Motivation"], ["math_foundations", "Mathematical foundations"],
  ["methodology", "Methodology"], ["datasets", "Datasets"], ["results_summary", "Results summary"],
  ["limitations", "Limitations"], ["followups", "Follow-up research"],
];

export default function PapersPage() {
  const [papers, setPapers] = useState<any[]>([]);
  const [query, setQuery] = useState("");
  const [track, setTrack] = useState("");
  const [active, setActive] = useState<any>(null);
  const [workspace, setWorkspace] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    get<any[]>(`/api/papers/?q=${encodeURIComponent(query)}&track=${encodeURIComponent(track)}`).then(setPapers).catch((e) => setError(e.message));
  }, [query, track]);

  useEffect(() => {
    if (!active || !getToken()) { setWorkspace(null); return; }
    get(`/api/papers/${active.id}/reproduction`).then(setWorkspace).catch(() => setWorkspace(null));
  }, [active]);

  async function save() {
    if (!workspace) return;
    try {
      await put(`/api/papers/${active.id}/reproduction`, workspace);
      setSaved(true);
      setTimeout(() => setSaved(false), 2000);
    } catch (e) { setError((e as Error).message); }
  }

  return (
    <div>
      <PageHeader eyebrow="Research laboratory" title="Research papers"
        description="Verified arXiv metadata with original structured notes. No fabricated citations, authors or results."
        action={<Badge variant="outline" className="font-mono">{papers.length} papers</Badge>} />
      <ErrorBox message={error} />
      <div className="mb-5 flex flex-wrap gap-3">
        <div className="relative max-w-sm flex-1">
          <Search className="absolute left-2.5 top-2.5 h-4 w-4 text-muted-foreground" />
          <Input className="pl-9" placeholder="Search title, abstract, problem…" value={query} onChange={(e) => setQuery(e.target.value)} />
        </div>
        <select className="input max-w-52" value={track} onChange={(e: React.ChangeEvent<HTMLSelectElement>) => setTrack(e.target.value)}>
          <option value="">All topics</option>
          {["rl", "rlhf", "evals", "agents", "reasoning", "alignment", "post-training", "foundations"].map((t) => <option key={t}>{t}</option>)}
        </select>
      </div>

      <div className="grid gap-6 lg:grid-cols-[340px_minmax(0,1fr)]">
        <Card className="p-2">
          <ScrollArea className="h-[72vh]">
            <div className="space-y-1.5 pr-2">
              {papers.map((p) => (
                <button key={p.id} onClick={() => { setActive(p); setWorkspace(null); }}
                  className={`block w-full rounded-md border p-3 text-left transition-colors ${active?.id === p.id ? "border-primary bg-accent" : "border-transparent hover:bg-accent/60"}`}>
                  <div className="text-sm font-medium leading-snug">{p.title}</div>
                  <div className="mt-2 flex flex-wrap gap-1.5 text-[10px]">
                    <Badge variant="outline" className="font-mono">arXiv:{p.arxiv_id}</Badge>
                    <Badge variant="muted">{p.published}</Badge>
                    <Badge variant="secondary" className="capitalize">{p.difficulty}</Badge>
                    <Badge variant={p.repro_status === "not_started" ? "muted" : "outline"}>{p.repro_status.replace(/_/g, " ")}</Badge>
                  </div>
                </button>
              ))}
            </div>
          </ScrollArea>
        </Card>

        <div className="min-w-0">
          {!active ? (
            <Card className="grid place-items-center p-14 text-center text-sm text-muted-foreground">
              <div><FileText className="mx-auto mb-3 h-6 w-6" />Select a paper to read its structured notes and reproduction workspace.</div>
            </Card>
          ) : (
            <Tabs defaultValue="notes">
              <TabsList>
                <TabsTrigger value="notes">Paper notes</TabsTrigger>
                <TabsTrigger value="repro">Reproduction workspace</TabsTrigger>
              </TabsList>
              <TabsContent value="notes">
                <Card className="p-6">
                  <div className="space-y-2">
                    <Badge variant="muted">{active.venue}</Badge>
                    <h2 className="text-xl font-semibold leading-snug tracking-tight">{active.title}</h2>
                    <p className="text-xs text-muted-foreground">{active.authors.join(", ")} · published {active.published}</p>
                    <div className="flex flex-wrap gap-3 pt-1 text-xs">
                      <a className="underline" href={active.official_url} target="_blank" rel="noreferrer">arXiv abstract <ExternalLink className="inline h-3 w-3" /></a>
                      <a className="underline" href={active.pdf_url} target="_blank" rel="noreferrer">PDF <ExternalLink className="inline h-3 w-3" /></a>
                    </div>
                  </div>
                  <p className="mt-5 rounded-md border border-border bg-muted/40 p-4 text-sm leading-6 text-muted-foreground">{active.abstract}</p>
                  <Accordion type="multiple" className="mt-5">
                    {SECTIONS.filter(([k]) => active[k]).map(([key, label]) => (
                      <AccordionItem key={key} value={key}>
                        <AccordionTrigger>{label}</AccordionTrigger>
                        <AccordionContent className="leading-6">{active[key]}</AccordionContent>
                      </AccordionItem>
                    ))}
                  </Accordion>
                </Card>
              </TabsContent>
              <TabsContent value="repro">
                <Card className="p-6">
                  {!getToken() ? <p className="text-sm text-muted-foreground"><a className="underline" href="/login">Sign in</a> to track a reproduction.</p> : workspace && (
                    <div className="space-y-4">
                      <div className="space-y-2">
                        <Label>Status</Label>
                        <select className="input" value={workspace.status} onChange={(e: React.ChangeEvent<HTMLSelectElement>) => setWorkspace({ ...workspace, status: e.target.value })}>
                          {["not_started", "in_progress", "reproduced", "deviation"].map((s) => <option key={s}>{s}</option>)}
                        </select>
                      </div>
                      <div className="space-y-2">
                        <Label>Notes</Label>
                        <Textarea rows={3} value={workspace.notes} onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setWorkspace({ ...workspace, notes: e.target.value })} />
                      </div>
                      <div className="space-y-2">
                        <Label>Deviations from the paper</Label>
                        <Textarea rows={3} value={workspace.deviations} onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setWorkspace({ ...workspace, deviations: e.target.value })} />
                      </div>
                      <div className="space-y-2">
                        <Label>Report (Markdown, 200+ characters to earn evidence)</Label>
                        <Textarea className="font-mono text-[11px]" rows={8} value={workspace.report_markdown} onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setWorkspace({ ...workspace, report_markdown: e.target.value })} />
                      </div>
                      <div className="flex items-center gap-3">
                        <Button onClick={save}>Save workspace</Button>
                        {saved && <span className="text-xs text-muted-foreground">Saved · evidence recorded if report is complete</span>}
                      </div>
                    </div>
                  )}
                </Card>
              </TabsContent>
            </Tabs>
          )}
        </div>
      </div>
    </div>
  );
}
