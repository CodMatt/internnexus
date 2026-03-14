export function SearchBar({
  value,
  onChange
}: {
  value: string;
  onChange: (next: string) => void;
}) {
  return (
    <div className="search-bar">
      <input
        placeholder="Search by role, company, or keywords"
        value={value}
        onChange={(e) => onChange(e.target.value)}
      />
    </div>
  );
}
