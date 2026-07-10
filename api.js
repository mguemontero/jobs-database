const API_URL = "http://127.0.0.1:8000";

export async function getJobs() {
  const res = await fetch(`${API_URL}/jobs`);
  return res.json();
}

export async function getJob(id) {
  const res = await fetch(`${API_URL}/jobs/${id}`);
  return res.json();
}

export async function createJob(job) {
  const res = await fetch(`${API_URL}/jobs`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(job)
  });
  return res.json();
}

export async function updateJob(id, job) {
  const res = await fetch(`${API_URL}/jobs/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(job)
  });
  return res.json();
}

export async function deleteJob(id) {
  const res = await fetch(`${API_URL}/jobs/${id}`, {
    method: "DELETE"
  });
  return res.json();
}
