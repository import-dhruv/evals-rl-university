"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { get, getToken } from "@/lib/api";
import { Badge, Button, Card, Markdown, PageHeader } from "@/components/ui";

export default function PortfolioPage() {
  const [report, setReport] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!getToken()) return;
    get("/api/progress/portfolio").then(setReport).catch((e) => setError(e.message));
  }, []);

  return (
    <div>
      <PageHeader eyebrow="Research portfolio" title="Your documented work" description="Generated from stored evidence, experiments, reproductions and explanations. Copy it into your own repository and extend it." />
      {error && <p className="mb-4 text-sm text-destructive">{error}</p>}
      {!getToken() ? <div className="card p-6 text-sm text-muted-foreground"><Link href="/login" className="text-foreground">Sign in</Link> to generate your portfolio.</div> : report ? (
        <div className="card p-6 sm:p-8">
          <div className="mb-5"><Badge variant="outline" className="font-mono">{report.evidence_count} evidence records included</Badge></div>
          <Markdown>{report.markdown}</Markdown>
        </div>
      ) : <p className="text-sm text-foreground0">Generating report…</p>}
    </div>
  );
}
