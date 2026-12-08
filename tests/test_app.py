import pytest

from task_api.app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config.update(TESTING=True)
    return app.test_client()


def test_create_task_defaults_to_medium_priority(client):
    response = client.post("/tasks", json={"title": "Write tests"})

    assert response.status_code == 201
    assert response.get_json()["priority"] == "Medium"


@pytest.mark.parametrize("priority", ["Low", "Medium", "High"])
def test_supported_priorities(client, priority):
    response = client.post("/tasks", json={"title": "Prioritized task", "priority": priority})

    assert response.status_code == 201
    assert response.get_json()["priority"] == priority


def test_invalid_priority_is_rejected(client):
    response = client.post("/tasks", json={"title": "Invalid", "priority": "Urgent"})

    assert response.status_code == 400
    assert "priority" in response.get_json()["error"]


def test_existing_task_shape_remains_compatible(client):
    response = client.post("/tasks", json={"title": "Existing task"})
    task = response.get_json()

    assert set(task) == {"id", "title", "priority", "completed"}
    assert task["completed"] is False


def test_priority_can_be_changed(client):
    created = client.post("/tasks", json={"title": "Change me"})
    task_id = created.get_json()["id"]

    response = client.patch(f"/tasks/{task_id}", json={"priority": "High"})

    assert response.status_code == 200
    assert response.get_json()["priority"] == "High"


def test_filter_tasks_by_priority(client):
    client.post("/tasks", json={"title": "Low task", "priority": "Low"})
    client.post("/tasks", json={"title": "High task", "priority": "High"})

    response = client.get("/tasks?priority=High")

    assert response.status_code == 200
    assert [task["title"] for task in response.get_json()] == ["High task"]


def test_invalid_priority_filter_is_rejected(client):
    response = client.get("/tasks?priority=Urgent")

    assert response.status_code == 400


def test_complete_task(client):
    created = client.post("/tasks", json={"title": "Complete me"})
    task_id = created.get_json()["id"]

    response = client.post(f"/tasks/{task_id}/complete")

    assert response.status_code == 200
    assert response.get_json()["completed"] is True
