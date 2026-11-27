"use client";

import { Suspense, useCallback, useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";
import Link from "next/link";
import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { get, post, getToken } from "@/lib/api";
import { Badge, Button, ErrorBox, PageHeader } from "@/components/ui";
import { Input } from "@/components/ui/input";

export default function ExperimentsPage() {
  return <Suspense fallback={<div className="text-sm text-foreground0">Loading experiments…</div>}><ExperimentsInner /></Suspense>;
}

function ExperimentsInner() {
  const params = useSearchParams();
  const [catalogue, setCatalogue] = useState<any[]>([]);
  const [runs, setRuns] = useState<any[]>([]);
  const [selected, setSelected] = useState("");
  const [configText, setConfigText] = useState("{}");
  const [seed, setSeed] = useState(0);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  const loadRuns = useCallback(() => {
    if (!getToken()) return;
    get<any[]>("/api/experiments/").then(setRuns).catch(() => {});
  }, []);

  useEffect(() => {
    get<any[]>("/api/experiments/catalogue").then((c) => {
      setCatalogue(c);
      if (c.length) { setSelected(c[0].name); setConfigText(JSON.stringify(c[0].defaults, null, 2)); }
    }).catch((e) => setError(e.message));
    loadRuns();
    const runId = params.get("run");
    if (runId && getToken()) get(`/api/experiments/${runId}`).then(setResult).catch((e) => setError(e.message));
  }, [loadRuns, params]);

  function choose(name: string) {
    const item = catalogue.find((c) => c.name === name);
    setSelected(name);
    if (item) setConfigText(JSON.stringify(item.defaults, null, 2));
  }

  async function run() {
    setBusy(true); setError(null);
    try {
      const config = JSON.parse(configText);
      const r = await post("/api/experiments/", { algorithm: selected, config, seed, title: catalogue.find((c) => c.name === selected)?.title });
      setResult(r); loadRuns();
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  const series = result?.series || {};
  const numericKey = Object.keys(series).find((k) => Array.isArray(series[k]) && typeof series[k][0] === "number");
  const chartData = numericKey ? series[numericKey].map((v: number, i: number) => ({ x: i, value: v })) : [];

  return (
    <div>
      <PageHeader eyebrow="Experimentation lab" title="Experiments" description="Choose an algorithm, edit its real config, set a seed and inspect stored metrics, series and artifacts. Every run is reproducible." />
      <ErrorBox message={error} />
      {!getToken() ? (
        <div className="card p-6 text-sm text-muted-foreground"><Link href="/login" className="text-foreground">Sign in</Link> to run and store experiments.</div>
      ) : (
        <div className="grid gap-6 lg:grid-cols-[290px_minmax(0,1fr)]">
          <div className="space-y-4">
            <section className="card p-4">
              <div className="label mb-2">Algorithm catalogue</div>
              <div className="space-y-1">
                {catalogue.map((c) => (
                  <button key={c.name} onClick={() => choose(c.name)} className={`block w-full rounded-md px-2.5 py-2 text-left text-xs transition-colors ${selected === c.name ? "bg-accent text-foreground" : "text-muted-foreground hover:bg-accent/60"}`}>
                    <div className="flex items-center justify-between gap-2 font-medium"><span>{c.title}</span><Badge variant="muted">{c.track}</Badge></div>
                    <div className="text-[10px] text-muted-foreground">{c.level}</div>
                  </button>
                ))}
              </div>
            </section>
            <section className="card space-y-3 p-4">
              <div className="label">Run configuration</div>
              <label className="block text-[11px] text-muted-foreground">Config (JSON)
                <textarea className="input mt-1 font-mono text-[11px]" rows={9} value={configText} onChange={(e) => setConfigText(e.target.value)} />
              </label>
              <label className="block text-[11px] text-muted-foreground">Seed
                <input type="number" className="input mt-1" value={seed} onChange={(e) => setSeed(Number(e.target.value))} />
              </label>
              <Button className="w-full" onClick={run} disabled={busy}>{busy ? "Running…" : "Run experiment"}</Button>
            </section>
          </div>

          <div className="min-w-0 space-y-5">
            {result ? (
              <section className="card p-5">
                <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
                  <div>
                    <div className="label mb-1">Result · {result.algorithm}</div>
                    <h2 className="text-sm font-semibold text-foreground">{result.title || "Untitled run"}</h2>
                  </div>
                  <span className="font-mono text-[11px] text-muted-foreground">id {result.id} · seed {result.seed} · {result.duration_ms} ms</span>
                </div>
                <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
                  {Object.entries(result.metrics || {}).filter(([, v]) => typeof v !== "object").map(([k, v]) => (
                    <div key={k} className="rounded-md bg-muted/40 p-3">
                      <div className="text-[11px] text-foreground0">{k.replace(/_/g, " ")}</div>
                      <div className="font-mono text-sm text-foreground">{typeof v === "number" ? Number(v).toFixed(4) : String(v)}</div>
                    </div>
                  ))}
                </div>
                {chartData.length > 0 && (
                  <div className="mt-5 h-64 w-full">
                    <ResponsiveContainer width="100%" height="100%">
                      <LineChart data={chartData} margin={{ top: 8, right: 12, left: 0, bottom: 4 }}>
                        <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" />
                        <XAxis dataKey="x" stroke="hsl(var(--muted-foreground))" tick={{ fontSize: 11 }} />
                        <YAxis stroke="hsl(var(--muted-foreground))" tick={{ fontSize: 11 }} width={50} />
                        <Tooltip contentStyle={{ background: "hsl(var(--popover))", border: "1px solid hsl(var(--border))", fontSize: 11 }} />
                        <Line type="monotone" dataKey="value" stroke="hsl(var(--foreground))" dot={false} isAnimationActive={false} />
                      </LineChart>
                    </ResponsiveContainer>
                  </div>
                )}
                <details className="mt-4 border-t border-border pt-3 text-xs">
                  <summary className="cursor-pointer text-muted-foreground">Artifacts & logs</summary>
                  <pre className="mt-3 max-h-80 overflow-auto rounded bg-muted/40 p-3 font-mono text-[11px] text-muted-foreground">{JSON.stringify(result.artifacts, null, 2).slice(0, 6000)}{"\n\n"}{result.logs}</pre>
                </details>
              </section>
            ) : (
              <div className="card grid place-items-center p-10 text-center text-sm text-foreground0">Run an experiment or select a recent one to inspect it.</div>
            )}

            <section className="card p-5">
              <div className="label mb-3">Recent runs ({runs.length})</div>
              {runs.length ? (
                <div className="divide-y divide-border">
                  {runs.map((r) => (
                    <button key={r.id} onClick={() => setResult(r)} className="flex w-full items-center justify-between gap-3 py-2.5 text-left text-sm hover:text-foreground">
                      <span className="font-mono text-foreground">{r.algorithm}</span>
                      <span className="text-xs text-foreground0">seed {r.seed} · {new Date(r.created_at).toLocaleString()} · {r.duration_ms} ms</span>
                    </button>
                  ))}
                </div>
              ) : <p className="text-xs text-foreground0">No runs yet.</p>}
            </section>
          </div>
        </div>
      )}
    </div>
  );
}
