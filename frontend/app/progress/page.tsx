"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get, getToken } from "@/lib/api";
import { Badge, Button, ErrorBox, LevelBar, PageHeader, StatCard } from "@/components/ui";

const LEVELS = ["Beginner", "Foundational", "Practitioner", "Advanced Engineer", "Research Engineer", "Research Contributor"];

export default function ProgressPage() {
  const [comp, setComp] = useState<any>(null);
  const [evidence, setEvidence] = useState<any[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!getToken()) return;
    get("/api/progress/competency").then(setComp).catch((e) => setError(e.message));
    get<any[]>("/api/progress/evidence").then(setEvidence).catch((e) => setError(e.message));
  }, []);

  return (
    <div>
      <PageHeader eyebrow="Personal learning engine" title="My progress" description="Competency is computed from an append-only evidence ledger. Passing tests, storing experiments, writing explanations and documenting reproductions are the only inputs." />
      <ErrorBox message={error} />
      {!getToken() ? <div className="card p-6 text-sm text-muted-foreground"><Link href="/login" className="text-foreground">Sign in</Link> to see your progress.</div> : comp && (
        <>
          <div className="grid gap-3 sm:grid-cols-3">
            <StatCard label="Current level" value={comp.level} hint={`Level ${comp.level_index + 1} of 6`} />
            <StatCard label="Next level" value={comp.next_level || "Maximum"} />
            <StatCard label="Evidence records" value={evidence.length} />
          </div>
          <div className="mt-6 grid gap-6 lg:grid-cols-2">
            <section className="card p-5">
              <h2 className="mb-4 text-sm font-semibold text-foreground">Competency map</h2>
              <LevelBar index={comp.level_index} level={comp.level} />
              <div className="mt-6 space-y-2">
                {LEVELS.map((l, i) => (
                  <div key={l} className={`flex items-center gap-3 rounded-md px-3 py-2 text-xs ${i <= comp.level_index ? "bg-muted text-foreground" : "text-foreground0"}`}>
                    <span className={`font-mono ${i <= comp.level_index ? "text-foreground" : "text-muted-foreground"}`}>{String(i + 1).padStart(2, "0")}</span>
                    {l}
                    {i === comp.level_index && <span className="ml-auto tag border-primary text-foreground">current</span>}
                  </div>
                ))}
              </div>
            </section>
            <section className="card p-5">
              <h2 className="mb-4 text-sm font-semibold text-foreground">Evidence gates</h2>
              <dl className="space-y-3 text-xs">
                {Object.entries(comp.gates).map(([k, v]) => (
                  <div key={k} className="border-b border-border pb-2 last:border-0">
                    <dt className="font-mono text-foreground">{k.replace(/_/g, " ")}</dt>
                    <dd className="mt-0.5 text-foreground0">{String(v)}</dd>
                  </div>
                ))}
              </dl>
            </section>
          </div>
          <section className="card mt-6 p-5">
            <h2 className="mb-4 text-sm font-semibold text-foreground">Evidence ledger</h2>
            {evidence.length ? (
              <div className="divide-y divide-border">
                {evidence.map((e) => (
                  <div key={e.id} className="flex flex-wrap items-center justify-between gap-2 py-2 text-xs">
                    <Badge variant="outline" className="font-mono">{e.kind}</Badge>
                    <span className="text-foreground0">{JSON.stringify(e.payload).slice(0, 120)}</span>
                    <span className="text-muted-foreground">{new Date(e.created_at).toLocaleString()}</span>
                  </div>
                ))}
              </div>
            ) : <p className="text-xs text-foreground0">No evidence yet. Start with a lesson exercise.</p>}
          </section>
        </>
      )}
    </div>
  );
}
