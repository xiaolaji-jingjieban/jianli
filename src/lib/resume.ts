import fs from "fs";
import path from "path";
import type { LocalizedString } from "./localized";

export type { Locale, LocalizedString } from "./localized";
export { resolveLocalized } from "./localized";

const DATA_PATH = path.join(process.cwd(), "data", "resume.json");

export interface ResumeData {
  basics: {
    name: string;
    label: LocalizedString;
    image: string;
    bio: LocalizedString;
    location: LocalizedString;
  };
  skills: string[];
  experience: {
    id: string;
    company: string;
    position: LocalizedString;
    startDate: string;
    endDate: string;
    current: boolean;
    description: LocalizedString;
  }[];
  education: {
    id: string;
    school: string;
    degree: LocalizedString;
    startDate: string;
    endDate: string;
    description: LocalizedString;
  }[];
  projects: {
    id: string;
    title: LocalizedString;
    summary: LocalizedString;
    description: LocalizedString;
    image: string;
    videoUrl: string;
    projectUrl: string;
    tags: string[];
  }[];
  contact: {
    email: string;
    github: string;
    linkedin: string;
    twitter: string;
    dribbble: string;
    website: string;
  };
}

export function getResumeData(): ResumeData {
  const raw = fs.readFileSync(DATA_PATH, "utf-8");
  return JSON.parse(raw) as ResumeData;
}

export function saveResumeData(data: ResumeData): void {
  const dir = path.dirname(DATA_PATH);
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true });
  }
  fs.writeFileSync(DATA_PATH, JSON.stringify(data, null, 2), "utf-8");
}

export function getResumePath(): string {
  return DATA_PATH;
}
