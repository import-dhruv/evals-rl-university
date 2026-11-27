"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { BookOpen, ChevronRight, Layers3 } from "lucide-react";
import { get } from "@/lib/api";
import { Badge, Button, Card, CardContent, CardHeader, CardTitle, ErrorBox, PageHeader } from "@/components/ui";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";

export default function TrackView({ slug, eyebrow, title, description }: {
  slug: string; eyebrow: string; title: string; description: string;
}) {
  const [track, setTrack] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { get(`/api/curriculum/tracks/${slug}`).then(setTrack).catch((e) => setError(e.message)); }, [slug]);

  const totalLessons = track?.modules.reduce((n: number, m: any) => n + m.lessons.length, 0) ?? 0;

  return (
    <div>
      <PageHeader eyebrow={eyebrow} title={title} description={description}
        action={<Badge variant="outline" className="font-mono">{totalLessons} lessons</Badge>} />
      <ErrorBox message={error} />
      {!track && !error && <p className="text-sm text-muted-foreground">Loading track…</p>}
      {track && (
        <div className="grid gap-5 lg:grid-cols-2">
          {track.modules.map((module: any) => (
            <Card key={module.id}>
              <CardHeader className="border-b border-border">
                <div className="flex items-start justify-between gap-3">
                  <div className="space-y-1">
                    <CardTitle className="flex items-center gap-2 text-sm"><Layers3 className="h-4 w-4" /> {module.title}</CardTitle>
                    <p className="text-xs text-muted-foreground">{module.description}</p>
                  </div>
                  <Badge variant={module.status === "active" ? "outline" : "muted"}>{module.status}</Badge>
                </div>
              </CardHeader>
              <CardContent className="pt-4">
                {module.lessons.length ? (
                  <Accordion type="single" collapsible>
                    <AccordionItem value="lessons" className="border-0">
                      <AccordionTrigger className="py-0 text-xs uppercase tracking-widest text-muted-foreground">
                        {module.lessons.length} lessons — expand to browse
                      </AccordionTrigger>
                      <AccordionContent>
                        <div className="divide-y divide-border">
                          {module.lessons.map((lesson: any) => (
                            <Link key={lesson.id} href={`/learn/${lesson.id}`} className="group flex items-center justify-between gap-3 py-2.5 text-sm transition-colors hover:text-primary">
                              <span className="flex items-center gap-2"><BookOpen className="h-3.5 w-3.5 text-muted-foreground" /> {lesson.title}</span>
                              <span className="flex items-center gap-2 text-[11px] text-muted-foreground">
                                {lesson.has_exercise && <Badge variant="muted">exercise</Badge>}
                                <ChevronRight className="h-3.5 w-3.5" />
                              </span>
                            </Link>
                          ))}
                        </div>
                      </AccordionContent>
                    </AccordionItem>
                  </Accordion>
                ) : (
                  <p className="text-xs text-muted-foreground">No lessons in this module.</p>
                )}
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
