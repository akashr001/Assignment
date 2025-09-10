import React, { useEffect, useState } from "react";
import axios from "axios";

function CommentSection({ taskId }) {
  const [comments, setComments] = useState([]);
  const [newComment, setNewComment] = useState("");

  // Fetch comments for the task
  useEffect(() => {
    axios.get(`http://127.0.0.1:5000/api/tasks/${taskId}/comments`)
      .then(response => setComments(response.data))
      .catch(error => console.error(error));
  }, [taskId]);

  // Add comment
  const addComment = async () => {
    if (!newComment.trim()) return;

    const res = await axios.post(`http://127.0.0.1:5000/api/tasks/${taskId}/comments`, { content: newComment });
    setComments([...comments, res.data]);
    setNewComment("");
  };

  // Delete comment
  const deleteComment = async (id) => {
    await axios.delete(`http://127.0.0.1:5000/api/comments/${id}`);
    setComments(comments.filter(comment => comment.id !== id));
  };

  // Edit comment
  const editComment = async (id) => {
    const newContent = prompt("Enter updated comment:");
    if (!newContent) return;

    const res = await axios.put(`http://127.0.0.1:5000/api/comments/${id}`, { content: newContent });
    setComments(comments.map(c => (c.id === id ? res.data : c)));
  };

  return (
    <div>
      <h4>Comments:</h4>
      <ul>
        {comments.map(c => (
          <li key={c.id}>
            {c.content}
            <button onClick={() => editComment(c.id)} style={{ marginLeft: "10px" }}>Edit</button>
            <button onClick={() => deleteComment(c.id)} style={{ marginLeft: "5px" }}>Delete</button>
          </li>
        ))}
      </ul>

      <input
        value={newComment}
        onChange={(e) => setNewComment(e.target.value)}
        placeholder="New comment"
      />
      <button onClick={addComment}>Add</button>
    </div>
  );
}

export default CommentSection;
