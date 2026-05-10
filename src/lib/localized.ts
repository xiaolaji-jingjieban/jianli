export type Locale = "zh" | "en";

export type LocalizedString = {
  zh: string;
  en: string;
};

export function resolveLocalized(value: LocalizedString | string, locale: Locale): string {
  if (typeof value === "string") return value;
  return value[locale] || value.en || value.zh || "";
}
