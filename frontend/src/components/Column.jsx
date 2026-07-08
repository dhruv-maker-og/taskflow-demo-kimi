import TaskCard from "./TaskCard";

export default function Column({ title, accent, tasks }) {
  return (
    <div className="bg-slate-50 rounded-xl border border-slate-200 p-4">
      <div className="flex items-center justify-between mb-4">
        <h2 className="font-semibold text-slate-700">{title}</h2>
        <span
          className={`text-xs font-medium px-2 py-1 rounded-full ${accent}`}
        >
          {tasks.length}
        </span>
      </div>
      <div className="space-y-3">
        {tasks.length === 0 && (
          <p className="text-sm text-slate-400 italic">No tasks</p>
        )}
        {tasks.map((t) => (
          <TaskCard key={t.id} task={t} />
        ))}
      </div>
    </div>
  );
}
