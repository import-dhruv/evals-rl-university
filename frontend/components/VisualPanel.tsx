"use client";

import { useCallback, useEffect, useState } from "react";
import {
  CartesianGrid, Legend, Line, LineChart, Bar, BarChart, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from "recharts";
import { get, post } from "@/lib/api";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Slider } from "@/components/ui/slider";

const chartStyle = {
  background: "hsl(var(--popover))", border: "1px solid hsl(var(--border))", borderRadius: 8, fontSize: 11,
};

function Chart({ data, lines, bars, xKey }: {
  data: any[]; lines?: { key: string; color: string; name?: string }[]; bars?: { key: string; color: string; name?: string }[]; xKey: string;
}) {
  if (!data?.length) return <p className="text-xs text-foreground0">No data.</p>;
  return (
    <div className="h-64 w-full">
      <ResponsiveContainer width="100%" height="100%">
        {bars ? (
          <BarChart data={data} margin={{ top: 8, right: 12, bottom: 4, left: 0 }}>
            <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" />
            <XAxis dataKey={xKey} stroke="hsl(var(--muted-foreground))" tick={chartStyle} />
            <YAxis stroke="hsl(var(--muted-foreground))" tick={chartStyle} width={44} />
            <Tooltip contentStyle={chartStyle} />
            <Legend wrapperStyle={{ fontSize: 11 }} />
            {bars.map((b) => <Bar key={b.key} dataKey={b.key} fill={b.color} name={b.name || b.key} />)}
          </BarChart>
        ) : (
          <LineChart data={data} margin={{ top: 8, right: 12, bottom: 4, left: 0 }}>
            <CartesianGrid stroke="hsl(var(--border))" strokeDasharray="3 3" />
            <XAxis dataKey={xKey} stroke="hsl(var(--muted-foreground))" tick={chartStyle} />
            <YAxis stroke="hsl(var(--muted-foreground))" tick={chartStyle} width={44} />
            <Tooltip contentStyle={chartStyle} />
            <Legend wrapperStyle={{ fontSize: 11 }} />
            {(lines || []).map((l) => <Line key={l.key} type="monotone" dataKey={l.key} stroke={l.color} dot={false} strokeWidth={1.8} name={l.name || l.key} isAnimationActive={false} />)}
          </LineChart>
        )}
      </ResponsiveContainer>
    </div>
  );
}

function GridViz({ size, values, path, policy }: { size: number; values?: number[]; path?: { x: number; y: number }[]; policy?: number[] }) {
  const max = values?.length ? Math.max(...values.map(Math.abs), 1e-9) : 1;
  const arrows = ["↑", "→", "↓", "←"];
  const cells = Array.from({ length: size * size });
  return (
    <div className="flex flex-wrap items-start gap-6">
      <div className="grid gap-1" style={{ gridTemplateColumns: `repeat(${size}, 44px)` }}>
        {cells.map((_, i) => {
          const v = values?.[i] ?? 0;
          const intensity = max ? Math.min(1, Math.abs(v) / max) : 0;
          const bg = v >= 0 ? `rgba(92,200,166,${0.08 + intensity * 0.5})` : `rgba(224,123,132,${0.08 + intensity * 0.5})`;
          const isPath = path?.some((p) => p.x === i % size && p.y === Math.floor(i / size));
          return (
            <div key={i} title={`state ${i}, value ${v.toFixed(3)}${policy ? `, action ${policy[i]}` : ""}`}
              className={`grid h-11 w-11 place-items-center rounded border font-mono text-[11px] ${isPath ? "border-primary" : "border-border"}`}
              style={{ background: bg }}>
              <span className="text-foreground">{policy ? arrows[policy[i]] ?? "·" : v.toFixed(2)}</span>
            </div>
          );
        })}
      </div>
      {path && path.length > 0 && (
        <div className="text-xs text-foreground0">
          <div className="label mb-2">Trajectory</div>
          <div className="font-mono leading-5">
            {path.slice(0, 24).map((p, i) => <div key={i}>{String(i).padStart(2, "0")} → ({p.x},{p.y})</div>)}
          </div>
        </div>
      )}
    </div>
  );
}

