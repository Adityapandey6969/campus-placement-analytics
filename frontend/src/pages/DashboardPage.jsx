import { useEffect, useState } from "react";

import { api } from "../services/api";
import { useAuth } from "../contexts/AuthContext";

function MetricCard({ label, value, helper }) {
  return (
    <section className="metric-card">
      <p className="metric-label">{label}</p>
      <h2>{value}</h2>
      <p className="metric-helper">{helper}</p>
    </section>
  );
}

export default function DashboardPage() {
  const { user, student } = useAuth();
  const [metrics, setMetrics] = useState(null);

  useEffect(() => {
    api.getDashboard().then((response) => setMetrics(response.data)).catch(() => setMetrics(null));
  }, []);

  return (
    <div className="page-stack">
      <section className="hero-card">
        <p className="eyebrow">Overview</p>
        <h1>Placement command center</h1>
        <p className="muted">
          Track operations, hiring momentum, and student readiness from one place. Logged in as {user?.role}.
        </p>
      </section>

      {student ? (
        <section className="student-highlight">
          <h2>{student.name}</h2>
          <p>
            {student.department} • Batch {student.batch_year} • CGPA {student.cgpa}
          </p>
        </section>
      ) : null}

      <section className="metrics-grid">
        <MetricCard label="Students" value={metrics?.total_students ?? "--"} helper="Registered active student profiles" />
        <MetricCard label="Companies" value={metrics?.total_companies ?? "--"} helper="Hiring partners in the system" />
        <MetricCard label="Jobs" value={metrics?.total_jobs ?? "--"} helper="Current tracked job postings" />
        <MetricCard label="Placement Rate" value={metrics ? `${metrics.placement_rate}%` : "--"} helper="Offer count relative to students" />
      </section>
    </div>
  );
}
