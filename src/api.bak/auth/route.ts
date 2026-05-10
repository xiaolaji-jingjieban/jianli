import { NextRequest, NextResponse } from "next/server";
import { verifyPassword, createSession, clearSession, verifySession } from "@/lib/auth";

export async function GET() {
  const isAuthenticated = await verifySession();
  return NextResponse.json({ authenticated: isAuthenticated });
}

export async function POST(request: NextRequest) {
  try {
    const { password } = await request.json();
    if (!password) {
      return NextResponse.json({ error: "Password is required" }, { status: 400 });
    }
    if (!verifyPassword(password)) {
      return NextResponse.json({ error: "Invalid password" }, { status: 401 });
    }
    await createSession();
    return NextResponse.json({ success: true });
  } catch {
    return NextResponse.json({ error: "Internal server error" }, { status: 500 });
  }
}

export async function DELETE() {
  clearSession();
  return NextResponse.json({ success: true });
}
