import { readResume } from "@/lib/storage";
import { ResumeView } from "@/components/ResumeView";

export default async function HomePage() {
  const resume = await readResume();
  return <ResumeView resume={resume} />;
}
