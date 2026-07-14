import { useEffect, useState } from "react";
import type { Job, JobStatus } from "../../types/job";
import { jobsApi } from "../../api/jobs";
import { useJobSocket } from "../../hooks/useJobSocket";
import { JobStatusBadge } from "./JobStatusBadge";
import { Link } from "react-router-dom";

const CANCELLABLE_STATUSES: JobStatus[] = ["pending", "scheduled"];

function CancelButton({
  job,
  onCancelled,
}: {
  job: Job;
  onCancelled: (job: Job) => void;
}) {
  const [loading, setLoading] = useState(false);
  const canCancel = CANCELLABLE_STATUSES.includes(job.status);

  async function handleCancel() {
    setLoading(true);
    try {
      const updated = await jobsApi.cancel(job.id);
      onCancelled(updated);
    } catch {
      // job status likely changed server-side between render and click — WS will correct the UI
    } finally {
      setLoading(false);
    }
  }

  if (!canCancel) return <span className="text-slate-600 text-xs">—</span>;

  return (
    <button
      onClick={handleCancel}
      disabled={loading}
      className="text-xs px-2 py-1 rounded border border-red-800 text-red-400 hover:bg-red-950 disabled:opacity-40"
    >
      {loading ? "…" : "Cancel"}
    </button>
  );
}

export function JobTable() {
  const [jobs, setJobs] = useState<Job[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    jobsApi
      .getAll()
      .then(setJobs)
      .finally(() => setLoading(false));
  }, []);

  useJobSocket((update) => {
    setJobs((prev) =>
      prev.map((j) =>
        j.id === update.job_id ? { ...j, status: update.status as JobStatus } : j
      )
    );
  });

  function handleCancelled(updated: Job) {
    setJobs((prev) => prev.map((j) => (j.id === updated.id ? updated : j)));
  }

  if (loading) {
    return <p className="text-slate-500 text-sm">Loading jobs…</p>;
  }

  if (jobs.length === 0) {
    return <p className="text-slate-500 text-sm">No jobs yet. Submit one to get started.</p>;
  }

  return (
    <table className="w-full text-sm font-mono">
      <thead>
        <tr className="text-left text-xs uppercase tracking-wide text-slate-500 border-b border-slate-800">
          <th className="py-2 pr-4">ID</th>
          <th className="py-2 pr-4">Type</th>
          <th className="py-2 pr-4">Priority</th>
          <th className="py-2 pr-4">Status</th>
          <th className="py-2 pr-4">Retries</th>
          <th className="py-2 pr-4">Created</th>
          <th className="py-2 pr-4">Action</th>
        </tr>
      </thead>
      <tbody>
        {jobs.map((job) => (
          <tr key={job.id} className="border-b border-slate-900 hover:bg-slate-900/40">
            <td className="py-2 pr-4">
             <Link to={`/jobs/${job.id}`} className="text-cyan-400 hover:underline">
               #{job.id}
             </Link>
            </td>
            <td className="py-2 pr-4">{job.job_type}</td>
            <td className="py-2 pr-4">{job.priority}</td>
            <td className="py-2 pr-4">
              <JobStatusBadge status={job.status} />
            </td>
            <td className="py-2 pr-4 text-slate-400">
              {job.retry_count}/{job.max_retries}
            </td>
            <td className="py-2 pr-4 text-slate-500">
              {new Date(job.created_at).toLocaleTimeString()}
            </td>
            <td className="py-2 pr-4">
              <CancelButton job={job} onCancelled={handleCancelled} />
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}