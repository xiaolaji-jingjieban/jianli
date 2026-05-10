import fs from "fs";
import path from "path";

const DATA_PATH = path.join(process.cwd(), "data", "resume.json");

export interface ResumeData {
  basics: {
    name: string;
    label: string;
    image: string;
    bio: string;
    location: string;
  };
  skills: string[];
  experience: {
    id: string;
    company: string;
    position: string;
    startDate: string;
    endDate: string;
    current: boolean;
    description: string;
  }[];
  education: {
    id: string;
    school: string;
    degree: string;
    startDate: string;
    endDate: string;
    description: string;
  }[];
  projects: {
    id: string;
    title: string;
    summary: string;
    description: string;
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

// For Supabase storage adapter
export async function getResumeDataFromSupabase(): Promise<ResumeData> {
  const { createClient } = await import("@supabase/supabase-js");
  const supabase = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.SUPABASE_SERVICE_KEY!
  );
  const { data, error } = await supabase
    .from("resume")
    .select("data")
    .single();
  if (error) throw error;
  return data.data as ResumeData;
}

export async function saveResumeDataToSupabase(data: ResumeData): Promise<void> {
  const { createClient } = await import("@supabase/supabase-js");
  const supabase = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.SUPABASE_SERVICE_KEY!
  );
  const { error } = await supabase
    .from("resume")
    .upsert({ id: 1, data });
  if (error) throw error;
}
