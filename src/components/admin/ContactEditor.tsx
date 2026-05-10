"use client";

interface ContactData {
  email: string;
  github: string;
  linkedin: string;
  twitter: string;
  dribbble: string;
  website: string;
}

interface ContactEditorProps {
  value: ContactData;
  onChange: (value: ContactData) => void;
}

const fields: { key: keyof ContactData; label: string; placeholder: string }[] = [
  { key: "email", label: "Email", placeholder: "you@example.com" },
  { key: "github", label: "GitHub", placeholder: "https://github.com/yourname" },
  { key: "linkedin", label: "LinkedIn", placeholder: "https://linkedin.com/in/yourname" },
  { key: "twitter", label: "Twitter", placeholder: "https://twitter.com/yourname" },
  { key: "dribbble", label: "Dribbble", placeholder: "https://dribbble.com/yourname" },
  { key: "website", label: "Website", placeholder: "https://example.com" },
];

export function ContactEditor({ value, onChange }: ContactEditorProps) {
  const update = (field: keyof ContactData, val: string) => {
    onChange({ ...value, [field]: val });
  };

  return (
    <fieldset className="space-y-3">
      <legend className="text-lg font-semibold mb-4" style={{ color: "var(--foreground)" }}>
        Contact & Social Links
      </legend>

      <div className="grid gap-3 sm:grid-cols-2">
        {fields.map(({ key, label, placeholder }) => (
          <div key={key}>
            <label className="block text-sm font-medium mb-1" style={{ color: "var(--foreground)" }}>{label}</label>
            <input
              type={key === "email" ? "email" : "url"}
              value={value[key] || ""}
              onChange={(e) => update(key, e.target.value)}
              placeholder={placeholder}
              className="w-full p-2.5 rounded-lg border border-[var(--border)] bg-[var(--surface)] text-sm focus:outline-none focus:ring-2 focus:ring-[var(--accent)]"
              style={{ color: "var(--foreground)" }}
            />
          </div>
        ))}
      </div>
    </fieldset>
  );
}
