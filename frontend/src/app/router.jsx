import { Navigate, createBrowserRouter } from "react-router-dom";

import Layout from "../components/Layout";
import { useAuth } from "../contexts/AuthContext";
import DashboardPage from "../pages/DashboardPage";
import JobsPage from "../pages/JobsPage";
import LoginPage from "../pages/LoginPage";
import NotFoundPage from "../pages/NotFoundPage";
import RegisterPage from "../pages/RegisterPage";
import StudentsPage from "../pages/StudentsPage";

function ProtectedRoute({ children }) {
  const { isAuthenticated } = useAuth();
  return isAuthenticated ? children : <Navigate to="/login" replace />;
}

export const router = createBrowserRouter([
  {
    path: "/login",
    element: <LoginPage />,
  },
  {
    path: "/register",
    element: <RegisterPage />,
  },
  {
    path: "/",
    element: (
      <ProtectedRoute>
        <Layout />
      </ProtectedRoute>
    ),
    children: [
      { index: true, element: <DashboardPage /> },
      { path: "students", element: <StudentsPage /> },
      { path: "jobs", element: <JobsPage /> },
    ],
  },
  {
    path: "*",
    element: <NotFoundPage />,
  },
]);
