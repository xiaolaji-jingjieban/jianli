"use client";

import { FadeIn } from "./FadeIn";
import { useLanguage } from "./LanguageProvider";
import { t, type LabelKey } from "@/lib/labels";

interface ContactData {
  email: string;
  github: string;
  linkedin: string;
  twitter: string;
  dribbble: string;
  website: string;
}

export function Contact({ contact }: { contact: ContactData }) {
  const { locale } = useLanguage();

  const links = Object.entries(contact)
    .filter(([, v]) => v)
    .map(([key, value]) => ({
      label: t(key as LabelKey, locale),
      url: key === "email" ? `mailto:${value}` : value,
    }));

  const emailLabel = t("email", locale);

  return (
    <section className="section-container">
      <FadeIn>
        <h2 className="section-title">{t("contact", locale)}</h2>
        <div className="flex flex-wrap gap-4">
          {links.map((link) => (
            <a
              key={link.label}
              href={link.url}
              target={link.label === emailLabel ? undefined : "_blank"}
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 px-5 py-2.5 rounded-full border border-[var(--border)] text-sm font-medium transition-all hover:border-[var(--accent)] hover:text-[var(--accent)]"
              style={{ color: "var(--foreground)" }}
            >
              {link.label}
            </a>
          ))}
        </div>
      </FadeIn>
    </section>
  );
}
