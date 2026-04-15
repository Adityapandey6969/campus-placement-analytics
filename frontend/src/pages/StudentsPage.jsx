import { useEffect, useState } from "react";

import { api } from "../services/api";

export default function StudentsPage() {
  const [students, setStudents] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    api
      .getStudents()
      .then((response) => setStudents(response.data))
      .catch((err) => setError(err.message));
  }, []);

  return (
    <div className="page-stack">
      <section>
        <p className="eyebrow">Students</p>
        <h1>Student profiles</h1>
        <p className="muted">This view will grow into profile review, approval, filtering, and peer analytics.</p>
      </section>
      {error ? <p className="error-message">{error}</p> : null}
      <div className="table-card">
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Roll Number</th>
              <th>Department</th>
              <th>Batch</th>
              <th>CGPA</th>
              <th>Skills</th>
            </tr>
          </thead>
          <tbody>
            {students.map((student) => (
              <tr key={student.id}>
                <td>{student.name}</td>
                <td>{student.roll_number}</td>
                <td>{student.department}</td>
                <td>{student.batch_year}</td>
                <td>{student.cgpa}</td>
                <td>{student.skills.join(", ")}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
