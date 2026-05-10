"use client";

import { useState } from "react";

interface SkillsEditorProps {
  value: string[];
  onChange: (value: string[]) => void;
}

export function SkillsEditor({ value, onChange }: SkillsEditorProps) {
  const [newSkill, setNewSkill] = useState("");

  const add = () => {
    const trimmed = newSkill.trim();
    if (trimmed && !value.includes(trimmed)) {
      onChange([...value, trimmed]);
      setNewSkill("");
    }
  };

  const remove = (index: number) => {
    onChange(value.filter((_, i) => i !== index));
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

  return (
    <fieldset className="space-y-3">
      <legend className="text-lg font-semibold mb-4" style={{ color: "var(--foreground)" }}>
        Skills
      </legend>

      <div className="flex gap-2">
        <input
          type="text"
          value={newSkill}
          onChange={(e) => setNewSkill(e.target.value)}
          onKeyDown={(e) => { if (e.key === "Enter") { e.preventDefault(); add(); } }}
          placeholder="Add a skill..."
          className="flex-1 p-2.5 rounded-lg border border-[var(--border)] bg-[var(--surface)] text-sm focus:outline-none focus:ring-2 focus:ring-[var(--accent)]"
          style={{ color: "var(--foreground)" }}
        />
        <button
          type="button"
          onClick={add}
          className="px-4 py-2 rounded-lg text-sm font-medium text-white bg-[var(--accent)] hover:opacity-90"
        >
          Add
        </button>
      </div>

      <ul className="space-y-1.5">
        {value.map((skill, i) => (
          <li key={i} className="flex items-center gap-2 p-2 rounded-lg border border-[var(--border)] bg-[var(--surface)]">
            <span className="flex-1 text-sm" style={{ color: "var(--foreground)" }}>{skill}</span>
            <button type="button" onClick={() => moveUp(i)} className="text-xs px-1.5 py-0.5 rounded border border-[var(--border)]" style={{ color: "var(--muted)" }}>&uarr;</button>
            <button type="button" onClick={() => moveDown(i)} className="text-xs px-1.5 py-0.5 rounded border border-[var(--border)]" style={{ color: "var(--muted)" }}>&darr;</button>
            <button type="button" onClick={() => remove(i)} className="text-xs px-1.5 py-0.5 rounded text-red-500 hover:bg-red-50 dark:hover:bg-red-950">Delete</button>
          </li>
        ))}
      </ul>
    </fieldset>
  );
}
