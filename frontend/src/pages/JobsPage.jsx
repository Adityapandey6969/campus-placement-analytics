import { useEffect, useState } from "react";

import { useAuth } from "../contexts/AuthContext";
import { api } from "../services/api";

export default function JobsPage() {
  const { student } = useAuth();
  const [jobs, setJobs] = useState([]);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    api
      .getJobs()
      .then((response) => setJobs(response.data))
      .catch((err) => setError(err.message));
  }, []);

  async function handleApply(jobId) {
    if (!student) {
      setMessage("Only student accounts can apply to jobs.");
      return;
    }

    try {
      const response = await api.applyToJob({ student_id: student.id, job_id: jobId });
      setMessage(`Application submitted with status: ${response.data.status}`);
    } catch (err) {
      setMessage(err.message);
    }
  }

  return (
    <div className="page-stack">
      <section>
        <p className="eyebrow">Jobs</p>
        <h1>Open opportunities</h1>
        <p className="muted">Students can apply directly here. Placement teams can later extend this into filtering and workflow management.</p>
      </section>
      {error ? <p className="error-message">{error}</p> : null}
      {message ? <p className="success-message">{message}</p> : null}
      <div className="jobs-grid">
        {jobs.map((job) => (
          <article className="job-card" key={job.id}>
            <div className="job-topline">
              <span className="badge">{job.status}</span>
              <span>{job.company_name}</span>
            </div>
            <h2>{job.role}</h2>
            <p>CTC {job.ctc_min} - {job.ctc_max} LPA</p>
            <p>Eligibility CGPA: {job.eligibility_cgpa}</p>
            <p>Skills: {job.required_skills.join(", ")}</p>
            <button type="button" onClick={() => handleApply(job.id)}>
              Apply Now
            </button>
          </article>
        ))}
      </div>
    </div>
  );
}
