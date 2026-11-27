"use client";

import dynamic from "next/dynamic";
import { useEffect, useState } from "react";
import Link from "next/link";
import { get, post, getToken } from "@/lib/api";
import { Badge, Button, ErrorBox, PageHeader } from "@/components/ui";

const Editor = dynamic(() => import("@monaco-editor/react"), { ssr: false, loading: () => <div className="h-80 animate-pulse rounded bg-muted/40" /> });

const STARTER = `# Sandboxed Python playground.
# Allowed imports: math, random, numpy, collections, itertools, statistics, ...
# File system, network, os and subprocess are blocked.
import math

def softmax(values):
    m = max(values)
    exps = [math.exp(v - m) for v in values]
    total = sum(exps)
    return [e / total for e in exps]

print(softmax([1.0, 2.0, 3.0]))
`;

export default function LabPage() {
  const [code, setCode] = useState(STARTER);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [exercises, setExercises] = useState<any[]>([]);

  useEffect(() => {
    get<any[]>("/api/curriculum/tracks").then((tracks) => {
      const out: any[] = [];
      for (const t of tracks) for (const m of t.modules) for (const l of m.lessons) if (l.has_exercise) {
        out.push({ id: l.id, title: l.title, track: t.slug });
      }
      setExercises(out);
    }).catch(() => {});
  }, []);

  async function run() {
    setBusy(true); setError(null); setResult(null);
    try { setResult(await post("/api/execution/run", { code })); }
    catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  return (
    <div>
      <PageHeader eyebrow="Coding playground" title="Coding Lab" description="A sandboxed Python workspace with resource limits and timeouts. Learner code never runs in the web request process unisolated." />
      <ErrorBox message={error} />
      <div className="grid gap-6 lg:grid-cols-[minmax(0,1fr)_280px]">
        <section className="card overflow-hidden">
          <div className="flex items-center justify-between border-b border-border px-4 py-3">
            <span className="font-mono text-xs text-muted-foreground">playground.py</span>
            <Button size="sm" onClick={run} disabled={busy || !getToken()}>{busy ? "Running…" : "Run code"}</Button>
          </div>
          <Editor height="420px" defaultLanguage="python" theme="vs-dark" value={code} onChange={(v) => setCode(v || "")}
            options={{ minimap: { enabled: false }, fontSize: 13, automaticLayout: true, scrollBeyondLastLine: false, padding: { top: 12 } }} />
          <div className="border-t border-border p-4">
            <div className="label mb-2">Terminal output</div>
            {!result && !error && <p className="text-xs text-muted-foreground">Run the script to see stdout and errors.</p>}
            {result && (
              <>
                {result.error && <pre className="mb-2 max-h-40 overflow-auto rounded bg-muted/40 p-3 font-mono text-[11px] text-destructive">{result.error}</pre>}
                <pre className="max-h-64 overflow-auto rounded bg-muted/40 p-3 font-mono text-[11px] text-foreground">{result.stdout || "(no output)"}</pre>
              </>
            )}
            {!getToken() && <p className="text-xs text-foreground0"><Link href="/login" className="text-foreground">Sign in</Link> to execute code.</p>}
          </div>
        </section>
        <aside className="card h-fit p-4">
          <div className="label mb-3">Graded exercises ({exercises.length})</div>
          <div className="space-y-1">
            {exercises.map((e) => (
              <Link key={e.id} href={`/learn/${e.id}`} className="block rounded-md px-2 py-1.5 text-xs text-muted-foreground hover:bg-accent hover:text-foreground">
                {e.title} <span className="text-muted-foreground">· {e.track.replace(/-/g, " ")}</span>
              </Link>
            ))}
          </div>
        </aside>
      </div>
    </div>
  );
}
