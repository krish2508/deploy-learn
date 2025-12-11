from flask import Flask, request, jsonify
from model import db, Task
from config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    # Create tables on startup (for dev/demo only – later we’ll use migrations)
    with app.app_context():
        db.create_all()

    @app.route("/")
    def index():
        return jsonify({"message": "Flask + Postgres app is running!"})

    @app.route("/tasks", methods=["GET"])
    def get_tasks():
        tasks = Task.query.order_by(Task.id).all()
        return jsonify([t.to_dict() for t in tasks])

    @app.route("/tasks", methods=["POST"])
    def create_task():
        data = request.get_json() or {}
        title = data.get("title")

        if not title:
            return jsonify({"error": "Title is required"}), 400

        task = Task(title=title)
        db.session.add(task)
        db.session.commit()

        return jsonify(task.to_dict()), 201

    @app.route("/tasks/<int:task_id>", methods=["PATCH"])
    def update_task(task_id):
        task = Task.query.get_or_404(task_id)
        data = request.get_json() or {}

        if "title" in data:
            task.title = data["title"]
        if "done" in data:
            task.done = bool(data["done"])

        db.session.commit()
        return jsonify(task.to_dict())

    @app.route("/tasks/<int:task_id>", methods=["DELETE"])
    def delete_task(task_id):
        task = Task.query.get_or_404(task_id)
        db.session.delete(task)
        db.session.commit()
        return jsonify({"message": "Task deleted"})

    return app


# So you can run: python app.py (development mode)
if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

#  This is what Gunicorn imports when you run `gunicorn app:app`
app = create_app()
