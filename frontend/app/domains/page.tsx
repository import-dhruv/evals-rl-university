"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get } from "@/lib/api";
import { Badge, Card, PageHeader } from "@/components/ui";

export default function DomainsPage() {
  const [domains, setDomains] = useState<any[]>([]);
  useEffect(() => { get<any[]>("/api/research/domains").then(setDomains).catch(() => {}); }, []);
  return (
    <div>
      <PageHeader eyebrow="Curriculum taxonomy" title="Research domains"
        description="Twelve domains mapped onto the structured university units. Click through to search the underlying concepts." />
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {domains.map((d) => (
          <Card key={d.name} className="space-y-3 p-5">
            <div className="flex items-start justify-between gap-2">
              <h2 className="text-sm font-semibold">{d.name}</h2>
              <Badge variant="outline">{d.unit_count} units</Badge>
            </div>
            <div className="flex flex-wrap gap-1">
              {d.keywords.slice(0, 5).map((k: string) => <Badge key={k} variant="muted">{k}</Badge>)}
            </div>
            <Link className="text-xs underline" href={`/university?q=${encodeURIComponent(d.keywords[0])}`}>Explore related units →</Link>
          </Card>
        ))}
      </div>
    </div>
  );
}
