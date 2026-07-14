import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import { jobsApi } from "../api/jobs";
import type { Job, RetryLog } from "../types/job";
import { JobStatusBadge } from "../components/jobs/JobStatusBadge";

function DataBlock({ title, data }: { title: string; data: unknown }) {
  if (data === null || data === undefined) return null;
  return (
    <div>
      <p className="text-xs uppercase tracking-wide text-slate-500 mb-1">{title}</p>
      <pre className="bg-[#0B0F14] border border-slate-800 rounded p-3 text-xs text-slate-300 overflow-x-auto">
        {JSON.stringify(data, null, 2)}
      </pre>
    </div>
  );
}

export function JobDetailPage() {
  const { id } = useParams<{ id: string }>();
  const jobId = Number(id);

  const [job, setJob] = useState<Job | null>(null);
  const [retryLogs, setRetryLogs] = useState<RetryLog[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  useEffect(() => {
    if (!jobId) return;

    setLoading(true);
    setError(false);

    Promise.all([jobsApi.getById(jobId), jobsApi.getRetryLogs(jobId)])
      .then(([jobData, logsData]) => {
        setJob(jobData);
        setRetryLogs(logsData);
      })
      .catch(() => setError(true))
      .finally(() => setLoading(false));
  }, [jobId]);

  if (loading) {
    return <p className="text-slate-500 text-sm">Loading job…</p>;
  }

  if (error || !job) {
    return (
      <div>
        <p className="text-red-400 text-sm mb-4">Job not found.</p>
        <Link to="/jobs" className="text-cyan-400 text-sm hover:underline">
          ← Back to jobs
        </Link>
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-3xl">
      <div>
        <Link to="/jobs" className="text-cyan-400 text-xs hover:underline">
          ← Back to jobs
        </Link>
      </div>

      <div className="flex items-center justify-between">
        <h1 className="text-lg font-semibold text-slate-200 font-mono">
          Job #{job.id}
        </h1>
        <JobStatusBadge status={job.status} />
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm font-mono bg-[#141B24] border border-slate-800 rounded p-4">
        <div>
          <p className="text-xs uppercase tracking-wide text-slate-500">Type</p>
          <p className="text-slate-200">{job.job_type}</p>
        </div>
        <div>
          <p className="text-xs uppercase tracking-wide text-slate-500">Priority</p>
          <p className="text-slate-200">{job.priority}</p>
        </div>
        <div>
          <p className="text-xs uppercase tracking-wide text-slate-500">Retries</p>
          <p className="text-slate-200">
            {job.retry_count}/{job.max_retries}
          </p>
        </div>
        <div>
          <p className="text-xs uppercase tracking-wide text-slate-500">Created</p>
          <p className="text-slate-200">{new Date(job.created_at).toLocaleString()}</p>
        </div>
        {job.scheduled_for && (
          <div>
            <p className="text-xs uppercase tracking-wide text-slate-500">Scheduled for</p>
            <p className="text-slate-200">{new Date(job.scheduled_for).toLocaleString()}</p>
          </div>
        )}
        {job.started_at && (
          <div>
            <p className="text-xs uppercase tracking-wide text-slate-500">Started</p>
            <p className="text-slate-200">{new Date(job.started_at).toLocaleString()}</p>
          </div>
        )}
        {job.completed_at && (
          <div>
            <p className="text-xs uppercase tracking-wide text-slate-500">Completed</p>
            <p className="text-slate-200">{new Date(job.completed_at).toLocaleString()}</p>
          </div>
        )}
      </div>

      <DataBlock title="Payload" data={job.payload} />
      <DataBlock title="Result" data={job.result} />

      {job.error_message && (
        <div>
          <p className="text-xs uppercase tracking-wide text-slate-500 mb-1">
            Error message
          </p>
          <p className="bg-red-950/30 border border-red-900 rounded p-3 text-xs text-red-400">
            {job.error_message}
          </p>
        </div>
      )}

      <div>
        <p className="text-xs uppercase tracking-wide text-slate-500 mb-2">
          Retry logs {retryLogs.length > 0 && `(${retryLogs.length})`}
        </p>
        {retryLogs.length === 0 ? (
          <p className="text-slate-600 text-sm">No retries recorded.</p>
        ) : (
          <div className="space-y-2">
            {retryLogs.map((log) => (
              <div
                key={log.id}
                className="bg-[#141B24] border border-slate-800 rounded p-3 text-xs font-mono"
              >
                <div className="flex justify-between text-slate-400 mb-1">
                  <span>Attempt #{log.retry_attempt}</span>
                  <span>{new Date(log.created_at).toLocaleString()}</span>
                </div>
                <p className="text-amber-400">{log.error_message}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}