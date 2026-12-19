import { useEffect, useState } from "react";

function App() {
  // tasks starts as an empty list
  const [tasks, setTasks] = useState([]);

  // runs once when the page loads: ask the backend for tasks
  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/tasks")
      .then((res) => res.json())
      .then((data) => setTasks(data));
  }, []);

  return (
    <div>
      <h1>My Tasks</h1>
      <ul>
        {tasks.map((t) => (
          <li key={t.id}>{t.title}</li>
        ))}
      </ul>
    </div>
  );
}

export default App;