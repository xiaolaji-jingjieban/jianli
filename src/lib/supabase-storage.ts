import { createClient } from "@supabase/supabase-js";
import type { ResumeData } from "./resume";

const SUPABASE_URL = process.env.NEXT_PUBLIC_SUPABASE_URL || process.env.SUPABASE_URL || "";
const SUPABASE_KEY = process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_ANON_KEY || "";

export async function getResumeDataFromSupabase(): Promise<ResumeData> {
  const supabase = createClient(SUPABASE_URL, SUPABASE_KEY);
  const { data, error } = await supabase.from("resume").select("data").single();
  if (error) throw new Error(`Supabase read error: ${error.message}`);
  return data?.data as ResumeData;
}

export async function saveResumeDataToSupabase(data: ResumeData): Promise<void> {
  const supabase = createClient(SUPABASE_URL, SUPABASE_KEY);
  const { error } = await supabase.from("resume").upsert(
    { id: 1, data },
    { onConflict: "id" }
  );
  if (error) throw new Error(`Supabase write error: ${error.message}`);
}
