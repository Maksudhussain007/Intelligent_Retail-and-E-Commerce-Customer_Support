export function formatDate(value?: string | null): string {
  if (!value) return "Not specified";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? "Not specified" : new Intl.DateTimeFormat("en", { dateStyle: "medium" }).format(date);
}
export function safeLabel(value?: string | null): string { return value?.trim() || "Not available"; }
