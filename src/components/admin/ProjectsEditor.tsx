"use client";

import { useState } from "react";
import { v4 as uuidv4 } from "uuid";
import { ImageUpload } from "./ImageUpload";
import { MarkdownEditor } from "./MarkdownEditor";
import { LanguageSwitch } from "./LanguageSwitch";
import type { LocalizedString } from "@/lib/localized";

interface Project {
  id: string;
  title: LocalizedString | string;
  summary: LocalizedString | string;
  description: LocalizedString | string;
  image: string;
  videoUrl: string;
  projectUrl: string;
  tags: string[];
}

interface ProjectsEditorProps {
  value: Project[];
  onChange: (value: Project[]) => void;
}

type Lang = "zh" | "en";

function getLocal(val: unknown, lang: Lang): string {
  if (typeof val === "string") return val;
  if (val && typeof val === "object" && lang in (val as Record<string, unknown>)) {
    return (val as Record<string, string>)[lang] || "";
  }
  return "";
}

function setLocal(current: unknown, lang: Lang, text: string): { zh: string; en: string } {
  const base: { zh: string; en: string } =
    typeof current === "object" && current !== null && "zh" in current
      ? { ...(current as { zh: string; en: string }) }
      : { zh: "", en: "" };
  return { ...base, [lang]: text };
}

const localizedFields = new Set(["title", "summary", "description"]);

export function ProjectsEditor({ value, onChange }: ProjectsEditorProps) {
  const [lang, setLang] = useState<Lang>("en");

  const add = () => {
    onChange([
      ...value,
      { id: uuidv4(), title: { zh: "", en: "" }, summary: { zh: "", en: "" }, description: { zh: "", en: "" }, image: "", videoUrl: "", projectUrl: "", tags: [] },
    ]);
  };

  const update = (id: string, field: string, val: string | string[]) => {
    onChange(
      value.map((p) => {
        if (p.id !== id) return p;
        if (localizedFields.has(field) && typeof val === "string") {
          const current = p[field as keyof Project];
          return { ...p, [field]: setLocal(current, lang, val) };
        }
        return { ...p, [field]: val };
      })
    );
  };

  const remove = (id: string) => {
    onChange(value.filter((p) => p.id !== id));
  };

  const inputClass = "w-full p-2.5 rounded-lg border border-[var(--border)] bg-[var(--surface)] text-sm focus:outline-none focus:ring-2 focus:ring-[var(--accent)]";

  return (
    <fieldset className="space-y-4">
      <div className="flex items-center justify-between mb-4">
        <legend className="text-lg font-semibold" style={{ color: "var(--foreground)" }}>Projects</legend>
        <div className="flex items-center gap-3">
          <LanguageSwitch lang={lang} onChange={setLang} />
          <button type="button" onClick={add} className="px-3 py-1.5 rounded-lg text-sm font-medium text-white bg-[var(--accent)] hover:opacity-90">
            + Add Project
          </button>
        </div>
      </div>

      {value.map((project, i) => (
        <div key={project.id} className="p-4 rounded-xl border border-[var(--border)] bg-[var(--card)] space-y-4">
          <div className="flex items-center justify-between">
            <span className="text-xs font-medium" style={{ color: "var(--muted)" }}>Project {i + 1}</span>
            <button type="button" onClick={() => remove(project.id)} className="text-xs px-1.5 py-0.5 rounded text-red-500 hover:bg-red-50 dark:hover:bg-red-950">Delete</button>
          </div>

          <div className="grid gap-3 sm:grid-cols-2">
            <input
              type="text"
              placeholder={`Project name (${lang === "zh" ? "中文" : "EN"})`}
              value={getLocal(project.title, lang)}
              onChange={(e) => update(project.id, "title", e.target.value)}
              className={inputClass} style={{ color: "var(--foreground)" }}
            />
            <input
              type="text"
              placeholder={`One-line summary (${lang === "zh" ? "中文" : "EN"})`}
              value={getLocal(project.summary, lang)}
              onChange={(e) => update(project.id, "summary", e.target.value)}
              className={inputClass} style={{ color: "var(--foreground)" }}
            />
          </div>

          <MarkdownEditor
            value={getLocal(project.description, lang)}
            onChange={(val) => update(project.id, "description", val)}
            label={`Full Description (Markdown) (${lang === "zh" ? "中文" : "EN"})`}
          />

          <div className="grid gap-3 sm:grid-cols-2">
            <input
              type="url" placeholder="Project URL" value={project.projectUrl}
              onChange={(e) => update(project.id, "projectUrl", e.target.value)}
              className={inputClass} style={{ color: "var(--foreground)" }}
            />
            <input
              type="url" placeholder="Video URL (YouTube embed)" value={project.videoUrl}
              onChange={(e) => update(project.id, "videoUrl", e.target.value)}
              className={inputClass} style={{ color: "var(--foreground)" }}
            />
          </div>

          <ImageUpload
            value={project.image}
            onChange={(url) => update(project.id, "image", url)}
            label="Cover Image"
          />

          <div>
            <label className="block text-sm font-medium mb-1" style={{ color: "var(--foreground)" }}>Tags</label>
            <div className="flex flex-wrap gap-2 mb-2">
              {project.tags.map((tag, tagI) => (
                <span key={tagI} className="inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs border border-[var(--border)] bg-[var(--surface)]" style={{ color: "var(--foreground)" }}>
                  {tag}
                  <button
                    type="button"
                    onClick={() => update(project.id, "tags", project.tags.filter((_, j) => j !== tagI))}
                    className="text-red-400 hover:text-red-600"
                  >&times;</button>
                </span>
              ))}
            </div>
            <div className="flex gap-2">
              <input
                type="text" placeholder="Add tag..."
                className={`${inputClass} flex-1`}
                style={{ color: "var(--foreground)" }}
                onKeyDown={(e) => {
                  if (e.key === "Enter") {
                    e.preventDefault();
                    const input = e.currentTarget;
                    const trimmed = input.value.trim();
                    if (trimmed && !project.tags.includes(trimmed)) {
                      update(project.id, "tags", [...project.tags, trimmed]);
                      input.value = "";
                    }
                  }
                }}
              />
            </div>
          </div>
        </div>
      ))}
    </fieldset>
  );
}
