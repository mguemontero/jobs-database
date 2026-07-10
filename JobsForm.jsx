import { useState } from "react";
import { createJob, updateJob } from "./api";

export default function JobForm({ job, onDone }) {
  const [form, setForm] = useState(
    job || {
      job: "",
      start_date: "",
      location: "",
      site_agent_id: 1,
      crew_id: 1
    }
  );

  function handleChange(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  async function handleSubmit(e) {
    e.preventDefault();
    if (job) {
      await updateJob(job.id, form);
    } else {
      await createJob(form);
    }
    onDone();
  }

  return (
    <form onSubmit={handleSubmit}>
      <h2>{job ? "Edit Job" : "Create Job"}</h2>

      <input name="job" value={form.job} onChange={handleChange} placeholder="Job name" />
      <input name="start_date" value={form.start_date} onChange={handleChange} placeholder="YYYY-MM-DD" />
      <input name="location" value={form.location} onChange={handleChange} placeholder="Location" />

      <button type="submit">Save</button>
      <button type="button" onClick={onDone}>Cancel</button>
    </form>
  );
}