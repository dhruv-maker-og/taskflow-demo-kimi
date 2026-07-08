const PRIORITY_STYLES = {
  high: "bg-red-100 text-red-700",
  medium: "bg-amber-100 text-amber-700",
  low: "bg-green-100 text-green-700",
};

function isOverdue(dueDate) {
  if (!dueDate) return false;
  return new Date(dueDate) < new Date(new Date().toDateString());
}

export default function TaskCard({ task }) {
  const overdue = isOverdue(task.due_date) && task.status !== "done";
  return (
    <div
      className={`bg-white rounded-lg shadow-sm p-3 ${
        overdue
          ? "border border-slate-200 border-l-4 border-l-red-500"
          : "border border-slate-200"
      }`}
    >
      <div className="flex items-start justify-between gap-2">
        <p className="text-sm font-medium text-slate-800">{task.title}</p>
        <span
          className={`text-[10px] uppercase font-semibold px-2 py-0.5 rounded-full ${
            PRIORITY_STYLES[task.priority] || PRIORITY_STYLES.medium
          }`}
        >
          {task.priority}
        </span>
      </div>
      {task.due_date && (
        <p
          className={`mt-2 text-xs ${
            overdue ? "text-red-600 font-medium" : "text-slate-500"
          }`}
        >
          Due {task.due_date}
          {overdue ? " • overdue" : ""}
        </p>
      )}
    </div>
  );
}
