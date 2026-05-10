"use client";

import { motion } from "framer-motion";
import { FadeIn } from "./FadeIn";
import { useLanguage } from "./LanguageProvider";
import { resolveLocalized, type LocalizedString } from "@/lib/localized";

interface HeaderProps {
  basics: {
    name: string;
    label: LocalizedString | string;
    image: string;
    bio: LocalizedString | string;
    location: LocalizedString | string;
  };
}

export function Header({ basics }: HeaderProps) {
  const { locale } = useLanguage();

  return (
    <header className="section-container pt-32 pb-20 flex flex-col items-center text-center">
      <FadeIn>
        {basics.image && (
          <motion.div
            initial={{ scale: 0.8, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            transition={{ duration: 0.5, ease: "easeOut" }}
            className="mb-8"
          >
            <div className="w-28 h-28 rounded-full overflow-hidden ring-2 ring-[var(--border)] shadow-lg">
              <img
                src={basics.image}
                alt={basics.name}
                className="w-full h-full object-cover"
              />
            </div>
          </motion.div>
        )}

        <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold tracking-tight text-balance">
          {basics.name}
        </h1>

        <p
          className="mt-4 text-lg sm:text-xl font-medium"
          style={{ color: "var(--muted)" }}
        >
          {resolveLocalized(basics.label, locale)}
        </p>

        <p className="mt-2 text-sm" style={{ color: "var(--muted)" }}>
          {resolveLocalized(basics.location, locale)}
        </p>

        <p className="mt-8 max-w-2xl text-base leading-relaxed text-balance" style={{ color: "var(--muted)" }}>
          {resolveLocalized(basics.bio, locale)}
        </p>
      </FadeIn>
    </header>
  );
}
