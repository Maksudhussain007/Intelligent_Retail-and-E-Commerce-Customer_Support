export function IngestionProgress({ status }: { status: string }) {
  return <span className="text-xs font-medium px-2 py-1 rounded bg-blue-50 text-blue-700">{status}</span>;
}