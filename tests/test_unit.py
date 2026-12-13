import graph_route_api.graph as graph_module
import pytest


def test_adicionar_vertice():
    grafo = graph_module.Graph()

    assert grafo.adicionar_vertice("Fortaleza") == {"Fortaleza": {}}
    assert grafo.adicionar_vertice("Fortaleza") is False


def test_adicionar_aresta_bidirecional():
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")

    grafo.adicionar_aresta("Fortaleza", "Caucaia", 15)

    assert grafo.graph["Fortaleza"]["Caucaia"] == 15
    assert grafo.graph["Caucaia"]["Fortaleza"] == 15


def test_adicionar_aresta_rejeita_peso_negativo():
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Sp")
    grafo.adicionar_vertice("Rj")

    with pytest.raises(ValueError):
        grafo.adicionar_aresta("Sp", "Rj", -5)
    
    assert "Rj" not in grafo.graph['Sp' ]
    assert "Sp" not in grafo.graph["Rj"]


def test_adicionar_vertices_inexistente():
    grafo = graph_module.Graph()

    grafo.adicionar_aresta("Fortaleza", "Belo Horizonte", 20)

    assert "Fortaleza" in grafo.graph
    assert "Belo Horizonte" in grafo.graph
    assert grafo.graph["Fortaleza"]["Belo Horizonte"] == 20
    assert grafo.graph["Belo Horizonte"]["Fortaleza"] == 20
    

'''
O teste deverá:
- Criar um grafo vazio.
- Executar dijkstra("Fortaleza").
- Verificar se ocorre ValueError usando pytest.raises().
'''
def test_dijkstra_origem_inexistente():
    grafo = graph_module.Graph()
    with pytest.raises(ValueError):
        grafo.dijkstra("Fortaleza")



def test_dijkstra_vertice_inalcancavel():
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Sobral")

    grafo.adicionar_aresta("Fortaleza", "Caucaia", 15)

    distancias, _ = grafo.dijkstra("Fortaleza")
    assert distancias == {"Fortaleza": 0, "Caucaia": 15, "Sobral": float('inf')}


def test_dijkstra_escolhe_menor_caminho():
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Maracanau")

    grafo.adicionar_aresta("Fortaleza", "Caucaia", 20)
    grafo.adicionar_aresta("Fortaleza", "Maracanau", 5)
    grafo.adicionar_aresta("Maracanau", "Caucaia", 7)

    distancias, _ = grafo.dijkstra("Fortaleza")
    assert distancias == {"Fortaleza": 0, "Maracanau": 5, "Caucaia": 12}



def test_recostruir_caminho():
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Maracanau")

    grafo.adicionar_aresta("Fortaleza", "Caucaia", 20)
    grafo.adicionar_aresta("Fortaleza", "Maracanau", 5)
    grafo.adicionar_aresta("Maracanau", "Caucaia", 7)

    distancias, predecessores = grafo.dijkstra("Fortaleza")
    assert grafo.reconstruir_caminho("Fortaleza", "Caucaia", predecessores) == ["Fortaleza", "Maracanau", "Caucaia"]
    assert distancias["Caucaia"] == 12



def test_reconstruir_caminho_inexistente():
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Sobral")
    
    grafo.adicionar_aresta("Fortaleza", "Caucaia", 15)
    distancias, predecessores = grafo.dijkstra("Fortaleza")

    assert grafo.reconstruir_caminho("Fortaleza", "Sobral", predecessores) is None
    