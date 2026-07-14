import { apiClient } from "./client";
import type { Job, JobCreatePayload, RetryLog } from "../types/job";

export const jobsApi = {
  create: (data: JobCreatePayload) =>
    apiClient.post<Job>("/jobs/", data).then((r) => r.data),
  getAll: () => apiClient.get<Job[]>("/jobs/").then((r) => r.data),
  getById: (id: number) => apiClient.get<Job>(`/jobs/${id}`).then((r) => r.data),
  cancel: (id: number) => apiClient.put<Job>(`/jobs/${id}/cancel`).then((r) => r.data),
  getRetryLogs: (id: number) =>
    apiClient.get<RetryLog[]>(`/jobs/${id}/retry-logs`).then((r) => r.data),
};