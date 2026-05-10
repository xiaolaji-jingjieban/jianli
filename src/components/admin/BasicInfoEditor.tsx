"use client";

import { useState } from "react";
import { ImageUpload } from "./ImageUpload";
import { LanguageSwitch } from "./LanguageSwitch";
import type { LocalizedString } from "@/lib/localized";

interface BasicInfo {
  name: string;
  label: LocalizedString | string;
  image: string;
  bio: LocalizedString | string;
  location: LocalizedString | string;
}

interface BasicInfoEditorProps {
  value: BasicInfo;
  onChange: (value: BasicInfo) => void;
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

const localizedFields = new Set(["label", "bio", "location"]);

export function BasicInfoEditor({ value, onChange }: BasicInfoEditorProps) {
  const [lang, setLang] = useState<Lang>("en");

  const update = (field: string, val: string) => {
    if (localizedFields.has(field)) {
      const current = value[field as keyof BasicInfo];
      onChange({ ...value, [field]: setLocal(current, lang, val) } as BasicInfo);
    } else {
      onChange({ ...value, [field]: val } as BasicInfo);
    }
  };

  const inputClass = "w-full p-2.5 rounded-lg border border-[var(--border)] bg-[var(--surface)] text-sm focus:outline-none focus:ring-2 focus:ring-[var(--accent)]";

  return (
    <fieldset className="space-y-4">
      <div className="flex items-center justify-between mb-4">
        <legend className="text-lg font-semibold" style={{ color: "var(--foreground)" }}>
          Basic Information
        </legend>
        <LanguageSwitch lang={lang} onChange={setLang} />
      </div>

      <ImageUpload
        value={value.image}
        onChange={(url) => update("image", url)}
        label="Profile Photo"
      />

      <div className="grid gap-4 sm:grid-cols-2">
        <div>
          <label className="block text-sm font-medium mb-1" style={{ color: "var(--foreground)" }}>Name</label>
          <input
            type="text"
            value={value.name}
            onChange={(e) => update("name", e.target.value)}
            className={inputClass} style={{ color: "var(--foreground)" }}
          />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1" style={{ color: "var(--foreground)" }}>
            Title ({lang === "zh" ? "中文" : "EN"})
          </label>
          <input
            type="text"
            value={getLocal(value.label, lang)}
            onChange={(e) => update("label", e.target.value)}
            className={inputClass} style={{ color: "var(--foreground)" }}
          />
        </div>
      </div>

      <div>
        <label className="block text-sm font-medium mb-1" style={{ color: "var(--foreground)" }}>
          Location ({lang === "zh" ? "中文" : "EN"})
        </label>
        <input
          type="text"
          value={getLocal(value.location, lang)}
          onChange={(e) => update("location", e.target.value)}
          className={inputClass} style={{ color: "var(--foreground)" }}
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1" style={{ color: "var(--foreground)" }}>
          Bio ({lang === "zh" ? "中文" : "EN"})
        </label>
        <textarea
          value={getLocal(value.bio, lang)}
          onChange={(e) => update("bio", e.target.value)}
          rows={4}
          className={inputClass + " resize-y"} style={{ color: "var(--foreground)" }}
        />
      </div>
    </fieldset>
  );
}
