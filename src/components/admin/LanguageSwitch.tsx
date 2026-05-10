"use client";

interface LanguageSwitchProps {
  lang: "zh" | "en";
  onChange: (lang: "zh" | "en") => void;
}

export function LanguageSwitch({ lang, onChange }: LanguageSwitchProps) {
  return (
    <div className="flex gap-1 text-xs">
      <button
        type="button"
        onClick={() => onChange("zh")}
        className={`px-2.5 py-1 rounded transition-colors ${
          lang === "zh"
            ? "bg-[var(--accent)] text-white"
            : "border border-[var(--border)] hover:bg-[var(--surface)]"
        }`}
        style={lang !== "zh" ? { color: "var(--foreground)" } : undefined}
      >
        中文
      </button>
      <button
        type="button"
        onClick={() => onChange("en")}
        className={`px-2.5 py-1 rounded transition-colors ${
          lang === "en"
            ? "bg-[var(--accent)] text-white"
            : "border border-[var(--border)] hover:bg-[var(--surface)]"
        }`}
        style={lang !== "en" ? { color: "var(--foreground)" } : undefined}
      >
        EN
      </button>
    </div>
  );
}
