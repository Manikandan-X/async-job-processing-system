import type { QueueStats as QueueStatsType } from "../../types/dashboard";

interface Lane {
  label: string;
  total: number;
  pending: number;
  running: number;
  color: string;
}

export function QueueStats({ stats }: { stats: QueueStatsType }) {
  const lanes: Lane[] = [
    {
      label: "High",
      total: stats.high_priority_total,
      pending: stats.high_priority_pending,
      running: stats.high_priority_running,
      color: "bg-amber-500",
    },
    {
      label: "Medium",
      total: stats.medium_priority_total,
      pending: stats.medium_priority_pending,
      running: stats.medium_priority_running,
      color: "bg-blue-500",
    },
    {
      label: "Low",
      total: stats.low_priority_total,
      pending: stats.low_priority_pending,
      running: stats.low_priority_running,
      color: "bg-slate-500",
    },
  ];

  const maxTotal = Math.max(...lanes.map((l) => l.total), 1);

  return (
    <div className="bg-[#141B24] border border-slate-800 rounded p-4 space-y-4">
      <p className="text-xs uppercase tracking-wide text-slate-500">
        Queue statistics
      </p>
      {lanes.map((lane) => (
        <div key={lane.label}>
          <div className="flex justify-between text-sm font-mono mb-1">
            <span className="text-slate-300">{lane.label}</span>
            <span className="text-slate-500">
              {lane.total} total · {lane.pending} pending · {lane.running} running
            </span>
          </div>
          <div className="w-full h-2 bg-slate-900 rounded overflow-hidden">
            <div
              className={`h-full ${lane.color} transition-all duration-500`}
              style={{ width: `${(lane.total / maxTotal) * 100}%` }}
            />
          </div>
        </div>
      ))}
    </div>
  );
}