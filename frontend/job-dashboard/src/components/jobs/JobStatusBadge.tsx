import type { JobStatus } from "../../types/job";

const STATUS_STYLES: Record<JobStatus, string> = {
  pending: "bg-slate-800 text-slate-300 border-slate-600",
  scheduled: "bg-indigo-950 text-indigo-300 border-indigo-700",
  running: "bg-cyan-950 text-cyan-300 border-cyan-600 animate-pulse",
  completed: "bg-emerald-950 text-emerald-300 border-emerald-600",
  failed: "bg-red-950 text-red-300 border-red-600",
  cancelled: "bg-slate-900 text-slate-500 border-slate-700",
};

export function JobStatusBadge({ status }: { status: JobStatus }) {
  return (
    <span
      className={`inline-block px-2 py-0.5 rounded text-xs font-mono uppercase border ${STATUS_STYLES[status]}`}
    >
      {status}
    </span>
  );
}

