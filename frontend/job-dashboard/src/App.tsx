import { BrowserRouter, Routes, Route } from "react-router-dom";
import { Sidebar } from "./components/layout/Sidebar";
import { Dashboard } from "./pages/Dashboard";
import { Jobs } from "./pages/Jobs";
import { DeadLetterQueue } from "./pages/DeadLetterQueue";
import { JobDetailPage } from "./pages/JobDetailPage";

export default function App() {
  return (
    <BrowserRouter>
      <div className="flex min-h-screen bg-[#0B0F14] text-slate-100">
        <Sidebar />
        <main className="flex-1 p-6">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/jobs" element={<Jobs />} />
            <Route path="/dead-letter" element={<DeadLetterQueue />} />
            <Route path="/jobs/:id" element={<JobDetailPage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}