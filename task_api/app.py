from flask import Flask, jsonify, request


VALID_PRIORITIES = {"Low", "Medium", "High"}


def create_app():
    app = Flask(__name__)
    tasks = {}
    next_id = 1

    def task_payload(task_id):
        task = tasks[task_id]
        return {
            "id": task_id,
            "title": task["title"],
            "priority": task["priority"],
            "completed": task["completed"],
        }

    @app.get("/health")
    def health():
        return jsonify({"status": "ok"})

    @app.get("/tasks")
    def list_tasks():
        priority = request.args.get("priority")
        if priority is not None and priority not in VALID_PRIORITIES:
            return jsonify({"error": "priority must be Low, Medium or High"}), 400

        result = [
            task_payload(task_id)
            for task_id, task in tasks.items()
            if priority is None or task["priority"] == priority
        ]
        return jsonify(result)

    @app.post("/tasks")
    def create_task():
        nonlocal next_id
        body = request.get_json(silent=True)
        if not isinstance(body, dict):
            return jsonify({"error": "JSON request body required"}), 400

        title = body.get("title")
        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "title is required"}), 400

        priority = body.get("priority", "Medium")
        if priority not in VALID_PRIORITIES:
            return jsonify({"error": "priority must be Low, Medium or High"}), 400

        task_id = next_id
        next_id += 1
        tasks[task_id] = {
            "title": title.strip(),
            "priority": priority,
            "completed": False,
        }
        return jsonify(task_payload(task_id)), 201

    @app.patch("/tasks/<int:task_id>")
    def update_task(task_id):
        if task_id not in tasks:
            return jsonify({"error": "task not found"}), 404

        body = request.get_json(silent=True)
        if not isinstance(body, dict):
            return jsonify({"error": "JSON request body required"}), 400

        if "priority" in body:
            priority = body["priority"]
            if priority not in VALID_PRIORITIES:
                return jsonify({"error": "priority must be Low, Medium or High"}), 400
            tasks[task_id]["priority"] = priority

        if "title" in body:
            title = body["title"]
            if not isinstance(title, str) or not title.strip():
                return jsonify({"error": "title is required"}), 400
            tasks[task_id]["title"] = title.strip()

        return jsonify(task_payload(task_id))

    @app.post("/tasks/<int:task_id>/complete")
    def complete_task(task_id):
        if task_id not in tasks:
            return jsonify({"error": "task not found"}), 404
        tasks[task_id]["completed"] = True
        return jsonify(task_payload(task_id))

    return app


app = create_app()
