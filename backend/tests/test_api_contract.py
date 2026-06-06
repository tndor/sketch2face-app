from fastapi.testclient import TestClient

from app.main import app


def test_health_contract():
    client = TestClient(app)
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert {"status", "device", "model_ready", "loaded_gallery_count", "galleries"}.issubset(data.keys())


def test_galleries_contract():
    client = TestClient(app)
    response = client.get("/api/galleries")
    assert response.status_code == 200
    data = response.json()
    assert data["default_gallery"] == "fei_controlled_orientation_13"
    gallery_ids = {gallery["id"] for gallery in data["galleries"]}
    assert "fei_controlled_orientation_13" in gallery_ids
    assert "fei_centralized" in gallery_ids


def test_samples_without_model():
    client = TestClient(app)
    response = client.get("/api/samples")
    assert response.status_code == 404


def test_assets_unsupported_gallery():
    client = TestClient(app)
    response = client.get("/api/assets/nonexistent/gallery/test.png")
    assert response.status_code == 400


def test_retrieve_without_model():
    client = TestClient(app)
    response = client.post("/api/retrieve")
    assert response.status_code == 422


def test_runtime_query_nonexistent():
    client = TestClient(app)
    response = client.get("/api/runtime/queries/nonexistent.png")
    assert response.status_code == 404


def test_health_has_loaded_gallery_count():
    client = TestClient(app)
    response = client.get("/api/health")
    data = response.json()
    assert isinstance(data["loaded_gallery_count"], int)
