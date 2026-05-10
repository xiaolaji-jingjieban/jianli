import {
  getResumeData,
  saveResumeData,
  getResumeDataFromSupabase,
  saveResumeDataToSupabase,
  type ResumeData,
} from "./resume";

export type { ResumeData } from "./resume";

export async function readResume(): Promise<ResumeData> {
  if (process.env.STORAGE_BACKEND === "supabase") {
    return getResumeDataFromSupabase();
  }
  return getResumeData();
}

export async function writeResume(data: ResumeData): Promise<void> {
  if (process.env.STORAGE_BACKEND === "supabase") {
    return saveResumeDataToSupabase(data);
  }
  return saveResumeData(data);
}

export async function uploadImage(
  buffer: Buffer,
  mimeType: string
): Promise<{ url: string; fileName: string; size: number }> {
  if (process.env.IMAGE_BACKEND === "cloudinary") {
    const { uploadToCloudinary } = await import("./upload");
    return uploadToCloudinary(buffer, mimeType);
  }
  const { saveFile } = await import("./upload");
  return saveFile(buffer, mimeType);
}
