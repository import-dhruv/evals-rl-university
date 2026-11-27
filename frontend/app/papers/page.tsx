"use client";

import { useEffect, useState } from "react";
import { get, post, put, getToken } from "@/lib/api";
import { ErrorBox, PageHeader } from "@/components/ui";

const SECTIONS = [
  ["problem", "Problem"], ["motivation", "Motivation"], ["math_foundations", "Mathematical foundations"],
  ["methodology", "Methodology"], ["datasets", "Datasets"], ["results_summary", "Results summary"],
  ["limitations", "Limitations"], ["followups", "Follow-up research"],
];

export default function PapersPage() {
  const [papers, setPapers] = useState<any[]>([]);
  const [query, setQuery] = useState("");
  const [track, setTrack] = useState("");
  const [active, setActive] = useState<any>(null);
  const [workspace, setWorkspace] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    get<any[]>(`/api/papers/?q=${encodeURIComponent(query)}&track=${encodeURIComponent(track)}`).then(setPapers).catch((e) => setError(e.message));
  }, [query, track]);

  useEffect(() => {
    if (!active || !getToken()) { setWorkspace(null); return; }
    get(`/api/papers/${active.id}/reproduction`).then(setWorkspace).catch(() => setWorkspace(null));
  }, [active]);

  async function save() {
    if (!workspace) return;
    try {
      await put(`/api/papers/${active.id}/reproduction`, workspace);
      setSaved(true);
      setTimeout(() => setSaved(false), 2000);
    } catch (e) { setError((e as Error).message); }
  }

  return (
    <div>
      <PageHeader eyebrow="Research laboratory" title="Research papers" description="A curated database of influential papers with verified arXiv metadata and original structured notes. No invented citations or results." />
      <ErrorBox message={error} />
      <div className="mb-5 flex flex-wrap gap-3">
        <input className="input max-w-sm" placeholder="Search title, abstract, problem…" value={query} onChange={(e) => setQuery(e.target.value)} />
        <select className="input max-w-52" value={track} onChange={(e) => setTrack(e.target.value)}>
          <option value="">All topics</option>
          {["rl", "rlhf", "evals", "agents", "reasoning", "alignment", "post-training", "foundations"].map((t) => <option key={t}>{t}</option>)}
        </select>
        <span className="self-center text-xs text-slate-500">{papers.length} papers</span>
      </div>

      <div className="grid gap-6 lg:grid-cols-[360px_minmax(0,1fr)]">
        <div className="max-h-[75vh] space-y-2 overflow-y-auto pr-1">
          {papers.map((p) => (
            <button key={p.id} onClick={() => { setActive(p); setWorkspace(null); }} className={`block w-full rounded-lg border p-3 text-left transition ${active?.id === p.id ? "border-accent-blue/60 bg-accent-blue/5" : "border-ink-700 bg-ink-900 hover:border-ink-600"}`}>
              <div className="text-sm font-medium leading-snug text-slate-200">{p.title}</div>
              <div className="mt-1.5 flex flex-wrap gap-2 text-[10px] text-slate-500">
                <span className="font-mono">arXiv:{p.arxiv_id}</span><span>{p.published}</span>
                <span className="tag">{p.difficulty}</span>
                <span className={`tag ${p.repro_status === "not_started" ? "" : "border-accent-green/30 text-accent-green"}`}>{p.repro_status.replace(/_/g, " ")}</span>
              </div>
            </button>
          ))}
        </div>

        <div className="min-w-0">
          {!active ? <div className="card grid place-items-center p-14 text-sm text-slate-500">Select a paper to read its structured notes and reproduction workspace.</div> : (
            <article className="card p-6">
              <div className="label mb-2">{active.venue} · published {active.published}</div>
              <h2 className="text-xl font-semibold leading-snug tracking-tight text-slate-50">{active.title}</h2>
              <p className="mt-2 text-xs text-slate-500">{active.authors.join(", ")}</p>
              <div className="mt-3 flex flex-wrap gap-3 text-xs">
                <a className="text-accent-blue hover:underline" href={active.official_url} target="_blank" rel="noreferrer">arXiv abstract ↗</a>
                <a className="text-accent-blue hover:underline" href={active.pdf_url} target="_blank" rel="noreferrer">PDF ↗</a>
              </div>
              <p className="mt-5 rounded-lg border border-ink-700 bg-ink-950 p-4 text-sm leading-6 text-slate-400">{active.abstract}</p>
              <div className="mt-5 grid gap-5 sm:grid-cols-2">
                {SECTIONS.map(([key, label]) => active[key] && (
                  <div key={key}>
                    <h3 className="label mb-1.5">{label}</h3>
                    <p className="text-[13px] leading-6 text-slate-300">{active[key]}</p>
                  </div>
                ))}
              </div>

              <div className="mt-7 border-t border-ink-700 pt-6">
                <h3 className="text-sm font-semibold text-slate-200">Reproduction workspace</h3>
                {!getToken() ? <p className="mt-2 text-xs text-slate-500"><a className="text-accent-blue" href="/login">Sign in</a> to track a reproduction.</p> : workspace && (
                  <div className="mt-3 space-y-3">
                    <label className="block text-[11px] text-slate-400">Status
                      <select className="input mt-1" value={workspace.status} onChange={(e) => setWorkspace({ ...workspace, status: e.target.value })}>
                        {["not_started", "in_progress", "reproduced", "deviation"].map((s) => <option key={s}>{s}</option>)}
                      </select>
                    </label>
                    <label className="block text-[11px] text-slate-400">Notes
                      <textarea className="input mt-1" rows={3} value={workspace.notes} onChange={(e) => setWorkspace({ ...workspace, notes: e.target.value })} />
                    </label>
                    <label className="block text-[11px] text-slate-400">Deviations from the paper
                      <textarea className="input mt-1" rows={3} value={workspace.deviations} onChange={(e) => setWorkspace({ ...workspace, deviations: e.target.value })} />
                    </label>
                    <label className="block text-[11px] text-slate-400">Report (Markdown, 200+ characters to earn evidence)
                      <textarea className="input mt-1 font-mono text-[11px]" rows={8} value={workspace.report_markdown} onChange={(e) => setWorkspace({ ...workspace, report_markdown: e.target.value })} />
                    </label>
                    <div className="flex items-center gap-3">
                      <button className="btn btn-primary" onClick={save}>Save workspace</button>
                      {saved && <span className="text-xs text-accent-green">Saved · evidence recorded if report is complete</span>}
                    </div>
                  </div>
                )}
              </div>
            </article>
          )}
        </div>
      </div>
    </div>
  );
}
