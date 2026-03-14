export type Internship = {
  id: number;
  title: string;
  company: string;
  location: string;
  category?: string;
  major?: string;
  stipend?: string;
  stipend_type?: string;
  posted_date?: string;
  source?: string;
  application_url: string;
  description?: string;
  is_remote?: boolean;
};

export function InternshipCard({ internship }: { internship: Internship }) {
  return (
    <div className="card">
      <div className="badge">{internship.category ?? "General"}</div>
      <h3>{internship.title}</h3>
      <div className="meta">{internship.company}</div>
      <div className="meta">{internship.location}</div>
      <div className="meta">
        {internship.stipend ?? "Stipend not listed"}
      </div>
      <div className="meta">
        Posted: {internship.posted_date ?? "Unknown"}
      </div>
      <div className="footer">
        <span className="meta">{internship.source ?? "Source"}</span>
        <a className="button" href={internship.application_url} target="_blank" rel="noreferrer">
          Apply
        </a>
      </div>
    </div>
  );
}
