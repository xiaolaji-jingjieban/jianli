"use client";

import { useState, useEffect, useCallback } from "react";
import { AdminForm } from "@/components/admin/AdminForm";
import type { ResumeData } from "@/lib/storage";

export default function AdminPage() {
  const [authenticated, setAuthenticated] = useState(false);
  const [checking, setChecking] = useState(true);
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [data, setData] = useState<ResumeData | null>(null);

  // Check if already authenticated
  const checkAuth = useCallback(async () => {
    try {
      const res = await fetch("/api/auth");
      const data = await res.json();
      if (data.authenticated) {
        setAuthenticated(true);
      }
    } catch {
      // not authenticated
    }
    setChecking(false);
  }, []);

  useEffect(() => {
    checkAuth();
  }, [checkAuth]);

  const login = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const res = await fetch("/api/auth", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ password }),
      });

      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.error || "Invalid password");
      }

      setAuthenticated(true);
      // Fetch resume data after auth
      const dataRes = await fetch("/api/resume");
      const resumeData = await dataRes.json();
      setData(resumeData);
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : "Authentication failed");
    } finally {
      setLoading(false);
    }
  };

  // Fetch data once authenticated
  useEffect(() => {
    if (authenticated && !data) {
      fetch("/api/resume")
        .then((r) => r.json())
        .then(setData)
        .catch(console.error);
    }
  }, [authenticated, data]);

  if (checking) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="w-6 h-6 border-2 border-[var(--accent)] border-t-transparent rounded-full animate-spin" />
      </div>
    );
  }

  if (!authenticated) {
    return (
      <div className="min-h-screen flex items-center justify-center p-6">
        <div className="w-full max-w-sm">
          <h1 className="text-2xl font-bold text-center mb-2">Admin Access</h1>
          <p className="text-sm text-center mb-6" style={{ color: "var(--muted)" }}>
            Enter the admin password to edit your resume.
          </p>

          <form onSubmit={login} className="space-y-4">
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="Password"
              autoFocus
              className="w-full p-3 rounded-lg border border-[var(--border)] bg-[var(--surface)] text-base focus:outline-none focus:ring-2 focus:ring-[var(--accent)]"
              style={{ color: "var(--foreground)" }}
            />

            {error && (
              <p className="text-sm text-red-500">{error}</p>
            )}

            <button
              type="submit"
              disabled={loading || !password}
              className="w-full py-3 rounded-lg text-base font-medium text-white bg-[var(--accent)] hover:opacity-90 disabled:opacity-50 transition-opacity"
            >
              {loading ? "Verifying..." : "Login"}
            </button>
          </form>

          <p className="mt-4 text-xs text-center" style={{ color: "var(--muted)" }}>
            <a href="/" className="underline">Back to portfolio</a>
          </p>
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="w-6 h-6 border-2 border-[var(--accent)] border-t-transparent rounded-full animate-spin" />
      </div>
    );
  }

  return <AdminForm initialData={data} />;
}
