import { useEffect, useState } from "react";
import { dashboardApi } from "../api/dashboard";
import type { DashboardSummary, QueueStats as QueueStatsType } from "../types/dashboard";
import { SummaryCards } from "../components/dashboard/SummaryCards";
import { QueueStats } from "../components/dashboard/QueueStats";

export function Dashboard() {
  const [summary, setSummary] = useState<DashboardSummary | null>(null);
  const [queueStats, setQueueStats] = useState<QueueStatsType | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(false);

  async function loadData() {
    try {
      const [summaryData, queueData] = await Promise.all([
        dashboardApi.getSummary(),
        dashboardApi.getQueueStats(),
      ]);
      setSummary(summaryData);
      setQueueStats(queueData);
      setError(false);
    } catch {
      setError(true);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadData();
    const interval = setInterval(loadData, 5000); // poll every 5s
    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return <p className="text-slate-500 text-sm">Loading dashboard…</p>;
  }

  if (error || !summary || !queueStats) {
    return (
      <p className="text-red-400 text-sm">
        Couldn't load dashboard data. Check that the backend is running.
      </p>
    );
  }

  return (
    <div className="space-y-6">
      <h1 className="text-lg font-semibold text-slate-200">Dashboard</h1>
      <SummaryCards summary={summary} />
      <QueueStats stats={queueStats} />
    </div>
  );
}