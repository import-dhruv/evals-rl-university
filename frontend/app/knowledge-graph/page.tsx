"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get } from "@/lib/api";
import { Badge, Card, ErrorBox, PageHeader } from "@/components/ui";

export default function KnowledgeGraphPage() {
  const [graph, setGraph] = useState<any>({ nodes: [], edges: [] });
  const [error, setError] = useState<string | null>(null);
  useEffect(() => { get("/api/university/graph").then(setGraph).catch((e) => setError(e.message)); }, []);

  const byId: Map<string, any> = new Map(graph.nodes.map((n: any) => [n.id, n]));
  return (
    <div>
      <PageHeader eyebrow="Knowledge graph" title="How the field connects"
        description={`${graph.nodes.length} concepts and ${graph.edges.length} prerequisite edges. Every concept links forward to the ideas that depend on it.`} />
      <ErrorBox message={error} />
      <div className="grid gap-4 lg:grid-cols-2">
        {graph.edges.map((e: any, i: number) => (
          <Card key={i} className="flex flex-wrap items-center gap-2 p-4 text-sm">
            <Link className="underline" href={`/university/${e.source}`}>{byId.get(e.source)?.title || e.source}</Link>
            <Badge variant="muted">{e.kind}</Badge>
            <Link className="underline" href={`/university/${e.target}`}>{byId.get(e.target)?.title || e.target}</Link>
          </Card>
        ))}
      </div>
      {!graph.edges.length && <p className="text-sm text-muted-foreground">No edges registered yet.</p>}
    </div>
  );
}
