import React, { useEffect, useState } from "react";
import axios from "axios";
import TaskList from "./components/TaskList";  // TaskList.js is in components folder

function App() {
  const [tasks, setTasks] = useState([]);

  // Fetch tasks from Flask backend
  useEffect(() => {
    axios.get("http://127.0.0.1:5000/api/tasks")
      .then(response => setTasks(response.data))
      .catch(error => console.error(error));
  }, []);

  return (
    <div style={{ margin: "20px" }}>
      <h1>Task Manager</h1>
      <TaskList tasks={tasks} setTasks={setTasks} />
    </div>
  );
}

export default App;
