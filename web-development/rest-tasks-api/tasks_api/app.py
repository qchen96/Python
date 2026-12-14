"""Labs 4.1 to 4.5: a REST web service for tasks, stored in SQLite.

  GET    /api                    what this service offers (a tiny index)
  GET    /api/tasks              all tasks; ?done=true|false and ?priority=high filter them
  POST   /api/tasks              create a task from a JSON body  -> 201 Created + Location
  GET    /api/tasks/<id>         one task                        -> 200, or 404
  PUT    /api/tasks/<id>         replace title, done and priority
  PATCH  /api/tasks/<id>         change only the fields you send
  DELETE /api/tasks/<id>         delete it                       -> 204 No Content
  GET    /                       a web page that uses the API with JavaScript fetch()

Run:  python app.py              (only this computer)
      python app.py --lan        (other computers on your network, too)
Then open http://127.0.0.1:5000/ or call http://127.0.0.1:5000/api/tasks with curl.
"""
import sys

from flask import Flask, jsonify, render_template, request, url_for
from werkzeug.exceptions import HTTPException

from models import PRIORITIES, Task, db


def create_app(db_uri="sqlite:///tasks.db"):
    """An application factory: tests call it with an in-memory database."""
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = db_uri
    app.json.sort_keys = False                       # keep JSON fields in our order
    db.init_app(app)
    with app.app_context():
        db.create_all()                              # creates tasks.db the first time

    @app.errorhandler(HTTPException)
    def json_errors(error):
        """API clients want JSON errors, not HTML error pages."""
        return jsonify(error=error.name, detail=error.description), error.code

    @app.get("/api")
    def api_index():
        return {"service": "tasks", "version": 1,
                "endpoints": ["GET /api/tasks", "POST /api/tasks", "GET /api/tasks/<id>",
                              "PUT /api/tasks/<id>", "PATCH /api/tasks/<id>",
                              "DELETE /api/tasks/<id>"]}

    @app.get("/api/tasks")
    def list_tasks():
        query = Task.query
        done = request.args.get("done")
        if done is not None:
            if done not in ("true", "false"):
                return bad_request("done must be true or false")
            query = query.filter_by(done=(done == "true"))
        priority = request.args.get("priority")
        if priority is not None:
            query = query.filter_by(priority=priority)
        return jsonify([t.to_dict() for t in query.order_by(Task.id)])

    @app.get("/api/tasks/<int:task_id>")
    def get_task(task_id):
        return find_or_404(task_id).to_dict()

    @app.post("/api/tasks")
    def create_task():
        data, error = read_json(required=("title",))
        if error:
            return error
        task = Task()
        error = apply_fields(task, data)
        if error:
            return error
        db.session.add(task)
        db.session.commit()
        response = jsonify(task.to_dict())
        response.status_code = 201
        response.headers["Location"] = url_for("get_task", task_id=task.id)
        return response

    @app.put("/api/tasks/<int:task_id>")
    def replace_task(task_id):
        task = find_or_404(task_id)
        data, error = read_json(required=("title", "done", "priority"))
        if error:
            return error
        error = apply_fields(task, data)
        if error:
            return error
        db.session.commit()
        return task.to_dict()

    @app.patch("/api/tasks/<int:task_id>")
    def update_task(task_id):
        task = find_or_404(task_id)
        data, error = read_json()
        if error:
            return error
        error = apply_fields(task, data)
        if error:
            return error
        db.session.commit()
        return task.to_dict()

    @app.delete("/api/tasks/<int:task_id>")
    def delete_task(task_id):
        db.session.delete(find_or_404(task_id))
        db.session.commit()
        return "", 204

    @app.get("/")
    def page():
        return render_template("tasks.html")

    return app


# ---------------------------------------------------------------- helpers

def bad_request(detail):
    return jsonify(error="Bad Request", detail=detail), 400


def find_or_404(task_id):
    return db.get_or_404(Task, task_id, description=f"There is no task {task_id}.")


def read_json(required=()):
    """Return (data, None) for a JSON object body that has the required fields,
    or (None, a 400 response) otherwise."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None, bad_request("Send a JSON object, with the header Content-Type: application/json.")
    missing = [f for f in required if f not in data]
    if missing:
        return None, bad_request(f"Missing field(s): {', '.join(missing)}")
    return data, None


def apply_fields(task, data):
    """Copy title, done and priority from data into task after checking each one."""
    if "title" in data:
        if not isinstance(data["title"], str) or not data["title"].strip():
            return bad_request("title must be a non-empty string")
        if len(data["title"]) > 200:
            return bad_request("title must be at most 200 characters")
        task.title = data["title"].strip()
    if "done" in data:
        if not isinstance(data["done"], bool):
            return bad_request("done must be true or false")
        task.done = data["done"]
    if "priority" in data:
        if data["priority"] not in PRIORITIES:
            return bad_request(f"priority must be one of {', '.join(PRIORITIES)}")
        task.priority = data["priority"]
    return None


app = create_app()

if __name__ == "__main__":
    if "--lan" in sys.argv:
        app.run(host="0.0.0.0", port=5000)
    else:
        app.run(debug=True)
