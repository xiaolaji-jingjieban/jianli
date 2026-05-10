"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { FadeIn } from "./FadeIn";
import ReactMarkdown from "react-markdown";
import { useLanguage } from "./LanguageProvider";
import { resolveLocalized, type LocalizedString } from "@/lib/localized";
import { t } from "@/lib/labels";

interface Project {
  id: string;
  title: LocalizedString | string;
  summary: LocalizedString | string;
  description: LocalizedString | string;
  image: string;
  videoUrl: string;
  projectUrl: string;
  tags: string[];
}

export function Projects({ items }: { items: Project[] }) {
  const [expandedId, setExpandedId] = useState<string | null>(null);
  const { locale } = useLanguage();

  return (
    <section className="section-container">
      <FadeIn>
        <h2 className="section-title">{t("projects", locale)}</h2>
        <div className="grid gap-8 sm:grid-cols-2">
          {items.map((project, i) => {
            const isExpanded = expandedId === project.id;
            const isVideo = project.videoUrl && project.videoUrl.includes("youtube.com/embed");
            const titleStr = resolveLocalized(project.title, locale);

            return (
              <FadeIn key={project.id} delay={i * 0.1}>
                <motion.article
                  layout
                  className="group rounded-2xl border border-[var(--border)] bg-[var(--card)] overflow-hidden hover:shadow-lg transition-shadow cursor-pointer"
                  onClick={() => setExpandedId(isExpanded ? null : project.id)}
                >
                  {/* Cover / Video */}
                  <div className="relative aspect-video bg-[var(--surface)] overflow-hidden">
                    {isVideo && isExpanded ? (
                      <iframe
                        src={project.videoUrl}
                        className="w-full h-full"
                        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                        allowFullScreen
                        title={titleStr}
                      />
                    ) : project.image ? (
                      <img
                        src={project.image}
                        alt={titleStr}
                        className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
                      />
                    ) : (
                      <div className="w-full h-full flex items-center justify-center text-4xl font-bold" style={{ color: "var(--muted)" }}>
                        {titleStr.charAt(0)}
                      </div>
                    )}
                  </div>

                  <div className="p-5">
                    <h3 className="text-lg font-semibold" style={{ color: "var(--foreground)" }}>
                      {titleStr}
                    </h3>
                    <p className="mt-1 text-sm leading-relaxed" style={{ color: "var(--muted)" }}>
                      {resolveLocalized(project.summary, locale)}
                    </p>

                    <AnimatePresence>
                      {isExpanded && (
                        <motion.div
                          initial={{ height: 0, opacity: 0 }}
                          animate={{ height: "auto", opacity: 1 }}
                          exit={{ height: 0, opacity: 0 }}
                          transition={{ duration: 0.3 }}
                          className="overflow-hidden"
                        >
                          <div className="mt-4 pt-4 border-t border-[var(--border)] prose-custom text-sm">
                            <ReactMarkdown>{resolveLocalized(project.description, locale)}</ReactMarkdown>
                          </div>

                          {(project.projectUrl || project.videoUrl) && (
                            <div className="mt-4 flex flex-wrap gap-3">
                              {project.projectUrl && (
                                <a
                                  href={project.projectUrl}
                                  target="_blank"
                                  rel="noopener noreferrer"
                                  className="inline-flex items-center gap-1.5 text-sm font-medium px-3 py-1.5 rounded-full border border-[var(--accent)]"
                                  style={{ color: "var(--accent)" }}
                                  onClick={(e) => e.stopPropagation()}
                                >
                                  {t("visitProject", locale)} &rarr;
                                </a>
                              )}
                              {project.videoUrl && !isVideo && (
                                <span className="text-sm inline-flex items-center gap-1" style={{ color: "var(--muted)" }}>
                                  &#9654; {t("videoAvailable", locale)}
                                </span>
                              )}
                            </div>
                          )}
                        </motion.div>
                      )}
                    </AnimatePresence>

                    <div className="mt-3 flex flex-wrap gap-2">
                      {project.tags.map((tag) => (
                        <span
                          key={tag}
                          className="text-xs px-2 py-0.5 rounded-full bg-[var(--accent-light)]"
                          style={{ color: "var(--accent)" }}
                        >
                          {tag}
                        </span>
                      ))}
                    </div>
                  </div>
                </motion.article>
              </FadeIn>
            );
          })}
        </div>
      </FadeIn>
    </section>
  );
}
