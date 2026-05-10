"use client";

import { motion } from "framer-motion";
import { FadeIn } from "./FadeIn";
import { useLanguage } from "./LanguageProvider";
import { t } from "@/lib/labels";

export function Skills({ skills }: { skills: string[] }) {
  const { locale } = useLanguage();

  return (
    <section className="section-container">
      <FadeIn>
        <h2 className="section-title">{t("skills", locale)}</h2>
        <div className="flex flex-wrap gap-3">
          {skills.map((skill, i) => (
            <motion.span
              key={skill}
              initial={{ opacity: 0, scale: 0.9 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.05, duration: 0.3 }}
              className="inline-flex items-center px-4 py-2 rounded-full text-sm font-medium border border-[var(--border)] bg-[var(--surface)]"
              style={{ color: "var(--foreground)" }}
            >
              {skill}
            </motion.span>
          ))}
        </div>
      </FadeIn>
    </section>
  );
}
