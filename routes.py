from flask import Blueprint, request, jsonify
from models import db, Task, Comment

task_bp = Blueprint('task_bp', __name__)

# ------------------- TASK ROUTES -------------------

# Get all tasks
@task_bp.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([{"id": t.id, "title": t.title} for t in tasks])

# Add new task
@task_bp.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    task = Task(title=data['title'])
    db.session.add(task)
    db.session.commit()
    return jsonify({"id": task.id, "title": task.title}), 201

# Delete task
@task_bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted"})

# ------------------- COMMENT ROUTES -------------------

# Get all comments for a task
@task_bp.route('/tasks/<int:task_id>/comments', methods=['GET'])
def get_comments(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    comments = [{"id": c.id, "content": c.content} for c in task.comments]
    return jsonify(comments)

# Add Comment
@task_bp.route('/tasks/<int:task_id>/comments', methods=['POST'])
def add_comment(task_id):
    data = request.json
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    comment = Comment(content=data['content'], task_id=task_id)
    db.session.add(comment)
    db.session.commit()
    return jsonify({"id": comment.id, "content": comment.content}), 201

# Edit Comment
@task_bp.route('/comments/<int:comment_id>', methods=['PUT'])
def edit_comment(comment_id):
    data = request.json
    comment = Comment.query.get(comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404
    comment.content = data['content']
    db.session.commit()
    return jsonify({"id": comment.id, "content": comment.content})

# Delete Comment
@task_bp.route('/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404
    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted"})
