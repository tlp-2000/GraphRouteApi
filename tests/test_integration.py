import pytest
from fastapi.testclient import TestClient
from graph_route_api.main import app, mapa


client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_graph():
    # Arrange: limpa o grafo antes de cada teste para evitar interferência entre cenários.
    mapa.graph.clear()


def test_route():
    # Act: consulta a rota principal da API.
    response = client.get("/")

    # Assert: verifica que o serviço está online e retorna sucesso.
    assert response.status_code == 200
    assert response.json()["status"] == "online"

    

def test_create_vertex():
    # Act: envia uma requisição para criar um novo vértice.
    response = client.post("/vertice", json={"name": "Fortaleza"})

    # Assert: confirma o status de criação e a mensagem retornada.
    assert response.status_code == 201
    assert response.json()["mensagem"] == "Vértice criado com sucesso"




def test_create_vertex_duplicate():
    # Arrange: cria o vértice antes da tentativa duplicada.
    client.post("/vertice", json={"name": "Goias"})

    # Act: tenta criar novamente o mesmo vértice.
    response = client.post("/vertice", json={"name": "Goias"})

    # Assert: espera conflito e a mensagem informando que o vértice já existe.
    assert response.status_code == 400
    assert response.json()["detail"] == "Vértice já existe no grafo"


def test_create_edge_negative_weight():
    # Act: tenta criar uma aresta com peso negativo.
    response = client.post("/aresta", json={"origem": "Fortaleza", "destino": "Goias", "peso": -5})

    # Assert: verifica que a API rejeita o peso inválido.
    assert response.status_code == 400
    assert response.json()["detail"] == "Peso da aresta não pode ser negativo"


def test_create_edge():
    # Act: cria uma aresta entre dois vértices existentes.
    response = client.post("/aresta", json={"origem": "Fortaleza", "destino" : "Caucaia", "peso": 10})

    # Assert: confirma que a aresta foi criada com sucesso.
    assert response.status_code == 201
    assert response.json()["mensagem"] == "Aresta criada com sucesso"


def test_create_edge_same_origin_destination():
    # Act: tenta criar um loop cujo origem e destino são iguais.
    response = client.post("/aresta", json={"origem": "Fortaleza", "destino" : "Fortaleza", "peso": 10})

    # Assert: espera rejeição da aresta com os vértices repetidos.
    assert response.status_code == 400
    assert response.json()["detail"] == "Origem e destino não podem ser iguais"

def test_shortest_path():
    # Arrange: cria uma aresta entre Fortaleza e Caucaia.
    client.post(
        "/aresta",
        json={"origem": "Fortaleza", "destino": "Caucaia", "peso": 10},
    )

    # Act: consulta o menor caminho entre os dois vértices.
    response = client.get(
        "/menor-caminho",
        params={"origem": "Fortaleza", "destino": "Caucaia"},
    )

    # Assert: verifica o caminho direto e a distância calculada.
    assert response.status_code == 200
    assert response.json()["caminho"] == ["Fortaleza", "Caucaia"]
    assert response.json()["distancia"] == 10

def test_origin_not_found():
    # Act: busca um caminho cuja origem não existe no grafo.
    response = client.get(
        "/menor-caminho", params = {"origem": "Inexistente", "destino": "Caucaia"},
    )
    
    # Assert: confirma que a origem ausente gera erro 404.
    assert response.status_code == 404
    assert response.json()["detail"] == "Vértice Inexistente não encontrado no grafo."


def test_destination_not_found():
    # Arrange: cria apenas o vértice de origem.
    client.post("/vertice", json={"name": "Fortaleza"})

    # Act: busca um caminho cujo destino não existe no grafo.
    response = client.get(
        "/menor-caminho", params = {"origem": "Fortaleza", "destino": "Inexistente"},
    )
    
    # Assert: confirma que o destino ausente gera erro 404.
    assert response.status_code == 404
    assert response.json()["detail"] == "Vértice Inexistente não encontrado no grafo."




def test_destination_unavailable():
    # Arrange: cria dois vértices isolados no grafo.
    client.post("/vertice", json={"name": "OrigemIsolada"})
    client.post("/vertice", json={"name": "DestinoIsolado"})

    # Act: tenta encontrar um caminho entre os vértices isolados.
    response = client.get(
        "/menor-caminho",
        params={"origem": "OrigemIsolada", "destino": "DestinoIsolado"},
    )

    # Assert: verifica que a API informa que não existe caminho disponível.
    assert response.status_code == 404
    assert response.json()["detail"] == "Não existe caminho entre a origem e o destino"


def test_destination_origin_equal():
    # Arrange: cria o vértice que será usado como origem e destino.
    client.post("/vertice", json={"name": "SP"})

    # Act: consulta o menor caminho de SP para ele mesmo.
    response = client.get(
        "/menor-caminho",
        params={"origem": "SP", "destino": "SP"},
    )

    # Assert: confirma que a API rejeita origem e destino iguais.
    assert response.status_code == 400
    assert response.json()["detail"] == "Origem e destino não podem ser iguais"