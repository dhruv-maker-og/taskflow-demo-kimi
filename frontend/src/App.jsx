import { useEffect, useState } from "react";
import { fetchTasks } from "./api";
import Board from "./components/Board";

export default function App() {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchTasks()
      .then((data) => setTasks(data))
      .catch((e) => setError(e.message))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="min-h-screen bg-slate-100">
      <header className="bg-white border-b border-slate-200 shadow-sm">
        <div className="max-w-6xl mx-auto px-6 py-4 flex items-center gap-3">
          <div className="w-9 h-9 rounded-lg bg-indigo-600 flex items-center justify-center text-white font-bold">
            T
          </div>
          <div>
            <h1 className="text-xl font-semibold text-slate-800">TaskFlow</h1>
            <p className="text-xs text-slate-500">Kanban demo board</p>
          </div>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-6 py-8">
        {loading && <p className="text-slate-500">Loading tasks…</p>}
        {error && (
          <p className="text-red-600">
            Error: {error}. Is the backend running on http://localhost:8000?
          </p>
        )}
        {!loading && !error && <Board tasks={tasks} />}
      </main>
    </div>
  );
}
