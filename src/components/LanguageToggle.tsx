"use client";

import { useLanguage } from "./LanguageProvider";

export function LanguageToggle() {
  const { locale, setLocale } = useLanguage();

  return (
    <button
      onClick={() => setLocale(locale === "zh" ? "en" : "zh")}
      className="flex items-center gap-1 px-2.5 py-1.5 rounded-lg text-xs font-medium border border-[var(--border)] hover:bg-[var(--surface)] transition-colors"
      style={{ color: "var(--foreground)" }}
      aria-label="Toggle language"
    >
      <span className={locale === "zh" ? "opacity-100" : "opacity-40"}>中文</span>
      <span className="opacity-40">/</span>
      <span className={locale === "en" ? "opacity-100" : "opacity-40"}>EN</span>
    </button>
  );
}
