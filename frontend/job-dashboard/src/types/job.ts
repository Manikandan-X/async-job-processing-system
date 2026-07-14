export type JobPriority = "low" | "medium" | "high";

export type JobStatus =
  | "pending"
  | "running"
  | "completed"
  | "failed"
  | "scheduled"
  | "cancelled";

export type JobType =
  | "file_processing"
  | "data_transformation"
  | "email_simulation"
  | "report_generation";

export interface Job {
  id: number;
  job_type: JobType;
  payload: Record<string, unknown>;
  priority: JobPriority;
  status: JobStatus;
  retry_count: number;
  max_retries: number;
  error_message: string | null;
  result: Record<string, unknown> | null;
  scheduled_for: string | null;
  created_at: string;
  started_at: string | null;
  completed_at: string | null;
}

export interface JobCreatePayload {
  job_type: JobType;
  payload: Record<string, unknown>;
  priority: JobPriority;
  scheduled_for?: string | null;
}

export interface RetryLog {
  id: number;
  job_id: number;
  retry_attempt: number;
  error_message: string;
  created_at: string;
}

export interface DeadLetterJob {
  id: number;
  original_job_id: number;
  job_type: JobType;
  payload: Record<string, unknown>;
  priority: JobPriority;
  failure_reason: string;
  failed_at: string;
}

export const JOB_TYPES: JobType[] = [
  "file_processing",
  "data_transformation",
  "email_simulation",
  "report_generation",
];

export const JOB_PRIORITIES: JobPriority[] = ["low", "medium", "high"];