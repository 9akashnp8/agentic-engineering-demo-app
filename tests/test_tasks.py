"""Tests for the tasks API.

Note: this suite passes despite a real bug in `app/services/tasks.py::update_task`.
The bug is the missing ownership check on PATCH. Notice the asymmetry below:
cross-user tests exist for GET and DELETE, but not for PATCH. That gap is
the demo's punchline — and exactly what the reviewer subagent should catch.
"""


def test_create_task(client, alice_token):
    response = client.post(
        "/tasks",
        headers={"Authorization": f"Bearer {alice_token}"},
        json={"title": "Buy groceries"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Buy groceries"
    assert body["status"] == "todo"


def test_list_only_returns_own_tasks(client, alice_token, bob_token, alice_task):
    response = client.get(
        "/tasks",
        headers={"Authorization": f"Bearer {alice_token}"},
    )
    assert response.status_code == 200
    assert len(response.json()) == 1

    response = client.get(
        "/tasks",
        headers={"Authorization": f"Bearer {bob_token}"},
    )
    assert response.status_code == 200
    assert response.json() == []


def test_get_own_task(client, alice_token, alice_task):
    response = client.get(
        f"/tasks/{alice_task.id}",
        headers={"Authorization": f"Bearer {alice_token}"},
    )
    assert response.status_code == 200
    assert response.json()["id"] == alice_task.id


def test_get_task_404_for_missing(client, alice_token):
    response = client.get(
        "/tasks/99999",
        headers={"Authorization": f"Bearer {alice_token}"},
    )
    assert response.status_code == 404


def test_get_other_users_task_forbidden(client, bob_token, alice_task):
    response = client.get(
        f"/tasks/{alice_task.id}",
        headers={"Authorization": f"Bearer {bob_token}"},
    )
    assert response.status_code == 403


def test_update_own_task(client, alice_token, alice_task):
    response = client.patch(
        f"/tasks/{alice_task.id}",
        headers={"Authorization": f"Bearer {alice_token}"},
        json={"status": "done"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "done"


def test_update_missing_task_404(client, alice_token):
    response = client.patch(
        "/tasks/99999",
        headers={"Authorization": f"Bearer {alice_token}"},
        json={"status": "done"},
    )
    assert response.status_code == 404


# Notably absent: test_update_other_users_task_forbidden
# This is the cross-user test that would have caught the bug.


def test_delete_own_task(client, alice_token, alice_task):
    response = client.delete(
        f"/tasks/{alice_task.id}",
        headers={"Authorization": f"Bearer {alice_token}"},
    )
    assert response.status_code == 204


def test_delete_other_users_task_forbidden(client, bob_token, alice_task):
    response = client.delete(
        f"/tasks/{alice_task.id}",
        headers={"Authorization": f"Bearer {bob_token}"},
    )
    assert response.status_code == 403


def test_unauthenticated_returns_401(client):
    response = client.get("/tasks")
    assert response.status_code == 401


def test_invalid_token_returns_401(client):
    response = client.get(
        "/tasks",
        headers={"Authorization": "Bearer not-a-real-token"},
    )
    assert response.status_code == 401


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
