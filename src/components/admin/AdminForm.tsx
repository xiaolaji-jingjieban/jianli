"use client";

import { useState } from "react";
import { BasicInfoEditor } from "./BasicInfoEditor";
import { SkillsEditor } from "./SkillsEditor";
import { ExperienceEditor } from "./ExperienceEditor";
import { ProjectsEditor } from "./ProjectsEditor";
import { ContactEditor } from "./ContactEditor";
import type { ResumeData } from "@/lib/storage";

interface AdminFormProps {
  initialData: ResumeData;
}

export function AdminForm({ initialData }: AdminFormProps) {
  const [data, setData] = useState<ResumeData>(initialData);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState<{ type: "success" | "error"; text: string } | null>(null);

  const save = async () => {
    setSaving(true);
    setMessage(null);

    try {
      const res = await fetch("/api/resume", {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.error || "Save failed");
      }

      setMessage({ type: "success", text: "Saved successfully!" });
    } catch (err: unknown) {
      setMessage({ type: "error", text: err instanceof Error ? err.message : "Failed to save" });
    } finally {
      setSaving(false);
    }
  };

  const logout = async () => {
    await fetch("/api/auth", { method: "DELETE" });
    window.location.href = "/";
  };

  return (
    <div className="min-h-screen pt-16" style={{ color: "var(--foreground)" }}>
      <div className="section-container !pt-8 !pb-8">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-2xl font-bold">Edit Resume</h1>
            <p className="text-sm mt-1" style={{ color: "var(--muted)" }}>
              Changes are saved to the server. Refresh the public page to see updates.
            </p>
          </div>
          <div className="flex items-center gap-3">
            <button
              onClick={logout}
              className="px-4 py-2 rounded-lg text-sm font-medium border border-[var(--border)] hover:bg-[var(--surface)] transition-colors"
            >
              Logout
            </button>
            <button
              onClick={save}
              disabled={saving}
              className="px-6 py-2 rounded-lg text-sm font-medium text-white bg-[var(--accent)] hover:opacity-90 disabled:opacity-50 transition-opacity"
            >
              {saving ? "Saving..." : "Save All Changes"}
            </button>
          </div>
        </div>

        {message && (
          <div
            className={`mb-6 p-3 rounded-lg text-sm ${
              message.type === "success"
                ? "bg-green-50 dark:bg-green-950 text-green-700 dark:text-green-300"
                : "bg-red-50 dark:bg-red-950 text-red-700 dark:text-red-300"
            }`}
          >
            {message.text}
          </div>
        )}

        <div className="space-y-10 max-w-2xl">
          <BasicInfoEditor
            value={data.basics}
            onChange={(basics) => setData({ ...data, basics: basics as ResumeData["basics"] })}
          />
          <hr className="border-[var(--border)]" />
          <SkillsEditor
            value={data.skills}
            onChange={(skills) => setData({ ...data, skills })}
          />
          <hr className="border-[var(--border)]" />
          <ExperienceEditor
            title="Work Experience"
            value={data.experience as unknown as Record<string, string | boolean>[]}
            onChange={(experience) => setData({ ...data, experience: experience as unknown as ResumeData["experience"] })}
            fields={{ org: "company", role: "position", hasCurrent: true }}
            defaultEntry={{ company: "", position: "", startDate: "", endDate: "", current: false, description: "" }}
          />
          <hr className="border-[var(--border)]" />
          <ExperienceEditor
            title="Education"
            value={data.education as unknown as Record<string, string | boolean>[]}
            onChange={(education) => setData({ ...data, education: education as unknown as ResumeData["education"] })}
            fields={{ org: "school", role: "degree" }}
            defaultEntry={{ school: "", degree: "", startDate: "", endDate: "", description: "" }}
          />
          <hr className="border-[var(--border)]" />
          <ProjectsEditor
            value={data.projects}
            onChange={(projects) => setData({ ...data, projects: projects as ResumeData["projects"] })}
          />
          <hr className="border-[var(--border)]" />
          <ContactEditor
            value={data.contact}
            onChange={(contact) => setData({ ...data, contact })}
          />
        </div>

        <div className="mt-10 pt-6 border-t border-[var(--border)]">
          <button
            onClick={save}
            disabled={saving}
            className="px-8 py-3 rounded-lg text-base font-medium text-white bg-[var(--accent)] hover:opacity-90 disabled:opacity-50 transition-opacity"
          >
            {saving ? "Saving..." : "Save All Changes"}
          </button>
        </div>
      </div>
    </div>
  );
}
