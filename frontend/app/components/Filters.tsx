export type FiltersState = {
  category: string;
  major: string;
  location: string;
  stipend_type: string;
  sort: string;
};

export function Filters({
  value,
  onChange
}: {
  value: FiltersState;
  onChange: (next: FiltersState) => void;
}) {
  const update = (key: keyof FiltersState, nextValue: string) => {
    onChange({ ...value, [key]: nextValue });
  };

  return (
    <div className="filters">
      <select value={value.location} onChange={(e) => update("location", e.target.value)}>
        <option value="">Location</option>
        <option value="Singapore">Singapore</option>
        <option value="Remote">Remote</option>
      </select>

      <select value={value.category} onChange={(e) => update("category", e.target.value)}>
        <option value="">Category</option>
        <option value="Engineering">Engineering</option>
        <option value="Finance">Finance</option>
        <option value="Marketing">Marketing</option>
        <option value="Product">Product</option>
        <option value="Design">Design</option>
        <option value="Operations">Operations</option>
      </select>

      <select value={value.major} onChange={(e) => update("major", e.target.value)}>
        <option value="">Major</option>
        <option value="Computer Science">Computer Science</option>
        <option value="Business">Business</option>
        <option value="Finance">Finance</option>
        <option value="Engineering">Engineering</option>
        <option value="Design">Design</option>
      </select>

      <select value={value.stipend_type} onChange={(e) => update("stipend_type", e.target.value)}>
        <option value="">Stipend</option>
        <option value="paid">Paid</option>
        <option value="unpaid">Unpaid</option>
      </select>

      <select value={value.sort} onChange={(e) => update("sort", e.target.value)}>
        <option value="newest">Newest</option>
        <option value="oldest">Oldest</option>
      </select>
    </div>
  );
}
