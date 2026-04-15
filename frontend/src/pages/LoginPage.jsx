import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";

import { useAuth } from "../contexts/AuthContext";

const demoAccounts = [
  { label: "Admin", email: "admin@campus.local", password: "Admin@123" },
  { label: "Placement Officer", email: "officer@campus.local", password: "Officer@123" },
  { label: "Student", email: "student@campus.local", password: "Student@123" },
];

export default function LoginPage() {
  const navigate = useNavigate();
  const { login, loading } = useAuth();
  const [form, setForm] = useState({ email: "student@campus.local", password: "Student@123" });
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");
    try {
      await login(form);
      navigate("/");
    } catch (err) {
      setError(err.message || "Login failed. Please try again.");
    }
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <p className="eyebrow">Campus Placement Analytics</p>
        <h1>Sign in to your placement workspace</h1>
        <p className="muted">Use a seeded account below or enter your own credentials after registering through the API.</p>
        <form onSubmit={handleSubmit} className="auth-form">
          <label>
            Email
            <input
              type="email"
              value={form.email}
              onChange={(event) => setForm((current) => ({ ...current, email: event.target.value }))}
            />
          </label>
          <label>
            Password
            <input
              type="password"
              value={form.password}
              onChange={(event) => setForm((current) => ({ ...current, password: event.target.value }))}
            />
          </label>
          {error ? <p className="error-message">{error}</p> : null}
          <button type="submit" disabled={loading}>
            {loading ? "Signing in..." : "Login"}
          </button>
        </form>
        <div className="demo-grid">
          {demoAccounts.map((account) => (
            <button
              key={account.label}
              type="button"
              className="demo-button"
              onClick={() => setForm({ email: account.email, password: account.password })}
            >
              {account.label}
            </button>
          ))}
        </div>
        <p style={{ textAlign: "center", marginTop: "16px" }}>
          Don't have an account? <Link to="/register">Register here</Link>
        </p>
      </div>
    </div>
  );
}
