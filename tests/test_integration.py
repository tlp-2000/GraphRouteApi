import pytest
from fastapi.testclient import TestClient
from graph_route_api.main import app, mapa


client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_graph():
    mapa.graph.clear()


def test_route():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "online"

    

def test_create_vertex():
    response = client.post("/vertice", json={"name": "Fortaleza"})

    assert response.status_code == 201
    assert response.json()["mensagem"] == "Vértice criado com sucesso"




def test_create_vertex_duplicate():
    client.post("/vertice", json={"name": "Goias"})
    response = client.post("/vertice", json={"name": "Goias"})

    assert response.status_code == 400
    assert response.json()["detail"] == "Vértice já existe no grafo"





def test_create_edge_negative_weight():
    response = client.post("/aresta", json={"origem": "Fortaleza", "destino": "Goias", "peso": -5})

    assert response.status_code == 400
    assert response.json()["detail"] == "Peso da aresta não pode ser negativo"


def test_create_edge():
    response = client.post("/aresta", json={"origem": "Fortaleza", "destino" : "Caucaia", "peso": 10})

    assert response.status_code == 201
    assert response.json()["mensagem"] == "Aresta criada com sucesso"


def test_create_edge_same_origin_destination():
    response = client.post("/aresta", json={"origem": "Fortaleza", "destino" : "Fortaleza", "peso": 10})

    assert response.status_code == 400
    assert response.json()["detail"] == "Origem e destino não podem ser iguais"

def test_shortest_path():
    client.post(
        "/aresta",
        json={"origem": "Fortaleza", "destino": "Caucaia", "peso": 10},
    )

    response = client.get(
        "/menor-caminho",
        params={"origem": "Fortaleza", "destino": "Caucaia"},
    )

    assert response.status_code == 200
    assert response.json()["caminho"] == ["Fortaleza", "Caucaia"]
    assert response.json()["distancia"] == 10

def test_origin_not_found():
    response = client.get(
        "/menor-caminho", params = {"origem": "Inexistente", "destino": "Caucaia"},
    )
    
    assert response.status_code == 404
    assert response.json()["detail"] == "Vértice Inexistente não encontrado no grafo."


def test_destination_not_found():
    client.post("/vertice", json={"name": "Fortaleza"})

    response = client.get(
        "/menor-caminho", params = {"origem": "Fortaleza", "destino": "Inexistente"},
    )
    
    assert response.status_code == 404
    assert response.json()["detail"] == "Vértice Inexistente não encontrado no grafo."




def test_destination_unavailable():
    client.post("/vertice", json={"name": "OrigemIsolada"})
    client.post("/vertice", json={"name": "DestinoIsolado"})

    response = client.get(
        "/menor-caminho",
        params={"origem": "OrigemIsolada", "destino": "DestinoIsolado"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Não existe caminho entre a origem e o destino"


def test_destination_origin_equal():
    client.post("/vertice", json={"name": "SP"})

    response = client.get(
        "/menor-caminho",
        params={"origem": "SP", "destino": "SP"},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Origem e destino não podem ser iguais"