"use client";

import { FadeIn } from "./FadeIn";
import { useLanguage } from "./LanguageProvider";
import { resolveLocalized, type LocalizedString } from "@/lib/localized";
import { t, getMonths } from "@/lib/labels";

interface EducationEntry {
  id: string;
  school: string;
  degree: LocalizedString | string;
  startDate: string;
  endDate: string;
  description: LocalizedString | string;
}

export function Education({ items }: { items: EducationEntry[] }) {
  const { locale } = useLanguage();
  const months = getMonths(locale);

  function formatDate(dateStr: string): string {
    if (!dateStr) return "";
    const [y, m] = dateStr.split("-");
    return `${months[parseInt(m) - 1]} ${y}`;
  }

  if (!items.length) return null;

  return (
    <section className="section-container !pt-0">
      <FadeIn>
        <h2 className="section-title">{t("education", locale)}</h2>
        <div className="space-y-8">
          {items.map((edu) => (
            <div key={edu.id} className="border-l-2 border-[var(--border)] pl-6">
              <div className="flex flex-col sm:flex-row sm:items-baseline sm:justify-between gap-1 mb-1">
                <h3 className="text-lg font-semibold" style={{ color: "var(--foreground)" }}>
                  {edu.school}
                </h3>
                <span className="text-sm shrink-0" style={{ color: "var(--muted)" }}>
                  {formatDate(edu.startDate)} &mdash; {formatDate(edu.endDate)}
                </span>
              </div>
              <p className="text-base" style={{ color: "var(--accent)" }}>
                {resolveLocalized(edu.degree, locale)}
              </p>
              {edu.description ? (
                <p className="mt-2 text-sm leading-relaxed" style={{ color: "var(--muted)" }}>
                  {resolveLocalized(edu.description, locale)}
                </p>
              ) : null}
            </div>
          ))}
        </div>
      </FadeIn>
    </section>
  );
}
