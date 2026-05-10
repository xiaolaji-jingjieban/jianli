"use client";

import { FadeIn } from "./FadeIn";
import { useLanguage } from "./LanguageProvider";
import { resolveLocalized, type LocalizedString } from "@/lib/localized";
import { t, getMonths } from "@/lib/labels";

interface ExperienceEntry {
  id: string;
  company: string;
  position: LocalizedString | string;
  startDate: string;
  endDate: string;
  current: boolean;
  description: LocalizedString | string;
}

export function Experience({ items }: { items: ExperienceEntry[] }) {
  const { locale } = useLanguage();
  const months = getMonths(locale);

  function formatDate(dateStr: string): string {
    if (!dateStr) return t("present", locale);
    const [y, m] = dateStr.split("-");
    return `${months[parseInt(m) - 1]} ${y}`;
  }

  return (
    <section className="section-container">
      <FadeIn>
        <h2 className="section-title">{t("experience", locale)}</h2>
        <div className="space-y-12">
          {items.map((exp, i) => (
            <FadeIn key={exp.id} delay={i * 0.1}>
              <div className="group relative border-l-2 border-[var(--border)] pl-6 pb-2">
                <div className="absolute -left-[5px] top-0 w-2 h-2 rounded-full bg-[var(--accent)]" />
                <div className="flex flex-col sm:flex-row sm:items-baseline sm:justify-between gap-1 mb-2">
                  <h3 className="text-lg font-semibold" style={{ color: "var(--foreground)" }}>
                    {resolveLocalized(exp.position, locale)}
                  </h3>
                  <span className="text-sm shrink-0" style={{ color: "var(--muted)" }}>
                    {formatDate(exp.startDate)} &mdash; {exp.current ? t("present", locale) : formatDate(exp.endDate)}
                  </span>
                </div>
                <p className="text-base font-medium" style={{ color: "var(--accent)" }}>
                  {exp.company}
                </p>
                <p className="mt-2 text-sm leading-relaxed" style={{ color: "var(--muted)" }}>
                  {resolveLocalized(exp.description, locale)}
                </p>
              </div>
            </FadeIn>
          ))}
        </div>
      </FadeIn>
    </section>
  );
}
