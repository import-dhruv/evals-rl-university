"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { get, post, getToken } from "@/lib/api";
import { ErrorBox, Markdown, PageHeader } from "@/components/ui";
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
  const [evidenceVersion, setEvidenceVersion] = useState(0);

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
          : l.visual_type === "judge_bias" ? "epsilon_greedy"
          : l.visual_type === "ppo_clip" ? "reward_hacking"
          : l.module?.track === "RLHF" ? "preferences" : "q_learning";
        setAlgo(c.some((x) => x.name === preferred) ? preferred : c[0]?.name || "");
      });
    }).catch((e) => setError(e.message));
  }, [id]);

  async function runExperiment() {
    setBusy(true); setError(null);
    try {
      const r = await post("/api/experiments/", { algorithm: algo, config: {}, seed: 0, title: lesson?.title });
      setResult(r);
      setEvidenceVersion((v) => v + 1);
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  const series = result?.series || {};
  const chartData: any[] = series.reward?.map((v: number, i: number) => ({ x: series.episodes?.[i] ?? i, reward: v }))
    || series.average_reward?.map((v: number, i: number) => ({ x: series.steps?.[i] ?? i, reward: v }))
    || series.loss?.map((v: number, i: number) => ({ x: series.step?.[i] ?? i, loss: v }))
    || series.path?.map((p: any, i: number) => ({ x: i, value: p.value, x_pos: p.x }))
    || [];
  const chartKey = chartData.length ? Object.keys(chartData[0]).find((k) => k !== "x") || "value" : "reward";

  return (
    <div>
      <ErrorBox message={error} />
      {!lesson && !error && <p className="text-sm text-slate-500">Loading lesson…</p>}
      {lesson && (
        <>
          <PageHeader
            eyebrow={`${lesson.module.track} · ${lesson.module.title}`}
            title={lesson.title}
            description={`${lesson.estimated_minutes} min · ${lesson.status === "active" ? "active" : "planned"} lesson. Read, observe, implement, experiment, explain.`}
            action={<Link href="/paths" className="btn">← All paths</Link>}
          />

          <div className="grid gap-6 xl:grid-cols-[minmax(0,1fr)_300px]">
            <div className="min-w-0 space-y-6">
              <article className="card p-5 sm:p-7"><Markdown>{lesson.content_markdown}</Markdown></article>
              <VisualPanel key={`${lesson.id}-${evidenceVersion}`} kind={lesson.visual_type} />
              {lesson.exercise && (
                <CodeLab key={lesson.exercise.id} exercise={lesson.exercise} lessonId={lesson.id} onEvidence={() => setEvidenceVersion((v) => v + 1)} />
              )}

              <section className="card p-5">
                <div className="mb-1 label">Experiment</div>
                <h2 className="mb-1 text-sm font-semibold text-slate-200">Run a real, seeded computation</h2>
                <p className="mb-4 text-xs text-slate-500">Results are stored with algorithm, config, seed and metrics. No hardcoded curves.</p>
                {!getToken() ? (
                  <p className="text-sm text-slate-500"><Link className="text-accent-blue" href="/login">Sign in</Link> to run and save experiments.</p>
                ) : (
                  <>
                    <div className="flex flex-wrap items-end gap-3">
                      <label className="min-w-52 flex-1 text-[11px] text-slate-400">
                        Algorithm
                        <select className="input mt-1" value={algo} onChange={(e) => setAlgo(e.target.value)}>
                          {catalogue.map((c) => <option key={c.name} value={c.name}>{c.title} ({c.track})</option>)}
                        </select>
                      </label>
                      <button className="btn btn-primary" onClick={runExperiment} disabled={busy || !algo}>{busy ? "Running…" : "Run experiment"}</button>
                    </div>
                    {algo && catalogue.find((c) => c.name === algo) && (
                      <p className="mt-3 text-xs text-slate-500">{catalogue.find((c) => c.name === algo)?.description}</p>
                    )}
                    {result && (
                      <div className="mt-5 space-y-4">
                        <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
                          {Object.entries(result.metrics || {}).filter(([, v]) => typeof v !== "object").map(([k, v]) => (
                            <div key={k} className="rounded-md bg-ink-950 p-3">
                              <div className="text-[11px] text-slate-500">{k.replace(/_/g, " ")}</div>
                              <div className="font-mono text-sm text-slate-200">{typeof v === "number" ? Number(v).toFixed(4) : String(v)}</div>
                            </div>
                          ))}
                        </div>
                        {chartData.length > 0 && (
                          <div className="h-56 w-full">
                            <ResponsiveContainer width="100%" height="100%">
                              <LineChart data={chartData} margin={{ top: 8, right: 12, left: 0, bottom: 4 }}>
                                <CartesianGrid stroke="#252c34" strokeDasharray="3 3" />
                                <XAxis dataKey="x" stroke="#64748b" tick={{ fontSize: 11 }} />
                                <YAxis stroke="#64748b" tick={{ fontSize: 11 }} width={50} />
                                <Tooltip contentStyle={{ background: "#0b0d10", border: "1px solid #252c34", fontSize: 11 }} />
                                <Line type="monotone" dataKey={chartKey} stroke="#7c9cf5" dot={false} isAnimationActive={false} />
                              </LineChart>
                            </ResponsiveContainer>
                          </div>
                        )}
                        <p className="font-mono text-[11px] text-slate-600">Run ID: {result.id} · seed {result.seed} · {result.duration_ms} ms</p>
                        <Link href={`/experiments?run=${result.id}`} className="btn">Open full result →</Link>
                      </div>
                    )}
                  </>
                )}
              </section>
            </div>

            <aside className="space-y-4">
              <div className="card p-4">
                <div className="label mb-2">Workflow</div>
                <ol className="space-y-2 text-xs text-slate-400">
                  {["Read", "Observe", "Implement", "Test", "Experiment", "Explain"].map((s, i) => (
                    <li key={s} className="flex gap-2"><span className="font-mono text-accent-blue">{i + 1}</span>{s}</li>
                  ))}
                </ol>
              </div>
              <div className="card p-4">
                <div className="label mb-2">Lesson metadata</div>
                <dl className="space-y-2 text-xs">
                  <div className="flex justify-between"><dt className="text-slate-500">Visual</dt><dd className="font-mono text-slate-300">{lesson.visual_type}</dd></div>
                  <div className="flex justify-between"><dt className="text-slate-500">Exercise</dt><dd className="text-slate-300">{lesson.exercise ? "yes" : "no"}</dd></div>
                  <div className="flex justify-between"><dt className="text-slate-500">Status</dt><dd className="text-slate-300">{lesson.status}</dd></div>
                </dl>
              </div>
              <div className="card p-4 text-xs leading-5 text-slate-500">
                Mastery requires working code, passing tests, a stored experiment and a written explanation. Clicking through this page earns nothing.
              </div>
            </aside>
          </div>
        </>
      )}
    </div>
  );
}
