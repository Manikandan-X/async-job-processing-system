import type { DashboardSummary } from "../../types/dashboard";

function formatSeconds(seconds: number): string {
  if (seconds < 60) return `${seconds.toFixed(1)}s`;
  const minutes = Math.floor(seconds / 60);
  const rest = Math.round(seconds % 60);
  return `${minutes}m ${rest}s`;
}

export function SummaryCards({ summary }: { summary: DashboardSummary }) {
  const cards = [
    { label: "Total jobs", value: summary.total_jobs, accent: "text-slate-200" },
    { label: "Running", value: summary.running_jobs, accent: "text-cyan-300" },
    { label: "Completed", value: summary.completed_jobs, accent: "text-emerald-300" },
    { label: "Failed", value: summary.failed_jobs, accent: "text-red-400" },
    { label: "Pending", value: summary.pending_jobs, accent: "text-slate-400" },
    {
      label: "Avg. processing time",
      value: formatSeconds(summary.average_processing_time_seconds),
      accent: "text-amber-300",
    },
  ];

  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-3">
      {cards.map((card) => (
        <div
          key={card.label}
          className="bg-[#141B24] border border-slate-800 rounded px-4 py-3"
        >
          <p className="text-xs uppercase tracking-wide text-slate-500 mb-1">
            {card.label}
          </p>
          <p className={`text-2xl font-mono font-semibold ${card.accent}`}>
            {card.value}
          </p>
        </div>
      ))}
    </div>
  );
}