import { useEffect, useState } from "react";
import { getJobs, deleteJob } from "./api";

export default function JobsList({ onSelectJob, onCreate }) {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    getJobs().then(setJobs);
  }, []);

  async function handleDelete(id) {
    await deleteJob(id);
    setJobs(jobs.filter(j => j.id !== id));
  }

  return (
    <div>
      <h2>Jobs</h2>
      <button onClick={onCreate}>Create New Job</button>
      <ul>
        {jobs.map(job => (
          <li key={job.id}>
            <strong>{job.job}</strong> — {job.location}  
            <button onClick={() => onSelectJob(job.id)}>View</button>
            <button onClick={() => handleDelete(job.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </div>
  );
}
