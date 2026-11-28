"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { Search } from "lucide-react";
import { get } from "@/lib/api";
import { Badge, Button, Card, ErrorBox, PageHeader } from "@/components/ui";
import { Input } from "@/components/ui/input";
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@/components/ui/accordion";

export default function UniversityPage() {
  const [tree, setTree] = useState<any[]>([]);
  const [results, setResults] = useState<any[] | null>(null);
  const [q, setQ] = useState("");
  const [error, setError] = useState<string | null>(null);

  useEffect(() => { get<any[]>("/api/university/tree").then(setTree).catch((e) => setError(e.message)); }, []);
  useEffect(() => {
    if (!q.trim()) { setResults(null); return; }
    const t = setTimeout(() => get<any[]>(`/api/university/search?q=${encodeURIComponent(q)}`).then(setResults).catch(() => {}), 250);
    return () => clearTimeout(t);
  }, [q]);

  const total = tree.reduce((n, t) => n + t.modules.reduce((m: number, mod: any) => m + mod.units.length, 0), 0);

  return (
    <div>
      <PageHeader eyebrow="Complete curriculum" title="Research University"
        description="A hierarchical knowledge tree: every unit contains intuition, formal derivation, code, experiment design, research context and a mastery assessment."
        action={<Badge variant="outline" className="font-mono">{total} units</Badge>} />
      <ErrorBox message={error} />
      <div className="mb-6 flex flex-wrap gap-3">
        <div className="relative min-w-64 flex-1">
          <Search className="absolute left-2.5 top-2.5 h-4 w-4 text-muted-foreground" />
          <Input className="pl-9" placeholder="Search the entire university…" value={q} onChange={(e) => setQ(e.target.value)} />
        </div>
        <Button asChild variant="outline"><Link href="/knowledge-graph">Knowledge graph →</Link></Button>
      </div>

      {results && (
        <Card className="mb-6 p-4">
          <div className="label mb-3">{results.length} results</div>
          <div className="space-y-1">
            {results.map((r) => (
              <Link key={r.id} href={`/university/${r.id}`} className="block rounded-md px-2 py-2 text-sm hover:bg-accent">
                <span className="font-medium">{r.title}</span>
                <span className="ml-2 text-xs text-muted-foreground">{r.track} · {r.module}</span>
              </Link>
            ))}
          </div>
        </Card>
      )}

      <div className="space-y-8">
        {tree.map((track) => (
          <section key={track.track}>
            <h2 className="mb-3 text-lg font-semibold tracking-tight">{track.track}</h2>
            <div className="grid gap-4 lg:grid-cols-2">
              {track.modules.map((mod: any) => (
                <Card key={mod.module} className="p-4">
                  <Accordion type="single" collapsible>
                    <AccordionItem value="units" className="border-0">
                      <AccordionTrigger className="py-0 text-sm">{mod.module} <Badge variant="muted" className="ml-2">{mod.units.length}</Badge></AccordionTrigger>
                      <AccordionContent>
                        <div className="space-y-1 pt-2">
                          {mod.units.map((u: any) => (
                            <Link key={u.id} href={`/university/${u.id}`} className="flex items-center justify-between gap-2 rounded-md px-2 py-1.5 text-sm hover:bg-accent">
                              <span>{u.title}</span>
                              <span className="flex gap-1">
                                {u.mastered && <Badge>mastered</Badge>}
                                <Badge variant="muted">{u.word_count}w</Badge>
                              </span>
                            </Link>
                          ))}
                        </div>
                      </AccordionContent>
                    </AccordionItem>
                  </Accordion>
                </Card>
              ))}
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}
