def test_home_page_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_page_contains_title(client):
    response = client.get("/")
    assert b"Plantilla lista para iniciar tu WebApp" in response.data
