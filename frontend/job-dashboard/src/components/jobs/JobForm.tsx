import { useState } from "react";
import type { JobType, JobPriority, JobCreatePayload } from "../../types/job";
import { JOB_TYPES, JOB_PRIORITIES } from "../../types/job";
import { jobsApi } from "../../api/jobs";

const FIELD_CONFIG: Record<JobType, { key: string; label: string; type: "text" | "number" }[]> = {
  email_simulation: [
    { key: "recipient", label: "Recipient", type: "text" },
    { key: "subject", label: "Subject", type: "text" },
    { key: "body", label: "Body", type: "text" },
  ],
  report_generation: [
    { key: "report_name", label: "Report name", type: "text" },
  ],
  file_processing: [
    { key: "file_name", label: "File name", type: "text" },
  ],
  data_transformation: [
    { key: "records", label: "Record count", type: "number" },
  ],
};

const JOB_TYPE_LABELS: Record<JobType, string> = {
  email_simulation: "Email simulation",
  report_generation: "Report generation",
  file_processing: "File processing",
  data_transformation: "Data transformation",
};

export function JobForm({ onCreated }: { onCreated: (jobId: number) => void }) {
  const [jobType, setJobType] = useState<JobType>("email_simulation");
  const [priority, setPriority] = useState<JobPriority>("medium");
  const [fields, setFields] = useState<Record<string, string>>({});
  const [scheduledFor, setScheduledFor] = useState<string>(""); // datetime-local string or ""
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  function handleTypeChange(type: JobType) {
    setJobType(type);
    setFields({});
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setSubmitting(true);
    setError(null);

    const payload: Record<string, unknown> = {};
    for (const field of FIELD_CONFIG[jobType]) {
      payload[field.key] =
        field.type === "number" ? Number(fields[field.key] ?? 0) : fields[field.key] ?? "";
    }

    const body: JobCreatePayload = {
      job_type: jobType,
      priority,
      payload,
      // datetime-local gives "2026-07-14T18:30" — convert to full ISO, or send null if empty
      scheduled_for: scheduledFor ? new Date(scheduledFor).toISOString() : null,
    };

    try {
      const job = await jobsApi.create(body);
      setFields({});
      setScheduledFor("");
      onCreated(job.id);
    } catch {
      setError("Couldn't submit the job. Check the fields and try again.");
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div>
        <label className="block text-xs uppercase tracking-wide text-slate-400 mb-1">
          Job type
        </label>
        <select
          value={jobType}
          onChange={(e) => handleTypeChange(e.target.value as JobType)}
          className="w-full bg-[#141B24] border border-slate-700 rounded px-3 py-2 text-slate-100"
        >
          {JOB_TYPES.map((t) => (
            <option key={t} value={t}>
              {JOB_TYPE_LABELS[t]}
            </option>
          ))}
        </select>
      </div>

      <div>
        <label className="block text-xs uppercase tracking-wide text-slate-400 mb-1">
          Priority
        </label>
        <div className="flex gap-2">
          {JOB_PRIORITIES.map((p) => (
            <button
              type="button"
              key={p}
              onClick={() => setPriority(p)}
              className={`px-3 py-1.5 rounded text-sm border ${
                priority === p
                  ? "border-cyan-400 text-cyan-300 bg-cyan-950/40"
                  : "border-slate-700 text-slate-400"
              }`}
            >
              {p}
            </button>
          ))}
        </div>
      </div>

      {FIELD_CONFIG[jobType].map((field) => (
        <div key={field.key}>
          <label className="block text-xs uppercase tracking-wide text-slate-400 mb-1">
            {field.label}
          </label>
          <input
            type={field.type}
            required
            value={fields[field.key] ?? ""}
            onChange={(e) =>
              setFields((f) => ({ ...f, [field.key]: e.target.value }))
            }
            className="w-full bg-[#141B24] border border-slate-700 rounded px-3 py-2 text-slate-100"
          />
        </div>
      ))}

      <div>
        <label className="block text-xs uppercase tracking-wide text-slate-400 mb-1">
          Schedule for (optional)
        </label>
        <input
          type="datetime-local"
          value={scheduledFor}
          onChange={(e) => setScheduledFor(e.target.value)}
          className="w-full bg-[#141B24] border border-slate-700 rounded px-3 py-2 text-slate-100"
        />
        <p className="text-xs text-slate-600 mt-1">
          Leave empty to run immediately. Must be a future time.
        </p>
      </div>

      {error && <p className="text-sm text-red-400">{error}</p>}

      <button
        type="submit"
        disabled={submitting}
        className="w-full bg-cyan-500 hover:bg-cyan-400 disabled:opacity-50 text-slate-950 font-medium rounded px-4 py-2"
      >
        {submitting ? "Submitting…" : "Submit job"}
      </button>
    </form>
  );
}