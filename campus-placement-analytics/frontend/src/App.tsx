import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { useSelector } from 'react-redux'
import Login from './pages/Auth/Login'
import Register from './pages/Auth/Register'
import Dashboard from './pages/Dashboard/Dashboard'
import Profile from './pages/Profile/Profile'
import Jobs from './pages/Jobs/Jobs'
import Companies from './pages/Companies/Companies'
import Applications from './pages/Applications/Applications'
import Analytics from './pages/Analytics/Analytics'
import DashboardLayout from './components/Layout/DashboardLayout'
import { RootState } from './store'
import './App.css'

function App() {
  const { isAuthenticated } = useSelector((state: RootState) => state.auth)

  return (
    <Router>
      <div className="App">
        <Routes>
          <Route path="/" element={<Navigate to="/login" replace />} />
          <Route 
            path="/login" 
            element={isAuthenticated ? <Navigate to="/dashboard" replace /> : <Login />} 
          />
          <Route 
            path="/register" 
            element={isAuthenticated ? <Navigate to="/dashboard" replace /> : <Register />} 
          />
          <Route 
            path="/dashboard" 
            element={
              isAuthenticated ? (
                <DashboardLayout>
                  <Dashboard />
                </DashboardLayout>
              ) : (
                <Navigate to="/login" replace />
              )
            } 
          />
          <Route 
            path="/profile" 
            element={
              isAuthenticated ? (
                <DashboardLayout>
                  <Profile />
                </DashboardLayout>
              ) : (
                <Navigate to="/login" replace />
              )
            } 
          />
          <Route 
            path="/jobs" 
            element={
              isAuthenticated ? (
                <DashboardLayout>
                  <Jobs />
                </DashboardLayout>
              ) : (
                <Navigate to="/login" replace />
              )
            } 
          />
          <Route 
            path="/companies" 
            element={
              isAuthenticated ? (
                <DashboardLayout>
                  <Companies />
                </DashboardLayout>
              ) : (
                <Navigate to="/login" replace />
              )
            } 
          />
          <Route 
            path="/applications" 
            element={
              isAuthenticated ? (
                <DashboardLayout>
                  <Applications />
                </DashboardLayout>
              ) : (
                <Navigate to="/login" replace />
              )
            } 
          />
          <Route 
            path="/analytics" 
            element={
              isAuthenticated ? (
                <DashboardLayout>
                  <Analytics />
                </DashboardLayout>
              ) : (
                <Navigate to="/login" replace />
              )
            } 
          />
        </Routes>
      </div>
    </Router>
  )
}

export default App
