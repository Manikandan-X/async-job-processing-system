import { NavLink } from "react-router-dom";

const links = [
  { to: "/", label: "Dashboard", end: true },
  { to: "/jobs", label: "Jobs" },
  { to: "/dead-letter", label: "Dead Letter Queue" },
];

export function Sidebar() {
  return (
    <aside className="w-56 shrink-0 bg-[#0B0F14] border-r border-slate-800 min-h-screen p-4">
      <p className="text-sm font-mono text-slate-300 mb-6 tracking-wide">
        job-console
      </p>
      <nav className="space-y-1">
        {links.map((link) => (
          <NavLink
            key={link.to}
            to={link.to}
            end={link.end}
            className={({ isActive }) =>
              `block px-3 py-2 rounded text-sm ${
                isActive
                  ? "bg-cyan-950/50 text-cyan-300 border border-cyan-800"
                  : "text-slate-400 hover:bg-slate-900 hover:text-slate-200"
              }`
            }
          >
            {link.label}
          </NavLink>
        ))}
      </nav>
    </aside>
  );
}