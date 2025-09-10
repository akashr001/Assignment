import React, { useState } from "react";
import axios from "axios";
import CommentSection from "./CommentSection";  // CommentSection.js is in the same folder


function TaskList({ tasks, setTasks }) {
  const [newTask, setNewTask] = useState("");

  const addTask = async () => {
    if (!newTask.trim()) return;
    const res = await axios.post("http://127.0.0.1:5000/api/tasks", { title: newTask });
    setTasks([...tasks, res.data]);
    setNewTask("");
  };

  const deleteTask = async (id) => {
    await axios.delete(`http://127.0.0.1:5000/api/tasks/${id}`);
    setTasks(tasks.filter(task => task.id !== id));
  };

  return (
    <div>
      <input 
        value={newTask} 
        onChange={(e) => setNewTask(e.target.value)} 
        placeholder="New task"
      />
      <button onClick={addTask}>Add Task</button>

      <ul>
        {tasks.map(task => (
          <li key={task.id}>
            <h3>{task.title}</h3>
            <button onClick={() => deleteTask(task.id)}>Delete</button>
            <CommentSection taskId={task.id} />
          </li>
        ))}
      </ul>
    </div>
  );
}

export default TaskList;
