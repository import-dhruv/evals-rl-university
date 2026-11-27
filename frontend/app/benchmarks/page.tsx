"use client";

import { useEffect, useState } from "react";
import { get, post, getToken } from "@/lib/api";
import { Badge, Button, ErrorBox, PageHeader } from "@/components/ui";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";

export default function BenchmarksPage() {
  const [datasets, setDatasets] = useState<any[]>([]);
  const [dataset, setDataset] = useState("qa10");
  const [predictions, setPredictions] = useState("56\nParis\nwrong\n8");
  const [references, setReferences] = useState("56\nParis\n2x\n9");
  const [result, setResult] = useState<any>(null);
  const [history, setHistory] = useState<any[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    get<any[]>("/api/evals/datasets").then(setDatasets).catch(() => {});
    if (getToken()) get<any[]>("/api/evals/benchmarks").then(setHistory).catch(() => {});
  }, []);

  function loadDataset(slug: string) {
    setDataset(slug);
    get(`/api/evals/datasets/${slug}`).then((d: any) => {
      const answers = d.items.map((i: any) => i.answer ?? i.label ?? "");
      setReferences(answers.join("\n"));
      setPredictions(answers.map((a: string, i: number) => (i % 4 === 2 ? "wrong" : a)).join("\n"));
    }).catch(() => {});
  }

  async function run() {
    setError(null);
    try {
      const r = await post("/api/evals/benchmark/run", {
        benchmark: "em", dataset_version: "v1", config: { seed: 0 },
        predictions: predictions.split("\n").map((s) => s.trim()).filter(Boolean),
        references: references.split("\n").map((s) => s.trim()).filter(Boolean),
      });
      setResult(r);
      if (getToken()) get<any[]>("/api/evals/benchmarks").then(setHistory).catch(() => {});
    } catch (e) { setError((e as Error).message); }
  }

  return (
    <div>
      <PageHeader eyebrow="Evaluation laboratory" title="Benchmarks" description="Run exact-match evaluation on deterministic datasets and inspect every scored case. Runs are stored with dataset version and config." />
      <ErrorBox message={error} />
      <div className="grid gap-6 lg:grid-cols-2">
        <section className="card space-y-4 p-5">
          <div className="label">Benchmark runner</div>
          <label className="block text-[11px] text-muted-foreground">Dataset
            <select className="input mt-1" value={dataset} onChange={(e) => loadDataset(e.target.value)}>
              {datasets.map((d) => <option key={d.slug} value={d.slug}>{d.slug} ({d.size} cases, checksum {d.checksum.slice(0, 8)})</option>)}
            </select>
          </label>
          <label className="block text-[11px] text-muted-foreground">Predictions (one per line)
            <textarea className="input mt-1 min-h-32 font-mono text-[12px]" value={predictions} onChange={(e) => setPredictions(e.target.value)} />
          </label>
          <label className="block text-[11px] text-muted-foreground">References (one per line)
            <textarea className="input mt-1 min-h-32 font-mono text-[12px]" value={references} onChange={(e) => setReferences(e.target.value)} />
          </label>
          <Button className="w-full" onClick={run}>Run benchmark</Button>
          <p className="text-[11px] text-foreground0">Sign in to persist runs with their dataset version and config. Benchmark methodology is in the Evaluation Engineering path.</p>
        </section>

        <div className="space-y-5">
          {result && (
            <section className="card p-5">
              <div className="label mb-3">Result</div>
              <div className="grid grid-cols-3 gap-2 text-center">
                {[["exact match", result.exact_match], ["strict accuracy", result.strict_accuracy], ["cases", result.n]].map(([k, v]) => (
                  <div key={String(k)} className="rounded-md bg-muted/40 p-3"><div className="text-[10px] text-foreground0">{k}</div><div className="font-mono text-lg text-foreground">{typeof v === "number" ? v.toFixed(3) : v}</div></div>
                ))}
              </div>
              <div className="mt-4 max-h-64 space-y-1 overflow-y-auto font-mono text-[11px]">
                {result.per_case.map((c: any) => (
                  <div key={c.index} className="flex gap-3 rounded bg-muted/40 px-2 py-1">
                    <span className="text-muted-foreground">{c.index}</span>
                    <span className={c.correct ? "text-foreground" : "text-destructive"}>{c.correct ? "✓" : "✗"}</span>
                    <span className="text-foreground">{c.prediction}</span>
                    <span className="text-muted-foreground">≠</span>
                    <span className="text-muted-foreground">{c.reference}</span>
                  </div>
                ))}
              </div>
            </section>
          )}
          <section className="card p-5">
            <div className="label mb-3">Stored runs {history.length ? `(${history.length})` : ""}</div>
            {history.length ? history.map((h) => (
              <div key={h.id} className="flex justify-between border-b border-border py-2 text-xs last:border-0">
                <span className="font-mono text-foreground">{h.benchmark}</span>
                <span className="text-foreground0">{h.dataset_version} · EM {h.scores.exact_match.toFixed(3)}</span>
              </div>
            )) : <p className="text-xs text-foreground0">Sign in to store runs here.</p>}
          </section>
        </div>
      </div>
    </div>
  );
}
