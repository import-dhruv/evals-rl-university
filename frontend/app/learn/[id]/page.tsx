"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { ArrowLeft, BookOpen, ChartNoAxesCombined, FlaskConical, SquareTerminal } from "lucide-react";
import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { get, post, getToken } from "@/lib/api";
import { Badge, Button, Card, CardContent, CardHeader, CardTitle, ErrorBox, Markdown, Separator } from "@/components/ui";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Input } from "@/components/ui/input";
import VisualPanel from "@/components/VisualPanel";
import CodeLab from "@/components/CodeLab";

export default function LessonPage() {
  const { id } = useParams<{ id: string }>();
  const [lesson, setLesson] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [catalogue, setCatalogue] = useState<any[]>([]);
  const [algo, setAlgo] = useState("");
  const [result, setResult] = useState<any>(null);
  const [busy, setBusy] = useState(false);
  const [seed, setSeed] = useState(0);

  useEffect(() => {
    get(`/api/curriculum/lessons/${id}`).then((l) => {
      setLesson(l);
      get<any[]>("/api/experiments/catalogue").then((c) => {
        setCatalogue(c);
        const preferred = l.visual_type === "gd_path" ? "gradient_descent"
          : l.visual_type === "monte_carlo" ? "monte_carlo"
          : l.visual_type === "bandit_curves" ? "epsilon_greedy"
          : l.visual_type === "reward_hacking" ? "reward_hacking"
          : l.visual_type === "dpo_shift" ? "dpo_toy"
          : l.module?.track === "RLHF" ? "bradley_terry" : "q_learning";
        setAlgo(c.some((x) => x.name === preferred) ? preferred : c[0]?.name || "");
      });
    }).catch((e) => setError(e.message));
  }, [id]);

  async function runExperiment() {
    setBusy(true); setError(null);
    try {
      const r = await post("/api/experiments/", { algorithm: algo, config: {}, seed, title: lesson?.title });
      setResult(r);
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  const series = result?.series || {};
  const chartData: any[] = series.reward?.map((v: number, i: number) => ({ x: series.episodes?.[i] ?? i, reward: v }))
    || series.average_reward?.map((v: number, i: number) => ({ x: series.steps?.[i] ?? i, reward: v }))
    || series.loss?.map((v: number, i: number) => ({ x: series.step?.[i] ?? i, loss: v }))
    || series.path?.map((p: any, i: number) => ({ x: i, value: p.value }))
    || [];
  const chartKey = chartData.length ? Object.keys(chartData[0]).find((k) => k !== "x") || "value" : "reward";

  return (
    <div>
      <ErrorBox message={error} />
      {!lesson && !error && <p className="text-sm text-muted-foreground">Loading lesson…</p>}
      {lesson && (
        <>
          <div className="mb-6 flex flex-wrap items-start justify-between gap-4">
            <div className="min-w-0 space-y-2">
              <div className="flex flex-wrap items-center gap-2">
                <Badge variant="outline" className="font-mono uppercase">{lesson.module.track}</Badge>
                <Badge variant="muted">{lesson.module.title}</Badge>
                <Badge variant={lesson.status === "active" ? "default" : "muted"}>{lesson.status}</Badge>
              </div>
              <h1 className="text-2xl font-semibold tracking-tight sm:text-3xl">{lesson.title}</h1>
              <p className="text-sm text-muted-foreground">{lesson.estimated_minutes} min · read → observe → implement → test → experiment → explain</p>
              <p className="text-xs text-muted-foreground">New to the theory? <Link className="underline" href="/first-principles">Start with First Principles</Link> — every idea built from everyday examples.</p>
            </div>
            <Button asChild variant="outline" size="sm"><Link href="/paths"><ArrowLeft className="h-4 w-4" /> All paths</Link></Button>
          </div>

          <Tabs defaultValue="content" className="space-y-5">
            <TabsList className="grid h-auto w-full grid-cols-2 gap-1 sm:grid-cols-4">
              <TabsTrigger value="content"><BookOpen className="h-4 w-4" /> Read</TabsTrigger>
              <TabsTrigger value="visual"><ChartNoAxesCombined className="h-4 w-4" /> Observe</TabsTrigger>
              <TabsTrigger value="code" disabled={!lesson.exercise}><SquareTerminal className="h-4 w-4" /> Implement</TabsTrigger>
              <TabsTrigger value="experiment"><FlaskConical className="h-4 w-4" /> Experiment</TabsTrigger>
            </TabsList>

            <TabsContent value="content">
              <Card><CardContent className="pt-5"><Markdown>{lesson.content_markdown}</Markdown></CardContent></Card>
            </TabsContent>

            <TabsContent value="visual"><VisualPanel kind={lesson.visual_type} /></TabsContent>

            <TabsContent value="code">
              {lesson.exercise ? <CodeLab exercise={lesson.exercise} lessonId={lesson.id} /> : (
                <Card><CardContent className="py-10 text-center text-sm text-muted-foreground">No graded exercise is attached to this lesson yet.</CardContent></Card>
              )}
            </TabsContent>

            <TabsContent value="experiment">
              <Card>
                <CardHeader>
                  <CardTitle>Run a real, seeded computation</CardTitle>
                  <p className="text-xs text-muted-foreground">Results are stored with algorithm, config, seed and metrics. No hardcoded curves.</p>
                </CardHeader>
                <CardContent>
                  {!getToken() ? (
                    <p className="text-sm text-muted-foreground"><Link className="underline" href="/login">Sign in</Link> to run and save experiments.</p>
                  ) : (
                    <>
                      <div className="flex flex-wrap items-end gap-3">
                        <label className="min-w-52 flex-1 space-y-1.5 text-xs text-muted-foreground">
                          Algorithm
                          <select className="input" value={algo} onChange={(e) => setAlgo(e.target.value)}>
                            {catalogue.map((c) => <option key={c.name} value={c.name}>{c.title} ({c.track})</option>)}
                          </select>
                        </label>
                        <label className="w-24 space-y-1.5 text-xs text-muted-foreground">
                          Seed
                          <Input type="number" value={seed} onChange={(e) => setSeed(Number(e.target.value))} />
                        </label>
                        <Button onClick={runExperiment} disabled={busy || !algo}>{busy ? "Running…" : "Run experiment"}</Button>
                      </div>
                      {algo && catalogue.find((c) => c.name === algo) && (
                        <p className="mt-3 text-xs text-muted-foreground">{catalogue.find((c) => c.name === algo)?.description}</p>
                      )}
                      {result && (
                        <div className="mt-5 space-y-4">
                          <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
                            {Object.entries(result.metrics || {}).filter(([, v]) => typeof v !== "object").map(([k, v]) => (
                              <div key={k} className="rounded-md border border-border bg-muted/40 p-3">
                                <div className="text-[11px] text-muted-foreground">{k.replace(/_/g, " ")}</div>
                                <div className="font-mono text-sm">{typeof v === "number" ? Number(v).toFixed(4) : String(v)}</div>
                              </div>
                            ))}
                          </div>
                          {chartData.length > 0 && (
                            <div className="h-56 w-full">
                              <ResponsiveContainer width="100%" height="100%">
                                <LineChart data={chartData} margin={{ top: 8, right: 12, left: 0, bottom: 4 }}>
                                  <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" />
                                  <XAxis dataKey="x" stroke="hsl(var(--muted-foreground))" tick={{ fontSize: 11 }} />
                                  <YAxis stroke="hsl(var(--muted-foreground))" tick={{ fontSize: 11 }} width={50} />
                                  <Tooltip contentStyle={{ background: "hsl(var(--popover))", border: "1px solid hsl(var(--border))", fontSize: 11 }} />
                                  <Line type="monotone" dataKey={chartKey} stroke="hsl(var(--primary))" dot={false} isAnimationActive={false} />
                                </LineChart>
                              </ResponsiveContainer>
                            </div>
                          )}
                          <Separator />
                          <p className="font-mono text-[11px] text-muted-foreground">Run ID {result.id} · seed {result.seed} · {result.duration_ms} ms</p>
                          <Button asChild variant="outline" size="sm"><Link href={`/experiments?run=${result.id}`}>Open full result →</Link></Button>
                        </div>
                      )}
                    </>
                  )}
                </CardContent>
              </Card>
            </TabsContent>
          </Tabs>
        </>
      )}
    </div>
  );
}
