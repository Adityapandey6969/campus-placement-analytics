import { Link } from "react-router-dom";

export default function NotFoundPage() {
  return (
    <div className="auth-page">
      <div className="auth-card">
        <p className="eyebrow">404</p>
        <h1>Page not found</h1>
        <p className="muted">The route you requested does not exist yet.</p>
        <Link to="/">Return to dashboard</Link>
      </div>
    </div>
  );
}
