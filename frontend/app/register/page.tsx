"use client";

import { useState } from "react";
import Link from "next/link";
import { ArrowRight, Sigma } from "lucide-react";
import { post, setToken, type User } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { ErrorBox } from "@/components/ui";

export default function RegisterPage() {
  const [form, setForm] = useState({ email: "", password: "", display_name: "" });
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setError(null);
    try {
      const data = await post<{ access_token: string; user: User }>("/api/auth/register", form);
      setToken(data.access_token);
      window.location.href = "/";
    } catch (err) { setError((err as Error).message); }
    finally { setBusy(false); }
  }

  return (
    <div className="grid min-h-screen place-items-center bg-background px-4 py-10">
      <div className="w-full max-w-sm space-y-6">
        <div className="text-center">
          <div className="mx-auto mb-4 grid h-11 w-11 place-items-center rounded-lg bg-primary text-primary-foreground"><Sigma className="h-5 w-5" /></div>
          <h1 className="text-xl font-semibold tracking-tight">Create your account</h1>
          <p className="mt-1 text-sm text-muted-foreground">Progress is earned through evidence, not clicks.</p>
        </div>
        <Card>
          <CardHeader>
            <CardTitle>New learner</CardTitle>
            <CardDescription>No credit card. No passive completion metrics.</CardDescription>
          </CardHeader>
          <CardContent>
            <form onSubmit={submit} className="space-y-4">
              <ErrorBox message={error} />
              <div className="space-y-2">
                <Label htmlFor="name">Display name</Label>
                <Input id="name" value={form.display_name} onChange={(e) => setForm({ ...form, display_name: e.target.value })} required />
              </div>
              <div className="space-y-2">
                <Label htmlFor="email">Email</Label>
                <Input id="email" type="email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} required />
              </div>
              <div className="space-y-2">
                <Label htmlFor="password">Password (min 8 characters)</Label>
                <Input id="password" type="password" value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} minLength={8} required />
              </div>
              <Button className="w-full" disabled={busy}>{busy ? "Creating…" : <>Create account <ArrowRight className="h-4 w-4" /></>}</Button>
              <p className="text-center text-xs text-muted-foreground">
                Already registered? <Link className="underline" href="/login">Sign in</Link>
              </p>
            </form>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
