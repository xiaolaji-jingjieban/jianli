export type LabelKey =
  | "skills"
  | "experience"
  | "education"
  | "projects"
  | "contact"
  | "present"
  | "visitProject"
  | "videoAvailable"
  | "email"
  | "github"
  | "linkedin"
  | "twitter"
  | "dribbble"
  | "website";

type Locale = "zh" | "en";

const labels: Record<Locale, Record<LabelKey, string>> = {
  en: {
    skills: "Skills & Expertise",
    experience: "Experience",
    education: "Education",
    projects: "Selected Projects",
    contact: "Get in Touch",
    present: "Present",
    visitProject: "Visit Project",
    videoAvailable: "Video available",
    email: "Email",
    github: "GitHub",
    linkedin: "LinkedIn",
    twitter: "Twitter",
    dribbble: "Dribbble",
    website: "Website",
  },
  zh: {
    skills: "技能与专长",
    experience: "工作经历",
    education: "教育背景",
    projects: "精选项目",
    contact: "联系我",
    present: "至今",
    visitProject: "访问项目",
    videoAvailable: "视频",
    email: "邮箱",
    github: "GitHub",
    linkedin: "LinkedIn",
    twitter: "Twitter",
    dribbble: "Dribbble",
    website: "网站",
  },
};

const monthLabels: Record<Locale, string[]> = {
  en: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
  zh: ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"],
};

export function t(key: LabelKey, locale: Locale): string {
  return labels[locale]?.[key] || labels.en[key];
}

export function getMonths(locale: Locale): string[] {
  return monthLabels[locale] || monthLabels.en;
}
