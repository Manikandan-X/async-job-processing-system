export interface DashboardSummary {
  total_jobs: number;
  pending_jobs: number;
  running_jobs: number;
  completed_jobs: number;
  failed_jobs: number;
  average_processing_time_seconds: number;
}

export interface QueueStats {
  high_priority_total: number;
  medium_priority_total: number;
  low_priority_total: number;
  high_priority_pending: number;
  medium_priority_pending: number;
  low_priority_pending: number;
  high_priority_running: number;
  medium_priority_running: number;
  low_priority_running: number;
}

export interface RecentJobItem {
  id: number;
  job_type: string;
  priority: string;
  status: string;
  retry_count: number;
  created_at: string;
  completed_at: string | null;
}