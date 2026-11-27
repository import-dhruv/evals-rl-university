"use client";

import { useState } from "react";
import Link from "next/link";
import { post, setToken, type User } from "@/lib/api";
import { ErrorBox } from "@/components/ui";

export default function RegisterPage() {
  const [form, setForm] = useState({ email: "", password: "", display_name: "" });
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true);
    setError(null);
    try {
      const data = await post<{ access_token: string; user: User }>("/api/auth/register", form);
      setToken(data.access_token);
      window.location.href = "/";
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="grid min-h-screen place-items-center bg-ink-950 px-4 py-10">
      <div className="w-full max-w-sm">
        <div className="mb-8 text-center">
          <div className="mx-auto mb-3 grid h-10 w-10 place-items-center rounded-md border border-accent-green/40 bg-accent-green/10 text-accent-green">Σ</div>
          <h1 className="text-xl font-semibold tracking-tight">Create your account</h1>
          <p className="mt-1 text-sm text-slate-500">Progress is earned through evidence, not clicks.</p>
        </div>
        <form onSubmit={submit} className="card space-y-4 p-6">
          <ErrorBox message={error} />
          <div>
            <label className="label mb-1.5 block">Display name</label>
            <input className="input" value={form.display_name} onChange={(e) => setForm({ ...form, display_name: e.target.value })} required />
          </div>
          <div>
            <label className="label mb-1.5 block">Email</label>
            <input className="input" type="email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} required />
          </div>
          <div>
            <label className="label mb-1.5 block">Password (min 8 characters)</label>
            <input className="input" type="password" value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} minLength={8} required />
          </div>
          <button className="btn btn-primary w-full" disabled={busy}>{busy ? "Creating…" : "Create account"}</button>
          <p className="text-center text-xs text-slate-500">
            Already registered? <Link className="text-accent-blue" href="/login">Sign in</Link>
          </p>
        </form>
      </div>
    </div>
  );
}
