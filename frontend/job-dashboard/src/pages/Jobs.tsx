import { useState } from "react";
import { JobForm } from "../components/jobs/JobForm";
import { JobTable } from "../components/jobs/JobTable";

export function Jobs() {
  // bump this key to force JobTable to refetch after a new job is created
  const [refreshKey, setRefreshKey] = useState(0);

  function handleCreated() {
    setRefreshKey((k) => k + 1);
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-[320px_1fr] gap-6">
      <div className="bg-[#141B24] border border-slate-800 rounded p-4 h-fit">
        <h2 className="text-sm font-semibold text-slate-200 mb-4">Submit a job</h2>
        <JobForm onCreated={handleCreated} />
      </div>
      <div>
        <h2 className="text-sm font-semibold text-slate-200 mb-4">All jobs</h2>
        <JobTable key={refreshKey} />
      </div>
    </div>
  );
}