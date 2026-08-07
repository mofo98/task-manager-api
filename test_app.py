"""
Basic tests for the Task Manager API.
Run with: pytest test_app.py -v
"""

import os
import tempfile
import pytest
import app as app_module


@pytest.fixture
def client():
    db_fd, db_path = tempfile.mkstemp()
    app_module.DATABASE = db_path
    app_module.init_db()
    app_module.app.config["TESTING"] = True

    with app_module.app.test_client() as client:
        yield client

    os.close(db_fd)
    os.unlink(db_path)


def test_health(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_create_and_get_task(client):
    resp = client.post("/api/tasks", json={"title": "Apply to SDG", "description": "Send CV before deadline"})
    assert resp.status_code == 201
    task = resp.get_json()
    assert task["title"] == "Apply to SDG"
    assert task["status"] == "pending"

    resp2 = client.get(f"/api/tasks/{task['id']}")
    assert resp2.status_code == 200
    assert resp2.get_json()["id"] == task["id"]


def test_create_task_requires_title(client):
    resp = client.post("/api/tasks", json={"description": "no title here"})
    assert resp.status_code == 400


def test_list_tasks_filter_by_status(client):
    client.post("/api/tasks", json={"title": "Task A", "status": "pending"})
    client.post("/api/tasks", json={"title": "Task B", "status": "done"})

    resp = client.get("/api/tasks?status=done")
    assert resp.status_code == 200
    tasks = resp.get_json()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Task B"


def test_update_task(client):
    create = client.post("/api/tasks", json={"title": "Draft README"})
    task_id = create.get_json()["id"]

    resp = client.put(f"/api/tasks/{task_id}", json={"status": "done"})
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "done"


def test_delete_task(client):
    create = client.post("/api/tasks", json={"title": "Temporary task"})
    task_id = create.get_json()["id"]

    resp = client.delete(f"/api/tasks/{task_id}")
    assert resp.status_code == 200

    resp2 = client.get(f"/api/tasks/{task_id}")
    assert resp2.status_code == 404


def test_get_nonexistent_task_returns_404(client):
    resp = client.get("/api/tasks/9999")
    assert resp.status_code == 404
