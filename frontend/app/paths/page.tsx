"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get } from "@/lib/api";
import { ErrorBox, PageHeader } from "@/components/ui";

export default function PathsPage() {
  const [tracks, setTracks] = useState<any[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { get<any[]>("/api/curriculum/tracks").then(setTracks).catch((e) => setError(e.message)); }, []);

  return (
    <div>
      <PageHeader eyebrow="Curriculum" title="Learning paths" description="Three progressive tracks. Each lesson links concept, mathematics, visualisation, executable code, hidden tests and an experiment." />
      <ErrorBox message={error} />
      <div className="space-y-8">
        {tracks.map((track) => (
          <section key={track.id}>
            <div className="mb-3 flex items-baseline gap-3">
              <h2 className="text-lg font-semibold text-slate-100">{track.title}</h2>
              <span className="text-xs text-slate-500">{track.modules.length} modules</span>
            </div>
            <p className="mb-4 text-sm text-slate-400">{track.description}</p>
            <div className="grid gap-4 lg:grid-cols-2">
              {track.modules.map((module: any) => (
                <div key={module.id} className="card p-5">
                  <div className="flex items-start justify-between gap-3">
                    <h3 className="text-sm font-semibold text-slate-200">{module.title}</h3>
                    <span className={`tag ${module.status === "active" ? "border-accent-green/30 text-accent-green" : ""}`}>
                      {module.status === "active" ? "active" : "planned"}
                    </span>
                  </div>
                  {module.description && <p className="mt-1.5 text-xs text-slate-500">{module.description}</p>}
                  <div className="mt-4 space-y-1.5">
                    {module.lessons.length ? module.lessons.map((lesson: any) => (
                      <Link key={lesson.id} href={`/learn/${lesson.id}`} className="flex items-center justify-between rounded-md px-2 py-1.5 text-sm text-slate-300 transition hover:bg-ink-800 hover:text-slate-100">
                        <span className="flex items-center gap-2">
                          <span className="text-xs text-slate-600">{String(lesson.order_index + 1).padStart(2, "0")}</span>
                          {lesson.title}
                        </span>
                        <span className="text-[11px] text-slate-600">{lesson.estimated_minutes} min {lesson.has_exercise ? "· exercise" : ""}</span>
                      </Link>
                    )) : <p className="text-xs text-slate-600">Content planned — not yet implemented.</p>}
                  </div>
                </div>
              ))}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}
