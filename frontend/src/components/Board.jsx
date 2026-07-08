import Column from "./Column";

const COLUMNS = [
  { key: "todo", title: "To Do", accent: "bg-slate-200 text-slate-700" },
  { key: "in_progress", title: "In Progress", accent: "bg-blue-100 text-blue-700" },
  { key: "done", title: "Done", accent: "bg-green-100 text-green-700" },
];

export default function Board({ tasks }) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
      {COLUMNS.map((col) => (
        <Column
          key={col.key}
          title={col.title}
          accent={col.accent}
          tasks={tasks.filter((t) => t.status === col.key)}
        />
      ))}
    </div>
  );
}
