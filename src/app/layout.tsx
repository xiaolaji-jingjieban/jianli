import type { Metadata } from "next";
import { ThemeProvider } from "@/components/ThemeProvider";
import { ThemeToggle } from "@/components/ThemeToggle";
import { LanguageProvider } from "@/components/LanguageProvider";
import { LanguageToggle } from "@/components/LanguageToggle";
import "./globals.css";

export const metadata: Metadata = {
  title: "Alex Chen — Portfolio",
  description: "Product Designer & Frontend Developer",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className="antialiased">
        <ThemeProvider>
          <LanguageProvider>
            <nav className="fixed top-0 z-50 w-full border-b border-[var(--border)] bg-[var(--background)]/80 backdrop-blur-md">
              <div className="mx-auto max-w-4xl flex items-center justify-between px-6 py-4">
                <span className="text-sm font-medium tracking-tight">AC</span>
                <div className="flex items-center gap-2">
                  <LanguageToggle />
                  <ThemeToggle />
                </div>
              </div>
            </nav>
            <main>{children}</main>
            <footer className="border-t border-[var(--border)] py-8 text-center">
              <p className="text-xs" style={{ color: "var(--muted)" }}>
                &copy; {new Date().getFullYear()} Alex Chen. All rights reserved.
              </p>
            </footer>
          </LanguageProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
