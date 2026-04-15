import { Link, NavLink, Outlet } from "react-router-dom";

import { useAuth } from "../contexts/AuthContext";

export default function Layout() {
  const { user, logout } = useAuth();

  return (
    <div className="shell">
      <aside className="sidebar">
        <Link className="brand" to="/">
          Campus Placement Analytics
        </Link>
        <nav className="nav">
          <NavLink to="/">Dashboard</NavLink>
          <NavLink to="/students">Students</NavLink>
          <NavLink to="/jobs">Jobs</NavLink>
        </nav>
        <div className="sidebar-footer">
          {user ? (
            <>
              <p>{user.email}</p>
              <span className="badge">{user.role}</span>
              <button onClick={logout} type="button">
                Logout
              </button>
            </>
          ) : (
            <Link to="/login">Login</Link>
          )}
        </div>
      </aside>
      <main className="content">
        <Outlet />
      </main>
    </div>
  );
}
