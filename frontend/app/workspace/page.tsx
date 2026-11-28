"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import { del, get, post, put, getToken } from "@/lib/api";
import { Badge, Button, Card, ErrorBox, PageHeader } from "@/components/ui";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";

export default function WorkspacePage() {
  const [notes, setNotes] = useState<any[]>([]);
  const [ideas, setIdeas] = useState<any[]>([]);
  const [note, setNote] = useState({ title: "", content: "" });
  const [idea, setIdea] = useState({ title: "", problem: "", gap: "", hypothesis: "", experiments: "", contribution: "" });
  const [error, setError] = useState<string | null>(null);

  const load = () => {
    if (!getToken()) return;
    get<any[]>("/api/research/notes").then(setNotes).catch((e) => setError(e.message));
    get<any[]>("/api/research/ideas").then(setIdeas).catch((e) => setError(e.message));
  };
  useEffect(load, []);

  async function addNote() {
    try { await post("/api/research/notes", note); setNote({ title: "", content: "" }); load(); }
    catch (e) { setError((e as Error).message); }
  }
  async function addIdea() {
    try { await post("/api/research/ideas", idea); setIdea({ title: "", problem: "", gap: "", hypothesis: "", experiments: "", contribution: "" }); load(); }
    catch (e) { setError((e as Error).message); }
  }
  async function advance(id: string, status: string) {
    try { await put(`/api/research/ideas/${id}?status=${status}`, {}); load(); }
    catch (e) { setError((e as Error).message); }
  }

  return (
    <div>
      <PageHeader eyebrow="Personal research workspace" title="Research Workspace"
        description="Notebook, hypothesis tracker and experiment linkage. Everything is stored against your account." />
      <ErrorBox message={error} />
      {!getToken() ? <Card className="p-6 text-sm"><Link className="underline" href="/login">Sign in</Link> to use your workspace.</Card> : (
        <Tabs defaultValue="notes">
          <TabsList>
            <TabsTrigger value="notes">Research notebook</TabsTrigger>
            <TabsTrigger value="ideas">Research ideas</TabsTrigger>
          </TabsList>
          <TabsContent value="notes" className="space-y-5">
            <Card className="space-y-3 p-5">
              <Input placeholder="Note title" value={note.title} onChange={(e) => setNote({ ...note, title: e.target.value })} />
              <Textarea rows={8} placeholder="Markdown and LaTeX notes, observations, code snippets…" value={note.content} onChange={(e) => setNote({ ...note, content: e.target.value })} />
              <Button onClick={addNote} disabled={!note.title}>Save note</Button>
            </Card>
            {notes.map((n) => (
              <Card key={n.id} className="p-5">
                <div className="flex items-start justify-between gap-3">
                  <h3 className="font-medium">{n.title}</h3>
                  <Button variant="ghost" size="sm" onClick={async () => { await del(`/api/research/notes/${n.id}`); load(); }}>Delete</Button>
                </div>
                <p className="mt-2 whitespace-pre-wrap text-sm text-muted-foreground">{n.content}</p>
              </Card>
            ))}
          </TabsContent>
          <TabsContent value="ideas" className="space-y-5">
            <Card className="grid gap-3 p-5 sm:grid-cols-2">
              {(["title","problem","gap","hypothesis","experiments","contribution"] as const).map((k) => (
                <div key={k} className="space-y-1">
                  <label className="label">{k}</label>
                  {k === "title" ? <Input value={idea[k]} onChange={(e) => setIdea({ ...idea, [k]: e.target.value })} /> : <Textarea rows={3} value={idea[k]} onChange={(e) => setIdea({ ...idea, [k]: e.target.value })} />}
                </div>
              ))}
              <Button onClick={addIdea} disabled={!idea.title}>Save research idea</Button>
            </Card>
            {ideas.map((i) => (
              <Card key={i.id} className="space-y-2 p-5">
                <div className="flex items-center justify-between gap-2">
                  <h3 className="font-medium">{i.title}</h3><Badge variant="muted">{i.status}</Badge>
                </div>
                <p className="text-sm"><span className="text-muted-foreground">Gap: </span>{i.gap}</p>
                <p className="text-sm"><span className="text-muted-foreground">Hypothesis: </span>{i.hypothesis}</p>
                <div className="flex gap-2">
                  {["idea", "testing", "published"].map((s) => <Button key={s} size="sm" variant={i.status === s ? "default" : "outline"} onClick={() => advance(i.id, s)}>{s}</Button>)}
                </div>
              </Card>
            ))}
          </TabsContent>
        </Tabs>
      )}
    </div>
  );
}
