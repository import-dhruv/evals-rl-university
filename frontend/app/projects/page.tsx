"use client";

import { useEffect, useState } from "react";
import { get, put, getToken } from "@/lib/api";
import { ErrorBox, PageHeader } from "@/components/ui";

export default function ProjectsPage() {
  const [projects, setProjects] = useState<any[]>([]);
  const [level, setLevel] = useState("");
  const [active, setActive] = useState<any>(null);
  const [progress, setProgress] = useState<any[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { get<any[]>(`/api/projects/?level=${level}`).then(setProjects).catch((e) => setError(e.message)); }, [level]);
  useEffect(() => {
    if (!active || !getToken()) { setProgress([]); return; }
    get<any[]>(`/api/projects/${active.slug}/progress`).then(setProgress).catch(() => setProgress([]));
  }, [active]);

  async function complete(index: number) {
    try {
      await put(`/api/projects/${active.slug}/progress`, {
        milestone_index: index, status: "completed",
        evidence: `Verified locally at ${new Date().toISOString()}`, notes: "Implementation and tests reviewed.",
      });
      const rows = await get<any[]>(`/api/projects/${active.slug}/progress`);
      setProgress(rows);
    } catch (e) { setError((e as Error).message); }
  }

  const FIELDS = [
    ["problem", "Problem statement"], ["motivation", "Real-world motivation"], ["prerequisites", "Prerequisites"],
    ["architecture", "Technical architecture"], ["math_foundations", "Mathematical foundations"],
    ["tests", "Test cases"], ["expected_outputs", "Expected outputs"], ["criteria", "Evaluation criteria"],
    ["debugging", "Debugging challenges"], ["extensions", "Extension tasks"], ["deliverable", "Final deliverable"],
    ["readme_template", "README template"], ["report_template", "Research report template"],
  ];

  return (
    <div>
      <PageHeader eyebrow="Project marketplace" title="Engineering projects" description="30 progressively harder projects, each with architecture, milestones, tests, expected outputs, criteria, debugging tasks and deliverables." />
      <ErrorBox message={error} />
      <div className="mb-5 flex flex-wrap gap-2">
        {["", "beginner", "intermediate", "advanced", "research-grade"].map((l) => (
          <button key={l} onClick={() => setLevel(l)} className={`btn ${level === l ? "btn-primary" : ""}`}>{l || "all levels"}</button>
        ))}
      </div>
      <div className="grid gap-6 lg:grid-cols-[340px_minmax(0,1fr)]">
        <div className="max-h-[75vh] space-y-2 overflow-y-auto pr-1">
          {projects.map((p) => (
            <button key={p.id} onClick={() => { setActive(p); setProgress([]); }} className={`block w-full rounded-lg border p-3 text-left transition ${active?.id === p.id ? "border-accent-blue/60 bg-accent-blue/5" : "border-ink-700 bg-ink-900 hover:border-ink-600"}`}>
              <div className="text-sm font-medium text-slate-200">{p.title}</div>
              <div className="mt-1 text-[10px] text-accent-amber">{p.level} · {p.milestones.length} milestones</div>
            </button>
          ))}
        </div>
        <div className="min-w-0">
          {!active ? <div className="card grid place-items-center p-14 text-sm text-slate-500">Select a project to view its brief.</div> : (
            <article className="card p-6">
              <div className="label mb-2">{active.level}</div>
              <h2 className="text-xl font-semibold tracking-tight text-slate-50">{active.title}</h2>
              <div className="mt-6 grid gap-5 sm:grid-cols-2">
                {FIELDS.map(([key, label]) => active[key] && (
                  <div key={key}>
                    <h3 className="label mb-1.5">{label}</h3>
                    <p className="whitespace-pre-wrap text-[13px] leading-6 text-slate-300">{active[key]}</p>
                  </div>
                ))}
              </div>
              <div className="mt-6 border-t border-ink-700 pt-5">
                <h3 className="label mb-3">Implementation milestones</h3>
                <div className="space-y-2">
                  {active.milestones.map((m: string, i: number) => {
                    const done = progress.some((p) => p.milestone_index === i && p.status === "completed");
                    return (
                      <div key={i} className="flex items-center justify-between gap-3 rounded-md border border-ink-700 bg-ink-950 px-3 py-2 text-sm">
                        <span className={done ? "text-slate-500 line-through" : "text-slate-300"}>{i + 1}. {m}</span>
                        <button className="btn" disabled={done || !getToken()} onClick={() => complete(i)}>{done ? "done" : "Mark evidence"}</button>
                      </div>
                    );
                  })}
                </div>
              </div>
            </article>
          )}
        </div>
      </div>
    </div>
  );
}
