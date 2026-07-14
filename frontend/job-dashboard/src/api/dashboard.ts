import { apiClient } from "./client";
import type { DashboardSummary, QueueStats, RecentJobItem } from "../types/dashboard";
import type { DeadLetterJob } from "../types/job";

export const dashboardApi = {
  getSummary: () =>
    apiClient.get<DashboardSummary>("/dashboard/summary").then((r) => r.data),
  getQueueStats: () =>
    apiClient.get<QueueStats>("/dashboard/queue-stats").then((r) => r.data),
  getRecentJobs: (limit = 10) =>
    apiClient
      .get<RecentJobItem[]>("/dashboard/recent-jobs", { params: { limit } })
      .then((r) => r.data),
  getDeadLetterJobs: () =>
    apiClient.get<DeadLetterJob[]>("/dead-letter-jobs/").then((r) => r.data),
};