"""Lab 4.2: the Task model. Flask-SQLAlchemy maps this class to a table in a SQLite file."""
from datetime import datetime, timezone

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

PRIORITIES = ("low", "normal", "high")


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)            # 1, 2, 3, ... chosen by SQLite
    title = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, nullable=False, default=False)
    priority = db.Column(db.String(10), nullable=False, default="normal")
    created = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        """The JSON representation of one task: what clients see."""
        return {"id": self.id, "title": self.title, "done": self.done,
                "priority": self.priority,
                "created": self.created.strftime("%Y-%m-%dT%H:%M:%SZ")}
