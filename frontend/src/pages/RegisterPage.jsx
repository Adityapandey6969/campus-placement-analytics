import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";

import { useAuth } from "../contexts/AuthContext";

export default function RegisterPage() {
  const navigate = useNavigate();
  const { login, loading } = useAuth();
  const [formData, setFormData] = useState({
    email: "",
    password: "",
    name: "",
    roll_number: "",
    department: "Computer Science",
    batch_year: 2026,
    cgpa: 0,
    tenth_percentage: 0,
    twelfth_percentage: 0,
    backlogs: 0,
    skills: [],
  });
  const [error, setError] = useState("");
  const [currentSkill, setCurrentSkill] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setError("");
    try {
      await login(formData);
      navigate("/");
    } catch (err) {
      setError(err.message);
    }
  }

  function handleInputChange(event) {
    const { name, value } = event.target;
    setFormData((current) => ({
      ...current,
      [name]: isNaN(value) ? value : parseFloat(value),
    }));
  }

  function addSkill() {
    if (currentSkill.trim()) {
      setFormData((current) => ({
        ...current,
        skills: [...current.skills, currentSkill.trim()],
      }));
      setCurrentSkill("");
    }
  }

  function removeSkill(index) {
    setFormData((current) => ({
      ...current,
      skills: current.skills.filter((_, i) => i !== index),
    }));
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <p className="eyebrow">Campus Placement Analytics</p>
        <h1>Create your student account</h1>
        <form onSubmit={handleSubmit} className="auth-form">
          <label>
            Email
            <input
              type="email"
              name="email"
              required
              value={formData.email}
              onChange={handleInputChange}
            />
          </label>
          <label>
            Password
            <input
              type="password"
              name="password"
              required
              minLength="6"
              value={formData.password}
              onChange={handleInputChange}
            />
          </label>
          <label>
            Full Name
            <input
              type="text"
              name="name"
              required
              value={formData.name}
              onChange={handleInputChange}
            />
          </label>
          <label>
            Roll Number
            <input
              type="text"
              name="roll_number"
              required
              value={formData.roll_number}
              onChange={handleInputChange}
            />
          </label>
          <label>
            Department
            <select name="department" value={formData.department} onChange={handleInputChange}>
              <option>Computer Science</option>
              <option>Electronics</option>
              <option>Mechanical</option>
              <option>Civil</option>
              <option>Other</option>
            </select>
          </label>
          <label>
            Batch Year
            <input
              type="number"
              name="batch_year"
              value={formData.batch_year}
              onChange={handleInputChange}
            />
          </label>
          <label>
            CGPA
            <input
              type="number"
              name="cgpa"
              step="0.01"
              min="0"
              max="10"
              value={formData.cgpa}
              onChange={handleInputChange}
            />
          </label>
          <label>
            10th Percentage
            <input
              type="number"
              name="tenth_percentage"
              step="0.01"
              min="0"
              max="100"
              value={formData.tenth_percentage}
              onChange={handleInputChange}
            />
          </label>
          <label>
            12th Percentage
            <input
              type="number"
              name="twelfth_percentage"
              step="0.01"
              min="0"
              max="100"
              value={formData.twelfth_percentage}
              onChange={handleInputChange}
            />
          </label>
          <label>
            Backlogs
            <input
              type="number"
              name="backlogs"
              min="0"
              value={formData.backlogs}
              onChange={handleInputChange}
            />
          </label>
          <label>
            Skills
            <div style={{ display: "flex", gap: "8px", marginBottom: "8px" }}>
              <input
                type="text"
                value={currentSkill}
                onChange={(e) => setCurrentSkill(e.target.value)}
                placeholder="Add a skill"
              />
              <button type="button" onClick={addSkill}>
                Add
              </button>
            </div>
            {formData.skills.length > 0 && (
              <div style={{ display: "flex", flexWrap: "wrap", gap: "8px" }}>
                {formData.skills.map((skill, index) => (
                  <span key={index} className="badge">
                    {skill}
                    <button
                      type="button"
                      onClick={() => removeSkill(index)}
                      style={{ marginLeft: "4px", cursor: "pointer" }}
                    >
                      ×
                    </button>
                  </span>
                ))}
              </div>
            )}
          </label>
          {error ? <p className="error-message">{error}</p> : null}
          <button type="submit" disabled={loading}>
            {loading ? "Creating account..." : "Register"}
          </button>
        </form>
        <p>
          Already have an account? <Link to="/login">Login</Link>
        </p>
      </div>
    </div>
  );
}
