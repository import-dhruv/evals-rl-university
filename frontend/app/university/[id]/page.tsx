"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { ArrowLeft } from "lucide-react";
import { get, post, getToken } from "@/lib/api";
import { Badge, Button, Card, ErrorBox, Markdown, PageHeader } from "@/components/ui";
import { Textarea } from "@/components/ui/textarea";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";

export default function UnitPage() {
  const { id } = useParams<{ id: string }>();
  const [unit, setUnit] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);
  const [answers, setAnswers] = useState<string[]>([]);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(false);

  useEffect(() => {
    get(`/api/university/units/${id}`).then((u) => { setUnit(u); setAnswers(u.answers || []); }).catch((e) => setError(e.message));
  }, [id]);

  async function submit() {
    if (!unit) return;
    setBusy(true); setError(null);
    try {
      await post(`/api/university/units/${id}/assessment`, { answers });
      setDone(true);
    } catch (e) { setError((e as Error).message); }
    finally { setBusy(false); }
  }

  return (
    <div>
      <ErrorBox message={error} />
      {!unit && !error && <p className="text-sm text-muted-foreground">Loading unit…</p>}
      {unit && (
        <>
          <PageHeader eyebrow={`${unit.track} · ${unit.module}`} title={unit.title}
            description={`${unit.word_count} words · version ${unit.version} · mastery requires derivation, implementation and experiment design.`}
            action={<Button asChild variant="outline" size="sm"><Link href="/university"><ArrowLeft className="h-4 w-4" /> University</Link></Button>} />

          <div className="mb-6 flex flex-wrap gap-2">
            {unit.prerequisites.map((p: string) => <Link key={p} href={`/university/${p}`}><Badge variant="muted">prereq: {unit.prerequisite_titles[p] || p}</Badge></Link>)}
            {unit.mastered && <Badge>mastered</Badge>}
          </div>

          <Tabs defaultValue="textbook">
            <TabsList>
              <TabsTrigger value="textbook">Textbook chapter</TabsTrigger>
              <TabsTrigger value="assessment">Mastery assessment</TabsTrigger>
            </TabsList>
            <TabsContent value="textbook">
              <Card className="p-5 sm:p-8"><Markdown>{unit.content_markdown}</Markdown></Card>
            </TabsContent>
            <TabsContent value="assessment">
              <Card className="space-y-5 p-6">
                <div>
                  <h2 className="text-base font-semibold">Prove you understand</h2>
                  <p className="mt-1 text-sm text-muted-foreground">Each answer must contain at least 40 characters of reasoning. Reading the chapter earns nothing.</p>
                </div>
                {!getToken() && <p className="text-sm text-muted-foreground"><Link className="underline" href="/login">Sign in</Link> to submit answers.</p>}
                {unit.assessment_questions?.map((q: string, i: number) => (
                  <div key={i} className="space-y-2">
                    <p className="text-sm font-medium">{i + 1}. {q}</p>
                    <Textarea rows={5} value={answers[i] || ""} onChange={(e) => {
                      const next = [...answers]; next[i] = e.target.value; setAnswers(next);
                    }} placeholder="Write your derivation, code reasoning or experiment design…" />
                  </div>
                ))}
                {getToken() && <Button onClick={submit} disabled={busy || done}>{done ? "Assessment submitted — mastery recorded" : busy ? "Saving…" : "Submit assessment"}</Button>}
              </Card>
            </TabsContent>
          </Tabs>
        </>
      )}
    </div>
  );
}