export default function VisualPanel({ kind }: { kind: string }) {
  const [data, setData] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [params, setParams] = useState<Record<string, any>>({
    algorithm: "q_learning", size: 4, n_episodes: 250, epsilon: 0.1, seed: 0,
    lr: 0.05, func: "quartic", gap: 0.6, beta: 0.1,
    position_bias: 0, verbosity_bias: 0, self_preference: 0, n: 300,
  });
  const set = (k: string, v: any) => setParams((p) => ({ ...p, [k]: v }));

  const load = useCallback(async () => {
    setBusy(true); setError(null);
    try {
      if (kind === "judge_bias") {
        setData(await post("/api/evals/judge/bias", { n: params.n, position_bias: params.position_bias, verbosity_bias: params.verbosity_bias, self_preference: params.self_preference, seed: params.seed }));
      } else if (kind === "confusion_matrix") {
        setData(await post("/api/evals/evaluate", { dataset: "sentiment20", predicted: ["positive", "positive", "negative", "positive"], reference: ["positive", "negative", "negative", "negative"], metric: "report" }));
      } else if (kind === "confidence_intervals") {
        setData(await post("/api/evals/compare", { dataset: "sentiment20", model_a: ["positive", "positive", "negative", "negative", "positive", "positive"], model_b: ["positive", "negative", "negative", "negative", "positive", "positive"], reference: ["positive", "negative", "negative", "negative", "positive", "negative"] }));
      } else if (kind === "per_case_table") {
        setData(await post("/api/evals/evaluate", { dataset: "qa10", predicted: ["56", "Paris", "2x", "8"], reference: ["56", "Paris", "2x", "9"], metric: "exact_match" }));
      } else if (kind === "dashboard") {
        setData(await get("/api/progress/dashboard"));
      } else {
        setData(await post("/api/visuals/", { kind, params }));
      }
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }, [kind, params]);

  useEffect(() => { load(); /* eslint-disable-next-line */ }, [kind]);

  const sliders: Record<string, { min: number; max: number; step: number }> = {
    n_episodes: { min: 30, max: 600, step: 10 }, epsilon: { min: 0, max: 0.5, step: 0.01 },
    lr: { min: 0.001, max: 0.3, step: 0.001 }, gap: { min: 0, max: 0.95, step: 0.05 },
    beta: { min: 0.01, max: 1, step: 0.01 }, position_bias: { min: 0, max: 0.8, step: 0.05 },
    verbosity_bias: { min: 0, max: 0.8, step: 0.05 }, self_preference: { min: 0, max: 0.8, step: 0.05 },
    n: { min: 20, max: 1000, step: 20 }, seed: { min: 0, max: 100, step: 1 }, size: { min: 3, max: 6, step: 1 },
  };
  const controlKeys = {
    q_heatmap: ["algorithm", "n_episodes", "epsilon", "seed"],
    trajectory: ["algorithm", "n_episodes", "seed"],
    bandit_curves: ["algorithm", "epsilon", "seed"],
    gd_path: ["func", "lr", "seed"],
    ppo_clip: [],
    dpo_shift: ["beta"],
    judge_bias: ["position_bias", "verbosity_bias", "self_preference", "n", "seed"],
    reward_hacking: ["gap", "seed"],
    preference_curve: ["seed"],
    monte_carlo: ["n", "seed"],
    best_of_n: [],
  }[kind] || [];

  return (
    <section className="card p-5">
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <div className="label mb-1">Interactive visualisation</div>
          <h2 className="text-sm font-semibold text-foreground">Observe the mechanism, then change a parameter</h2>
        </div>
        <Button variant="outline" size="sm" onClick={load} disabled={busy}>{busy ? "Computing…" : "Recompute"}</Button>
      </div>

      {controlKeys.length > 0 && (
        <div className="mb-5 grid gap-3 rounded-lg border border-border bg-muted/40 p-3 sm:grid-cols-2 lg:grid-cols-3">
          {controlKeys.map((key) => (
            <div key={key} className="space-y-2">
              <Label className="text-[11px] capitalize">
                {key.replace(/_/g, " ")} <span className="font-mono text-foreground">{String(params[key])}</span>
              </Label>
              {key === "algorithm" ? (
                <Select value={params.algorithm} onValueChange={(v) => set("algorithm", v)}>
                  <SelectTrigger className="h-8"><SelectValue /></SelectTrigger>
                  <SelectContent>
                    {["q_learning", "sarsa", "expected_sarsa", "epsilon_greedy", "ucb", "thompson"].map((a) => <SelectItem key={a} value={a}>{a}</SelectItem>)}
                  </SelectContent>
                </Select>
              ) : key === "func" ? (
                <Select value={params.func} onValueChange={(v) => set("func", v)}>
                  <SelectTrigger className="h-8"><SelectValue /></SelectTrigger>
                  <SelectContent>
                    {["quartic", "quadratic", "sine"].map((a) => <SelectItem key={a} value={a}>{a}</SelectItem>)}
                  </SelectContent>
                </Select>
              ) : (
                <Slider
                  min={sliders[key]?.min ?? 0} max={sliders[key]?.max ?? 10} step={sliders[key]?.step ?? 1}
                  value={[params[key]]} onValueChange={([v]) => set(key, v)}
                />
              )}
            </div>
          ))}
        </div>
      )}

      {error && <p className="mb-3 text-xs text-destructive">{error}</p>}
      {!data ? <p className="text-xs text-foreground0">Computing visualisation…</p> : (
        <div className="space-y-4">
          {(kind === "q_heatmap" || kind === "trajectory") && (
            <GridViz size={data.size || params.size || 4} values={data.grid} path={data.points} policy={data.policy} />
          )}
          {kind === "bandit_curves" && <Chart xKey="steps" data={data.series?.steps?.map((s: number, i: number) => ({ steps: s, reward: data.series.average_reward[i], optimal: data.series.optimal_action_rate[i] })) || []} lines={[{ key: "reward", color: "hsl(var(--foreground))" }, { key: "optimal", color: "hsl(var(--muted-foreground))" }]} />}
          {kind === "gd_path" && <Chart xKey="step" data={data.path || []} lines={[{ key: "x", color: "hsl(var(--foreground))" }, { key: "gradient", color: "hsl(var(--foreground) / 0.55)" }, { key: "value", color: "hsl(var(--muted-foreground))" }]} />}
          {kind === "ppo_clip" && <Chart xKey="ratio" data={data.series || []} lines={[{ key: "objective", color: "hsl(var(--foreground))" }, { key: "unclipped", color: "hsl(var(--muted-foreground))", name: "unclipped" }, { key: "clipped", color: "hsl(var(--foreground) / 0.55)", name: "clipped" }]} />}
          {(kind === "dpo_shift" || kind === "preference_curve") && <Chart xKey="step" data={data.series?.step?.map((s: number, i: number) => ({ step: s, loss: data.series.loss[i], margin: data.series.margin?.[i] ?? data.series.accuracy?.[i] ?? 0 })) || []} lines={[{ key: "loss", color: "hsl(var(--muted-foreground))" }, { key: "margin", color: "hsl(var(--muted-foreground))", name: "margin / accuracy" }]} />}
          {kind === "monte_carlo" && <Chart xKey="sample" data={data.series?.running_mean?.map((v: number, i: number) => ({ sample: i, mean: v, analytic: data.metrics.analytic })) || []} lines={[{ key: "mean", color: "hsl(var(--foreground))" }, { key: "analytic", color: "hsl(var(--muted-foreground))", name: "analytic" }]} />}
          {kind === "best_of_n" && <Chart xKey="n" data={data.series?.n?.map((n: number, i: number) => ({ n, p10: data.series.curves["0.1"][i], p30: data.series.curves["0.3"][i], p60: data.series.curves["0.6"][i] })) || []} lines={[{ key: "p10", color: "hsl(var(--muted-foreground))", name: "p=0.1" }, { key: "p30", color: "hsl(var(--foreground) / 0.55)", name: "p=0.3" }, { key: "p60", color: "hsl(var(--muted-foreground))", name: "p=0.6" }]} />}
          {kind === "reward_hacking" && <Chart xKey="pressure" data={data.series?.pressure?.map((p: number, i: number) => ({ pressure: p, true: data.series.true_reward[i], proxy: data.series.proxy_reward[i] })) || []} lines={[{ key: "true", color: "hsl(var(--muted-foreground))" }, { key: "proxy", color: "hsl(var(--foreground) / 0.55)" }]} />}
          {kind === "judge_bias" && (
            <>
              <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
                {Object.entries(data.metrics || {}).map(([k, v]) => (
                  <div key={k} className="rounded-md bg-muted/40 p-3">
                    <div className="text-[11px] text-foreground0">{k.replace(/_/g, " ")}</div>
                    <div className="font-mono text-lg text-foreground">{typeof v === "number" ? v.toFixed(3) : String(v)}</div>
                  </div>
                ))}
              </div>
              <Chart xKey="bin" data={data.calibration || []} bars={[{ key: "empirical_agreement", color: "hsl(var(--foreground))", name: "agreement" }, { key: "predicted_confidence", color: "hsl(var(--muted-foreground))", name: "confidence" }]} />
            </>
          )}
          {kind === "confusion_matrix" && data.report && (
            <div className="overflow-x-auto">
              <table className="w-full max-w-md text-sm">
                <thead><tr className="text-foreground0"><th className="p-2 text-left">actual ↓ / predicted →</th>{data.report.confusion_matrix.labels.map((l: string) => <th key={l} className="p-2">{l}</th>)}</tr></thead>
                <tbody>{data.report.confusion_matrix.matrix.map((row: number[], i: number) => (
                  <tr key={i} className="border-t border-border"><td className="p-2 text-muted-foreground">{data.report.confusion_matrix.labels[i]}</td>{row.map((v, j) => <td key={j} className="p-2 text-center font-mono text-foreground">{v}</td>)}</tr>
                ))}</tbody>
              </table>
              <p className="mt-3 text-xs text-foreground0">Macro F1: {data.report.macro.f1.toFixed(3)} · Accuracy: {data.report.accuracy.toFixed(3)}</p>
            </div>
          )}
          {kind === "confidence_intervals" && (
            <div className="grid gap-3 sm:grid-cols-3">
              {["ci_a", "ci_b", "ci_difference"].map((k) => (
                <div key={k} className="rounded-md bg-muted/40 p-3 text-xs">
                  <div className="label mb-1">{k.replace("ci_", "")}</div>
                  <div className="font-mono text-foreground">[{data[k].low.toFixed(3)}, {data[k].high.toFixed(3)}]</div>
                  <div className="text-foreground0">mean {data[k].mean.toFixed(3)}</div>
                </div>
              ))}
              <div className="rounded-md bg-muted/40 p-3 text-xs"><div className="label mb-1">McNemar p</div><div className="font-mono text-foreground">{data.mcnemar.p_value.toFixed(4)}</div></div>
            </div>
          )}
          {kind === "per_case_table" && (
            <div>
              <p className="mb-3 text-xs text-foreground0">Exact match: {data.exact_match.toFixed(2)} on these four cases.</p>
              <div className="space-y-1.5 font-mono text-xs">
                {["56", "Paris", "2x", "8"].map((p, i) => <div key={i} className="flex gap-3 rounded bg-muted/40 px-3 py-1.5"><span className="text-muted-foreground">{i}</span><span className="text-foreground">{p}</span><span className="text-muted-foreground">vs</span><span className={p === ["56", "Paris", "2x", "9"][i] ? "text-foreground" : "text-destructive"}>{["56", "Paris", "2x", "9"][i]}</span></div>)}
              </div>
            </div>
          )}
          {kind === "dashboard" && (
            <div className="grid gap-3 sm:grid-cols-3">
              {["passed_exercises", "experiments", "benchmarks"].map((k) => (
                <div key={k} className="rounded-md bg-muted/40 p-3"><div className="label mb-1">{k.replace(/_/g, " ")}</div><div className="font-mono text-xl text-foreground">{data.stats?.[k] ?? 0}</div></div>
              ))}
            </div>
          )}
          {kind === "rlhf_flow" && (
            <div className="flex flex-wrap items-center gap-2 text-xs">
              {["Base model", "SFT", "Preference data", "Reward model", "PPO / DPO / GRPO", "Evaluation"].map((step, i) => (
                <div key={step} className="flex items-center gap-2">
                  <div className="rounded-md border border-border bg-muted/40 px-3 py-2 text-foreground">{step}</div>
                  {i < 5 && <span className="text-muted-foreground">→</span>}
                </div>
              ))}
              <p className="w-full text-xs text-foreground0">Full transformer training is planned; the preference and DPO labs above are executable now.</p>
            </div>
          )}
          {kind === "none" && <p className="text-sm text-foreground0">This lesson uses the experiment lab below for its interactive component.</p>}
        </div>
      )}
    </section>
  );
}
