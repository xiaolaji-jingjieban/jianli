"use client";

import { useState } from "react";
import ReactMarkdown from "react-markdown";

interface MarkdownEditorProps {
  value: string;
  onChange: (value: string) => void;
  label?: string;
}

export function MarkdownEditor({ value, onChange, label = "Content" }: MarkdownEditorProps) {
  const [preview, setPreview] = useState(false);

  return (
    <div>
      <div className="flex items-center justify-between mb-2">
        <label className="text-sm font-medium" style={{ color: "var(--foreground)" }}>
          {label}
        </label>
        <button
          type="button"
          onClick={() => setPreview(!preview)}
          className="text-xs px-2 py-1 rounded border border-[var(--border)]"
          style={{ color: "var(--muted)" }}
        >
          {preview ? "Edit" : "Preview"}
        </button>
      </div>

      {preview ? (
        <div className="prose-custom min-h-[100px] p-3 rounded-lg border border-[var(--border)] bg-[var(--surface)]">
          <ReactMarkdown>{value || "Nothing to preview"}</ReactMarkdown>
        </div>
      ) : (
        <textarea
          value={value}
          onChange={(e) => onChange(e.target.value)}
          rows={8}
          className="w-full p-3 rounded-lg border border-[var(--border)] bg-[var(--surface)] text-sm resize-y focus:outline-none focus:ring-2 focus:ring-[var(--accent)]"
          style={{ color: "var(--foreground)" }}
          placeholder="Write markdown here..."
        />
      )}
    </div>
  );
}
