import unittest
from app import app, db
from models import Task, Comment

class CommentTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        with app.app_context():
            db.create_all()
            task = Task(title="Test Task")
            db.session.add(task)
            db.session.commit()
            self.task_id = task.id

    def tearDown(self):
        with app.app_context():
            db.drop_all()

    def test_add_comment(self):
        res = self.app.post(f'/api/tasks/{self.task_id}/comments', json={"content": "Hello"})
        self.assertEqual(res.status_code, 201)
        self.assertIn("Hello", res.get_data(as_text=True))

    def test_edit_comment(self):
        with app.app_context():
            comment = Comment(content="Old", task_id=self.task_id)
            db.session.add(comment)
            db.session.commit()
            comment_id = comment.id
        res = self.app.put(f'/api/comments/{comment_id}', json={"content": "Updated"})
        self.assertEqual(res.status_code, 200)
        self.assertIn("Updated", res.get_data(as_text=True))

    def test_delete_comment(self):
        with app.app_context():
            comment = Comment(content="Delete me", task_id=self.task_id)
            db.session.add(comment)
            db.session.commit()
            comment_id = comment.id
        res = self.app.delete(f'/api/comments/{comment_id}')
        self.assertEqual(res.status_code, 200)
        self.assertIn("Comment deleted", res.get_data(as_text=True))

if __name__ == "__main__":
    unittest.main()