import { NextRequest, NextResponse } from "next/server";
import { verifySession } from "@/lib/auth";
import { readResume, writeResume } from "@/lib/storage";

export async function GET() {
  try {
    const data = await readResume();
    return NextResponse.json(data);
  } catch {
    return NextResponse.json({ error: "Failed to read resume data" }, { status: 500 });
  }
}

export async function PUT(request: NextRequest) {
  const isAdmin = await verifySession();
  if (!isAdmin) {
    return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
  }
  try {
    const body = await request.json();
    if (!body || typeof body !== "object") {
      return NextResponse.json({ error: "Invalid request body" }, { status: 400 });
    }
    await writeResume(body);
    return NextResponse.json({ success: true });
  } catch (error) {
    console.error("Failed to save resume:", error);
    return NextResponse.json({ error: "Failed to save resume data" }, { status: 500 });
  }
}
