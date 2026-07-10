import { useState } from "react";
import JobsList from "./JobsList";
import JobDetails from "./JobDetails";
import JobForm from "./JobForm";

export default function App() {
  const [view, setView] = useState("list");
  const [selectedId, setSelectedId] = useState(null);
  const [editJob, setEditJob] = useState(null);

  if (view === "list") {
    return (
      <JobsList
        onSelectJob={(id) => { setSelectedId(id); setView("details"); }}
        onCreate={() => { setEditJob(null); setView("form"); }}
      />
    );
  }

  if (view === "details") {
    return (
      <JobDetails
        jobId={selectedId}
        onBack={() => setView("list")}
        onEdit={(job) => { setEditJob(job); setView("form"); }}
      />
    );
  }

  if (view === "form") {
    return (
      <JobForm
        job={editJob}
        onDone={() => setView("list")}
      />
    );
  }
}
