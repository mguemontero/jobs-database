import { useEffect, useState } from "react";
import { getJob } from "./api";

export default function JobDetails({ jobId, onBack, onEdit }) {
  const [job, setJob] = useState(null);

  useEffect(() => {
    getJob(jobId).then(setJob);
  }, [jobId]);

  if (!job) return <p>Loading…</p>;

  return (
    <div>
      <h2>{job.job}</h2>
      <p><strong>Start:</strong> {job.start_date}</p>
      <p><strong>Location:</strong> {job.location}</p>
      <p><strong>Agent:</strong> {job.agent}</p>
      <p><strong>Crew:</strong> {job.crew}</p>

      <button onClick={onBack}>Back</button>
      <button onClick={() => onEdit(job)}>Edit</button>
    </div>
  );
}
