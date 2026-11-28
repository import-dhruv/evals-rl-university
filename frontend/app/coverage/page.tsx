"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get } from "@/lib/api";
import { Badge, Card, PageHeader, StatCard } from "@/components/ui";

export default function CoveragePage() {
  const [audit, setAudit] = useState<any>(null);
  useEffect(() => { get("/api/research/coverage-audit").then(setAudit).catch(() => {}); }, []);

  return (
    <div>
      <PageHeader eyebrow="Quality control" title="Curriculum coverage audit"
        description="Measured completeness of every structured unit. A unit is complete only with code, experiment, references, derivation, prerequisites and assessment." />
      {audit && (
        <>
          <div className="mb-6 grid gap-3 sm:grid-cols-3">
            <StatCard label="Units" value={audit.total_units} />
            <StatCard label="Average quality" value={`${Math.round(audit.average_quality * 100)}%`} />
            <StatCard label="Needs work" value={audit.units.filter((u: any) => u.quality_score < 1).length} />
          </div>
          <Card className="p-4">
            <div className="space-y-2">
              {audit.units.map((u: any) => (
                <div key={u.id} className="flex flex-wrap items-center justify-between gap-2 rounded-md border border-border px-3 py-2 text-sm">
                  <Link className="underline" href={`/university/${u.id}`}>{u.title}</Link>
                  <span className="flex flex-wrap gap-1">
                    <Badge>{Math.round(u.quality_score * 100)}%</Badge>
                    <Badge variant="muted">{u.word_count}w</Badge>
                    {u.missing.map((m: string) => <Badge key={m} variant="outline">{m}</Badge>)}
                  </span>
                </div>
              ))}
            </div>
          </Card>
        </>
      )}
    </div>
  );
}
