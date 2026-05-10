import { v4 as uuidv4 } from "uuid";
import path from "path";
import fs from "fs";

const UPLOAD_DIR = path.join(process.cwd(), "public", "uploads");
const MAX_FILE_SIZE = 10 * 1024 * 1024; // 10MB
const ALLOWED_IMAGE_TYPES = [
  "image/jpeg",
  "image/png",
  "image/webp",
  "image/gif",
  "image/svg+xml",
];
const ALLOWED_VIDEO_TYPES = ["video/mp4", "video/webm"];

export interface UploadResult {
  url: string;
  fileName: string;
  size: number;
}

function ensureUploadDir(): void {
  if (!fs.existsSync(UPLOAD_DIR)) {
    fs.mkdirSync(UPLOAD_DIR, { recursive: true });
  }
}

function getExtension(mimeType: string): string {
  const map: Record<string, string> = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
    "image/gif": ".gif",
    "image/svg+xml": ".svg",
    "video/mp4": ".mp4",
    "video/webm": ".webm",
  };
  return map[mimeType] || ".bin";
}

export function isAllowedFileType(mimeType: string): boolean {
  return [...ALLOWED_IMAGE_TYPES, ...ALLOWED_VIDEO_TYPES].includes(mimeType);
}

export function validateFile(file: File): { valid: boolean; error?: string } {
  if (file.size > MAX_FILE_SIZE) {
    return { valid: false, error: "File size exceeds 10MB limit" };
  }
  if (!isAllowedFileType(file.type)) {
    return {
      valid: false,
      error: "File type not allowed. Use JPEG, PNG, WebP, GIF, SVG, MP4, or WebM.",
    };
  }
  return { valid: true };
}

async function compressImage(
  buffer: Buffer,
  mimeType: string
): Promise<Buffer> {
  try {
    const sharp = (await import("sharp")).default;
    if (mimeType === "image/svg+xml" || mimeType === "image/gif") {
      return buffer;
    }
    return await sharp(buffer)
      .resize(1200, 1200, { fit: "inside", withoutEnlargement: true })
      .jpeg({ quality: 80 })
      .toBuffer();
  } catch {
    // If sharp is not available, return original
    return buffer;
  }
}

export async function saveFile(
  buffer: Buffer,
  mimeType: string
): Promise<UploadResult> {
  ensureUploadDir();

  const ext = getExtension(mimeType);
  const fileName = `${uuidv4()}${ext}`;
  const filePath = path.join(UPLOAD_DIR, fileName);

  const isImage = mimeType.startsWith("image/");
  let finalBuffer = buffer;

  if (isImage) {
    finalBuffer = await compressImage(buffer, mimeType);
  }

  fs.writeFileSync(filePath, finalBuffer);

  return {
    url: `/uploads/${fileName}`,
    fileName,
    size: finalBuffer.length,
  };
}

export async function uploadToCloudinary(
  buffer: Buffer,
  mimeType: string
): Promise<UploadResult> {
  const cloudName = process.env.CLOUDINARY_CLOUD_NAME;
  const apiKey = process.env.CLOUDINARY_API_KEY;
  const apiSecret = process.env.CLOUDINARY_API_SECRET;

  if (!cloudName || !apiKey || !apiSecret) {
    throw new Error("Cloudinary credentials not configured");
  }

  const base64 = buffer.toString("base64");
  const dataUri = `data:${mimeType};base64,${base64}`;

  const formData = new FormData();
  formData.append("file", dataUri);
  formData.append("upload_preset", "portfolio_uploads");

  const timestamp = Math.round(Date.now() / 1000).toString();
  const signature = await generateCloudinarySignature(timestamp, apiSecret);

  formData.append("timestamp", timestamp);
  formData.append("api_key", apiKey);
  formData.append("signature", signature);

  const response = await fetch(
    `https://api.cloudinary.com/v1_1/${cloudName}/auto/upload`,
    { method: "POST", body: formData }
  );

  if (!response.ok) {
    throw new Error(`Cloudinary upload failed: ${response.statusText}`);
  }

  const result = await response.json();
  return {
    url: result.secure_url,
    fileName: result.public_id,
    size: result.bytes,
  };
}

async function generateCloudinarySignature(
  timestamp: string,
  apiSecret: string
): Promise<string> {
  const { createHash } = await import("crypto");
  const params = `timestamp=${timestamp}&upload_preset=portfolio_uploads${apiSecret}`;
  return createHash("sha1").update(params).digest("hex");
}
