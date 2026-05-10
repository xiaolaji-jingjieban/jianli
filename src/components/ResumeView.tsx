"use client";

import { Header } from "./Header";
import { Skills } from "./Skills";
import { Experience } from "./Experience";
import { Education } from "./Education";
import { Projects } from "./Projects";
import { Contact } from "./Contact";
import type { ResumeData } from "@/lib/storage";

export function ResumeView({ resume }: { resume: ResumeData }) {
  return (
    <>
      <Header basics={resume.basics} />
      <Skills skills={resume.skills} />
      <Experience items={resume.experience} />
      <Education items={resume.education} />
      <Projects items={resume.projects} />
      <Contact contact={resume.contact} />
    </>
  );
}
