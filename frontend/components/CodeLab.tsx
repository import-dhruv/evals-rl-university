"use client";

import dynamic from "next/dynamic";
import { useState } from "react";
import { post } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";

const Editor = dynamic(() => import("@monaco-editor/react"), {
  ssr: false,
  loading: () => <div className="h-64 animate-pulse rounded bg-muted/40" />,
});

export default function CodeLab({ exercise, lessonId, onEvidence }: {
  exercise: any; lessonId: string; onEvidence?: () => void;
}) {
  const [code, setCode] = useState<string>(exercise.starter_code);
  const [result, setResult] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const [showHint, setShowHint] = useState(false);
  const [explanation, setExplanation] = useState("");
  const [explainState, setExplainState] = useState<string | null>(null);

  async function runTests() {
    setBusy(true); setError(null); setResult(null);
    try {
      const r = await post(`/api/execution/exercise/${exercise.id}`, { exercise_id: exercise.id, code });
      setResult(r);
      if (r.passed) onEvidence?.();
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  async function submitExplanation() {
    setBusy(true);
    try {
      await post("/api/progress/explanation", { lesson_id: lessonId, text: explanation });
      setExplainState("Explanation saved as evidence.");
      onEvidence?.();
    } catch (e) { setExplainState((e as Error).message); }
    finally { setBusy(false); }
  }

  return (
    <section className="card overflow-hidden">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-border px-5 py-3.5">
        <div>
          <div className="mb-1 flex flex-wrap items-center gap-2">
            <Badge variant="outline" className="font-mono uppercase tracking-widest">Coding exercise</Badge>
            <Badge variant="muted" className="capitalize">{exercise.difficulty}</Badge>
            <Badge variant="muted">{exercise.test_count} hidden tests</Badge>
          </div>
          <h2 className="text-sm font-semibold text-foreground">{exercise.title}</h2>
        </div>
        <div className="flex gap-2">
          <Button variant="outline" size="sm" onClick={() => { setCode(exercise.starter_code); setResult(null); }}>Reset</Button>
          <Button size="sm" onClick={runTests} disabled={busy}>{busy ? "Running…" : "Run hidden tests"}</Button>
        </div>
      </div>

      <div className="border-b border-border bg-muted/40 px-5 py-4 text-sm leading-6 text-muted-foreground">{exercise.prompt}</div>

      <div className="grid lg:grid-cols-[1.5fr_1fr]">
        <div className="border-b border-border lg:border-b-0 lg:border-r">
          <Editor
            height="340px"
            defaultLanguage="python"
            theme="vs-dark"
            value={code}
            onChange={(v) => setCode(v || "")}
            options={{ minimap: { enabled: false }, fontSize: 13, lineNumbersMinChars: 3, scrollBeyondLastLine: false, automaticLayout: true, padding: { top: 12 } }}
          />
        </div>
        <div className="p-4">
          <div className="label mb-2">Test results</div>
          {!result && !error && <p className="text-xs text-muted-foreground">Run the tests to see per-case results. Hidden test code is never returned to the browser.</p>}
          {error && <p className="text-xs text-destructive">{error}</p>}
          {result && (
            <div className="space-y-2">
              <div className={`rounded-md border px-3 py-2 text-sm ${result.passed ? "border-foreground/30 bg-muted text-foreground" : "border-destructive/40 bg-destructive/10 text-destructive"}`}>
                {result.passed ? "All hidden tests passed — evidence recorded." : "Tests failed. Inspect the cases below."}
              </div>
              {result.error && <pre className="max-h-32 overflow-auto rounded bg-muted/40 p-2 font-mono text-[11px] text-destructive">{result.error}</pre>}
              {result.results?.map((t: any, i: number) => (
                <div key={i} className="flex gap-2 rounded bg-muted/40 px-2.5 py-1.5 font-mono text-[11px]">
                  <span className={t.passed ? "text-foreground" : "text-destructive"}>{t.passed ? "✓" : "✗"}</span>
                  <span className="text-foreground">{t.name}</span>
                  {t.error && <span className="truncate text-foreground0">{t.error}</span>}
                </div>
              ))}
              {result.stdout && <pre className="max-h-32 overflow-auto rounded bg-muted/40 p-2 font-mono text-[11px] text-muted-foreground">{result.stdout}</pre>}
            </div>
          )}
          <div className="mt-4 border-t border-border pt-3">
            <Button variant="ghost" size="sm" className="w-full" onClick={() => setShowHint(!showHint)}>{showHint ? "Hide hint" : "Show a hint"}</Button>
            {showHint && <ul className="mt-2 list-disc space-y-1 pl-4 text-xs text-muted-foreground">{exercise.hints?.map((h: string, i: number) => <li key={i}>{h}</li>)}</ul>}
          </div>
        </div>
      </div>

      <div className="border-t border-border p-5">
        <div className="label mb-1.5">Technical explanation (required for foundational evidence)</div>
        <p className="mb-3 text-xs text-foreground0">In your own words: what does this algorithm compute, why does it work, and what failed during your implementation?</p>
        <textarea className="input min-h-24" value={explanation} onChange={(e) => setExplanation(e.target.value)} placeholder="Explain the mechanics, not the definition…" />
        <div className="mt-2 flex items-center gap-3">
          <Button variant="outline" size="sm" onClick={submitExplanation} disabled={busy || explanation.trim().length < 40}>Save explanation</Button>
          {explainState && <span className="text-xs text-foreground">{explainState}</span>}
        </div>
      </div>
    </section>
  );
}
