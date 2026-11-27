"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get, getToken } from "@/lib/api";
import { Badge, Button, ErrorBox, LevelBar, PageHeader, StatCard } from "@/components/ui";

export default function OverviewPage() {
  const [dash, setDash] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [counts, setCounts] = useState<any>(null);

  useEffect(() => {
    if (!getToken()) return;
    get("/api/progress/dashboard").then(setDash).catch((e) => setError(e.message));
    Promise.all([
      get<any[]>("/api/curriculum/tracks"),
      get<any[]>("/api/papers/"),
      get<any[]>("/api/projects/"),
    ]).then(([tracks, papers, projects]) => setCounts({
      lessons: tracks.reduce((n: number, t: any) => n + t.modules.reduce((m: number, mod: any) => m + mod.lessons.length, 0), 0),
      tracks: tracks.length, papers: papers.length, projects: projects.length,
    })).catch(() => {});
  }, []);

  if (!getToken()) {
    return (
      <div>
        <PageHeader eyebrow="Engineering university" title="Build. Evaluate. Reproduce." description="A hands-on laboratory for AI evaluation, reinforcement learning, RLHF and LLM post-training. Every capability is earned by passing tests, running experiments and writing technical explanations." />
        <div className="card p-8">
          <h2 className="text-lg font-semibold">Start with the workflow</h2>
          <ol className="mt-4 grid gap-3 text-sm text-muted-foreground sm:grid-cols-2 lg:grid-cols-4">
            {["Read a technical lesson", "Implement the algorithm in the coding lab", "Pass hidden tests and run a seeded experiment", "Document evidence in your portfolio"].map((s, i) => (
              <li key={s} className="rounded-lg border border-border bg-muted/40 p-4">
                <span className="mr-2 font-mono text-foreground">0{i + 1}</span>{s}
              </li>
            ))}
          </ol>
          <Link href="/register" className="btn btn-primary mt-6">Create learner account</Link>
        </div>
      </div>
    );
  }

  return (
    <div>
      <PageHeader
        eyebrow="Overview"
        title={dash ? `Welcome back, ${dash.user.display_name}` : "Loading your workspace…"}
        description="Your lab at a glance. Every number below comes from stored evidence and experiments."
      />
      <ErrorBox message={error} />
      {dash && (
        <>
          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
            <StatCard label="Competency" value={dash.competency.level} hint="Derived from your evidence ledger" />
            <StatCard label="Passed exercises" value={dash.stats.passed_exercises} hint={`${dash.stats.submission_attempts} total attempts`} />
            <StatCard label="Experiments" value={dash.stats.experiments} hint={`${dash.stats.benchmarks} benchmark runs`} />
            <StatCard label="Reproductions" value={dash.stats.reproductions} hint={`${dash.stats.project_milestones} project milestones`} />
          </div>

          <div className="mt-6 grid gap-5 lg:grid-cols-[1.4fr_1fr]">
            <section className="card p-5">
              <h2 className="mb-1 text-sm font-semibold text-foreground">Skill progression</h2>
              <p className="mb-5 text-xs text-foreground0">Six levels. Advanced mastery requires code, experiments and written explanations.</p>
              <LevelBar index={dash.competency.level_index} level={dash.competency.level} />
              <div className="mt-6 grid gap-3 sm:grid-cols-3">
                {Object.entries(dash.competency.counts).map(([k, v]) => (
                  <div key={k} className="rounded-md bg-muted/40 px-3 py-2">
                    <div className="text-lg font-semibold tabular-nums text-foreground">{String(v)}</div>
                    <div className="text-[11px] text-foreground0">{k.replace(/_/g, " ")}</div>
                  </div>
                ))}
              </div>
              <Link href="/progress" className="btn mt-5">View competency map →</Link>
            </section>

            <section className="card p-5">
              <h2 className="mb-4 text-sm font-semibold text-foreground">Recent experiments</h2>
              {dash.recent_experiments.length ? (
                <div className="space-y-3">
                  {dash.recent_experiments.map((e: any) => (
                    <Link key={e.id} href={`/experiments?run=${e.id}`} className="flex items-center justify-between rounded-md border border-border bg-muted/40 px-3 py-2 text-sm hover:border-foreground/50">
                      <span className="font-mono text-foreground">{e.algorithm}</span>
                      <span className="text-xs text-foreground0">seed {e.seed}</span>
                    </Link>
                  ))}
                </div>
              ) : (
                <p className="text-sm text-foreground0">No experiments yet. Run one in the RL laboratory to create your first artifact.</p>
              )}
              <Link href="/experiments" className="btn mt-5">Open experiment lab →</Link>
            </section>
          </div>

          {counts && (
            <div className="mt-6 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
              <StatCard label="Learning tracks" value={counts.tracks} />
              <StatCard label="Lessons" value={counts.lessons} />
              <StatCard label="Verified papers" value={counts.papers} />
              <StatCard label="Projects" value={counts.projects} />
            </div>
          )}
        </>
      )}
    </div>
  );
}
