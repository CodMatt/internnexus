"use client";

import { useEffect, useState } from "react";
import { Internship, InternshipCard } from "../components/InternshipCard";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export default function LatestPage() {
  const [items, setItems] = useState<Internship[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const controller = new AbortController();
    const load = async () => {
      setLoading(true);
      setError(null);
      try {
        const response = await fetch(`${API_BASE}/internships/latest?days=7`, {
          signal: controller.signal
        });
        if (!response.ok) {
          throw new Error("Failed to load latest internships");
        }
        const data = await response.json();
        setItems(data);
      } catch (err) {
        if ((err as Error).name !== "AbortError") {
          setError((err as Error).message);
        }
      } finally {
        setLoading(false);
      }
    };

    load();
    return () => controller.abort();
  }, []);

  return (
    <div className="container">
      <div className="header">
        <div>
          <h1>Latest internships</h1>
          <p className="meta">Listings posted within the last 7 days.</p>
        </div>
        <a className="button" href="/">Back to search</a>
      </div>

      {loading && <div className="list-empty">Loading internships...</div>}
      {error && <div className="list-empty">{error}</div>}

      {!loading && !error && items.length === 0 && (
        <div className="list-empty">No recent internships found yet.</div>
      )}

      <div className="cards">
        {items.map((internship) => (
          <InternshipCard key={internship.id} internship={internship} />
        ))}
      </div>
    </div>
  );
}
