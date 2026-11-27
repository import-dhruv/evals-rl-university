"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get } from "@/lib/api";
import { ErrorBox, PageHeader } from "@/components/ui";

export default function TrackView({ slug, eyebrow, title, description }: {
  slug: string; eyebrow: string; title: string; description: string;
}) {
  const [track, setTrack] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { get(`/api/curriculum/tracks/${slug}`).then(setTrack).catch((e) => setError(e.message)); }, [slug]);

  return (
    <div>
      <PageHeader eyebrow={eyebrow} title={title} description={description} />
      <ErrorBox message={error} />
      {!track && !error && <p className="text-sm text-slate-500">Loading track…</p>}
      {track && (
        <div className="grid gap-5 lg:grid-cols-2">
          {track.modules.map((module: any) => (
            <section key={module.id} className="card p-5">
              <div className="flex items-start justify-between gap-3">
                <h2 className="text-sm font-semibold text-slate-100">{module.title}</h2>
                <span className="tag">{module.status}</span>
              </div>
              <p className="mt-1 text-xs text-slate-500">{module.description}</p>
              <div className="mt-4 divide-y divide-ink-800">
                {module.lessons.length ? module.lessons.map((lesson: any) => (
                  <Link key={lesson.id} href={`/learn/${lesson.id}`} className="flex items-center justify-between gap-3 py-2.5 text-sm text-slate-300 hover:text-slate-100">
                    <span>{lesson.title}</span>
                    <span className="shrink-0 text-[11px] text-slate-600">{lesson.has_exercise ? "exercise" : "read"}</span>
                  </Link>
                )) : <p className="py-3 text-xs text-slate-600">Planned module — no executable labs yet.</p>}
              </div>
            </section>
          ))}
        </div>
      )}
    </div>
  );
}
