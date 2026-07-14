import { useEffect, useState } from "react";
import { dashboardApi } from "../api/dashboard";
import type { DeadLetterJob } from "../types/job";

export function DeadLetterQueue() {
  const [jobs, setJobs] = useState<DeadLetterJob[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    dashboardApi
      .getDeadLetterJobs()
      .then(setJobs)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <p className="text-slate-500 text-sm">Loading…</p>;
  }

  return (
    <div>
      <h1 className="text-lg font-semibold text-slate-200 mb-4">Dead Letter Queue</h1>

      {jobs.length === 0 ? (
        <p className="text-slate-500 text-sm">No permanently failed jobs.</p>
      ) : (
        <div className="space-y-2">
          {jobs.map((job) => (
            <div
              key={job.id}
              className="bg-[#141B24] border border-red-900/40 rounded px-4 py-3 text-sm font-mono"
            >
              <div className="flex justify-between text-slate-400 mb-1">
                <span>
                  Job #{job.original_job_id} · {job.job_type} · {job.priority}
                </span>
                <span>{new Date(job.failed_at).toLocaleString()}</span>
              </div>
              <p className="text-red-400">{job.failure_reason}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}