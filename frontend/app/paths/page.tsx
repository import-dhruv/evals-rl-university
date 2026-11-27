"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { ArrowRight, BookOpen, Layers3 } from "lucide-react";
import { get } from "@/lib/api";
import { Badge, Button, Card, CardContent, CardHeader, CardTitle, ErrorBox, PageHeader } from "@/components/ui";

export default function PathsPage() {
  const [tracks, setTracks] = useState<any[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { get<any[]>("/api/curriculum/tracks").then(setTracks).catch((e) => setError(e.message)); }, []);

  const total = tracks.reduce((n, t) => n + t.modules.reduce((m: number, mod: any) => m + mod.lessons.length, 0), 0);

  return (
    <div>
      <PageHeader eyebrow="Curriculum" title="Learning paths"
        description="Three progressive tracks, fifteen modules and every concept in evaluation engineering, RL and RLHF. Each lesson links theory, mathematics, code, experiment and evidence."
        action={<Badge variant="outline" className="font-mono">{total} lessons</Badge>} />
      <ErrorBox message={error} />
      <div className="space-y-10">
        {tracks.map((track) => (
          <section key={track.id} className="space-y-4">
            <div className="flex flex-wrap items-baseline justify-between gap-3">
              <div>
                <h2 className="text-lg font-semibold tracking-tight">{track.title}</h2>
                <p className="mt-1 text-sm text-muted-foreground">{track.description}</p>
              </div>
              <Badge variant="muted">{track.modules.length} modules</Badge>
            </div>
            <div className="grid gap-4 lg:grid-cols-2">
              {track.modules.map((module: any) => (
                <Card key={module.id}>
                  <CardHeader className="pb-3">
                    <CardTitle className="flex items-center gap-2 text-sm"><Layers3 className="h-4 w-4" /> {module.title}</CardTitle>
                    <p className="text-xs text-muted-foreground">{module.description}</p>
                  </CardHeader>
                  <CardContent>
                    <div className="max-h-56 space-y-0.5 overflow-y-auto pr-1">
                      {module.lessons.length ? module.lessons.map((lesson: any) => (
                        <Link key={lesson.id} href={`/learn/${lesson.id}`} className="flex items-center justify-between gap-2 rounded-md px-2 py-1.5 text-[13px] text-muted-foreground transition-colors hover:bg-accent hover:text-accent-foreground">
                          <span className="flex min-w-0 items-center gap-2 truncate"><BookOpen className="h-3.5 w-3.5 shrink-0" /> {lesson.title}</span>
                          <ArrowRight className="h-3.5 w-3.5 shrink-0" />
                        </Link>
                      )) : <p className="text-xs text-muted-foreground">Planned module.</p>}
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}
