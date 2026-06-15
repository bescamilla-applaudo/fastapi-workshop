import pytest


@pytest.mark.anyio
async def test_create_idea(client, auth_headers):
    response = await client.post(
        "/api/v1/ideas",
        json={"title": "My Idea", "description": "A great idea", "category": "tech"},
        headers=auth_headers,
    )
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "My Idea"
    assert body["description"] == "A great idea"
    assert body["category"] == "tech"
    assert "id" in body


@pytest.mark.anyio
async def test_create_idea_without_auth(client):
    response = await client.post(
        "/api/v1/ideas",
        json={"title": "My Idea"},
    )
    assert response.status_code == 401


@pytest.mark.anyio
async def test_create_idea_empty_title(client, auth_headers):
    response = await client.post(
        "/api/v1/ideas",
        json={"title": ""},
        headers=auth_headers,
    )
    assert response.status_code == 422


@pytest.mark.anyio
async def test_list_ideas(client, auth_headers):
    await client.post("/api/v1/ideas", json={"title": "Idea One"}, headers=auth_headers)
    await client.post("/api/v1/ideas", json={"title": "Idea Two"}, headers=auth_headers)

    response = await client.get("/api/v1/ideas", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()) >= 2


@pytest.mark.anyio
async def test_list_ideas_filter_by_category(client, auth_headers):
    await client.post("/api/v1/ideas", json={"title": "Tech Idea", "category": "tech"}, headers=auth_headers)
    await client.post("/api/v1/ideas", json={"title": "Health Idea", "category": "health"}, headers=auth_headers)

    response = await client.get("/api/v1/ideas?category=tech", headers=auth_headers)
    assert response.status_code == 200
    ideas = response.json()
    assert all(i["category"] == "tech" for i in ideas)


@pytest.mark.anyio
async def test_get_idea(client, auth_headers):
    created = await client.post("/api/v1/ideas", json={"title": "Fetch Me"}, headers=auth_headers)
    idea_id = created.json()["id"]

    response = await client.get(f"/api/v1/ideas/{idea_id}", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["title"] == "Fetch Me"


@pytest.mark.anyio
async def test_get_nonexistent_idea(client, auth_headers):
    response = await client.get("/api/v1/ideas/999999", headers=auth_headers)
    assert response.status_code == 404


@pytest.mark.anyio
async def test_update_idea(client, auth_headers):
    created = await client.post("/api/v1/ideas", json={"title": "Original"}, headers=auth_headers)
    idea_id = created.json()["id"]

    response = await client.put(
        f"/api/v1/ideas/{idea_id}",
        json={"title": "Updated"},
        headers=auth_headers,
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Updated"


@pytest.mark.anyio
async def test_update_partial(client, auth_headers):
    created = await client.post(
        "/api/v1/ideas",
        json={"title": "Keep This Title", "description": "Old description"},
        headers=auth_headers,
    )
    idea_id = created.json()["id"]

    response = await client.put(
        f"/api/v1/ideas/{idea_id}",
        json={"description": "New description"},
        headers=auth_headers,
    )
    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Keep This Title"
    assert body["description"] == "New description"


@pytest.mark.anyio
async def test_delete_idea(client, auth_headers):
    created = await client.post("/api/v1/ideas", json={"title": "Delete Me"}, headers=auth_headers)
    idea_id = created.json()["id"]

    delete_response = await client.delete(f"/api/v1/ideas/{idea_id}", headers=auth_headers)
    assert delete_response.status_code == 204

    get_response = await client.get(f"/api/v1/ideas/{idea_id}", headers=auth_headers)
    assert get_response.status_code == 404


@pytest.mark.anyio
async def test_health_check(client):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
