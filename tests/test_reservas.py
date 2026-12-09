HEADERS = {"Authorization": "Bearer tok_lh_7Qm2pX9v"}


def test_listar_reservas_la_huerta(client):
    resp = client.get("/api/locales/101/reservas", params={"fecha": "2026-11-20"}, headers=HEADERS)
    assert resp.status_code == 200
    data = resp.json()
    assert data["local"] == "La Huerta"
    assert data["fecha"] == "2026-11-20"
    assert data["total_reservas"] == len(data["reservas"])
    for r in data["reservas"]:
        assert set(r) >= {"id", "hora", "personas", "estado", "total", "contacto", "comensales"}


def test_sin_token_devuelve_401(client):
    resp = client.get("/api/locales/101/reservas", params={"fecha": "2026-11-20"})
    assert resp.status_code == 401


def test_token_invalido_devuelve_401(client):
    resp = client.get(
        "/api/locales/101/reservas",
        params={"fecha": "2026-11-20"},
        headers={"Authorization": "Bearer tok_que_no_existe"},
    )
    assert resp.status_code == 401
