"use client";

import { useEffect, useMemo, useState } from "react";
import { Internship, InternshipCard } from "./components/InternshipCard";
import { Filters, FiltersState } from "./components/Filters";
import { SearchBar } from "./components/SearchBar";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

const defaultFilters: FiltersState = {
  category: "",
  major: "",
  location: "",
  stipend_type: "",
  sort: "newest"
};

export default function HomePage() {
  const [query, setQuery] = useState("");
  const [filters, setFilters] = useState<FiltersState>(defaultFilters);
  const [items, setItems] = useState<Internship[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const searchParams = useMemo(() => {
    const params = new URLSearchParams();
    if (query) params.set("q", query);
    if (filters.location) params.set("location", filters.location);
    if (filters.category) params.set("category", filters.category);
    if (filters.major) params.set("major", filters.major);
    if (filters.stipend_type) params.set("stipend_type", filters.stipend_type);
    if (filters.sort) params.set("sort", filters.sort);
    return params.toString();
  }, [query, filters]);

  useEffect(() => {
    const controller = new AbortController();
    const load = async () => {
      setLoading(true);
      setError(null);
      try {
        const response = await fetch(`${API_BASE}/internships?${searchParams}`, {
          signal: controller.signal
        });
        if (!response.ok) {
          throw new Error("Failed to load internships");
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
  }, [searchParams]);

  return (
    <div className="container">
      <div className="header">
        <div>
          <h1>internnexus</h1>
          <p className="meta">Find Singapore internships fast. Filter by role, major, and stipend.</p>
        </div>
        <a className="button" href="/latest">Latest</a>
      </div>

      <SearchBar value={query} onChange={setQuery} />
      <Filters value={filters} onChange={setFilters} />

      {loading && <div className="list-empty">Loading internships...</div>}
      {error && <div className="list-empty">{error}</div>}

      {!loading && !error && items.length === 0 && (
        <div className="list-empty">No internships match those filters yet.</div>
      )}

      <div className="cards">
        {items.map((internship) => (
          <InternshipCard key={internship.id} internship={internship} />
        ))}
      </div>
    </div>
  );
}
