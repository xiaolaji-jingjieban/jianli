"use client";

import { useState } from "react";
import { v4 as uuidv4 } from "uuid";
import { LanguageSwitch } from "./LanguageSwitch";

interface FieldConfig {
  org: string;
  role: string;
  hasCurrent?: boolean;
}

interface ExperienceEditorProps {
  value: Record<string, string | boolean>[];
  onChange: (value: Record<string, string | boolean>[]) => void;
  title: string;
  fields: FieldConfig;
  defaultEntry: Record<string, string | boolean>;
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

export function ExperienceEditor({ value, onChange, title, fields, defaultEntry }: ExperienceEditorProps) {
  const [lang, setLang] = useState<Lang>("en");
  const translatableFields = new Set([fields.role, "description"]);

  const add = () => {
    onChange([...value, { id: uuidv4(), ...defaultEntry }]);
  };

  const update = (id: string, field: string, val: string | boolean) => {
    onChange(
      value.map((entry) => {
        if (entry.id !== id) return entry;
        if (translatableFields.has(field) && typeof val === "string") {
          return { ...entry, [field]: setLocal(entry[field], lang, val) as unknown as string };
        }
        return { ...entry, [field]: val };
      })
    );
  };

  const remove = (id: string) => {
    onChange(value.filter((e) => e.id !== id));
  };

  const moveUp = (index: number) => {
    if (index === 0) return;
    const next = [...value];
    [next[index - 1], next[index]] = [next[index], next[index - 1]];
    onChange(next);
  };

  const moveDown = (index: number) => {
    if (index === value.length - 1) return;
    const next = [...value];
    [next[index], next[index + 1]] = [next[index + 1], next[index]];
    onChange(next);
  };

  const inputClass = "w-full p-2.5 rounded-lg border border-[var(--border)] bg-[var(--surface)] text-sm focus:outline-none focus:ring-2 focus:ring-[var(--accent)]";

  return (
    <fieldset className="space-y-4">
      <div className="flex items-center justify-between mb-4">
        <legend className="text-lg font-semibold" style={{ color: "var(--foreground)" }}>{title}</legend>
        <div className="flex items-center gap-3">
          <LanguageSwitch lang={lang} onChange={setLang} />
          <button type="button" onClick={add} className="px-3 py-1.5 rounded-lg text-sm font-medium text-white bg-[var(--accent)] hover:opacity-90">
            + Add Entry
          </button>
        </div>
      </div>

      {value.map((entry, i) => (
        <div key={entry.id as string} className="p-4 rounded-xl border border-[var(--border)] bg-[var(--card)] space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-xs font-medium" style={{ color: "var(--muted)" }}>Entry {i + 1}</span>
            <div className="flex gap-1">
              <button type="button" onClick={() => moveUp(i)} className="text-xs px-1.5 py-0.5 rounded border border-[var(--border)]" style={{ color: "var(--muted)" }}>&uarr;</button>
              <button type="button" onClick={() => moveDown(i)} className="text-xs px-1.5 py-0.5 rounded border border-[var(--border)]" style={{ color: "var(--muted)" }}>&darr;</button>
              <button type="button" onClick={() => remove(entry.id as string)} className="text-xs px-1.5 py-0.5 rounded text-red-500 hover:bg-red-50 dark:hover:bg-red-950">Delete</button>
            </div>
          </div>

          <div className="grid gap-3 sm:grid-cols-2">
            <input
              type="text" placeholder={fields.org === "company" ? "Company" : "School"}
              value={(entry[fields.org] as string) || ""}
              onChange={(e) => update(entry.id as string, fields.org, e.target.value)}
              className={inputClass} style={{ color: "var(--foreground)" }}
            />
            <input
              type="text"
              placeholder={`${fields.role === "position" ? "Position" : "Degree"} (${lang === "zh" ? "中文" : "EN"})`}
              value={getLocal(entry[fields.role], lang)}
              onChange={(e) => update(entry.id as string, fields.role, e.target.value)}
              className={inputClass} style={{ color: "var(--foreground)" }}
            />
          </div>

          <div className="grid gap-3 sm:grid-cols-2">
            <input
              type="month" value={(entry.startDate as string) || ""}
              onChange={(e) => update(entry.id as string, "startDate", e.target.value)}
              className={inputClass} style={{ color: "var(--foreground)" }}
            />
            <div className="flex items-center gap-2">
              <input
                type="month" value={(entry.endDate as string) || ""}
                onChange={(e) => update(entry.id as string, "endDate", e.target.value)}
                disabled={fields.hasCurrent ? (entry.current as boolean) : false}
                className={`${inputClass} flex-1`}
                style={{ color: "var(--foreground)" }}
              />
              {fields.hasCurrent && (
                <label className="flex items-center gap-1 text-sm shrink-0" style={{ color: "var(--muted)" }}>
                  <input
                    type="checkbox" checked={(entry.current as boolean) || false}
                    onChange={(e) => update(entry.id as string, "current", e.target.checked)}
                    className="accent-[var(--accent)]"
                  />
                  Current
                </label>
              )}
            </div>
          </div>

          <textarea
            placeholder={`Description (${lang === "zh" ? "中文" : "EN"})`}
            value={getLocal(entry.description, lang)}
            onChange={(e) => update(entry.id as string, "description", e.target.value)}
            rows={3} className={inputClass + " resize-y"}
            style={{ color: "var(--foreground)" }}
          />
        </div>
      ))}
    </fieldset>
  );
}
