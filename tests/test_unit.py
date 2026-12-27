import graph_route_api.graph as graph_module
import pytest


def test_adicionar_vertice():
    # Arrange e act: cria um grafo vazio e adiciona um vértice pela primeira vez.
    grafo = graph_module.Graph()

    # Assert: confirma a inclusão e rejeição de uma nova tentativa com o mesmo nome.
    assert grafo.adicionar_vertice("Fortaleza") == {"Fortaleza": {}}
    assert grafo.adicionar_vertice("Fortaleza") is False


def test_adicionar_aresta_bidirecional():
    # Arrange: cria o grafo e registra os dois vértices da aresta.
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")

    # Act: adiciona uma aresta com peso entre os vértices.
    grafo.adicionar_aresta("Fortaleza", "Caucaia", 15)

    # Assert: verifica que o peso é registrado nos dois sentidos.
    assert grafo.graph["Fortaleza"]["Caucaia"] == 15
    assert grafo.graph["Caucaia"]["Fortaleza"] == 15


def test_adicionar_aresta_rejeita_peso_negativo():
    # Arrange: prepara os vértices antes da tentativa com peso inválido.
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Sp")
    grafo.adicionar_vertice("Rj")

    # Act e assert: espera uma exceção ao tentar adicionar peso negativo.
    with pytest.raises(ValueError):
        grafo.adicionar_aresta("Sp", "Rj", -5)
    
    # Assert: confirma que a aresta não foi criada em nenhum sentido.
    assert "Rj" not in grafo.graph['Sp' ]
    assert "Sp" not in grafo.graph["Rj"]


def test_adicionar_vertices_inexistente():
    # Arrange e act: cria os vértices automaticamente ao adicionar uma aresta.
    grafo = graph_module.Graph()

    grafo.adicionar_aresta("Fortaleza", "Belo Horizonte", 20)

    # Assert: verifica que ambos os vértices e a conexão bidirecional foram criados.
    assert "Fortaleza" in grafo.graph
    assert "Belo Horizonte" in grafo.graph
    assert grafo.graph["Fortaleza"]["Belo Horizonte"] == 20
    assert grafo.graph["Belo Horizonte"]["Fortaleza"] == 20
    


def test_dijkstra_origem_inexistente():
    # Arrange e act: tenta executar o Dijkstra sem adicionar o vértice de origem.
    grafo = graph_module.Graph()

    # Assert: espera que uma origem inexistente seja rejeitada.
    with pytest.raises(ValueError):
        grafo.dijkstra("Fortaleza")



def test_dijkstra_vertice_inalcancavel():
    # Arrange: cria um vértice isolado além dos vértices conectados.
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Sobral")

    # Act: conecta apenas Fortaleza e Caucaia e calcula as distâncias.
    grafo.adicionar_aresta("Fortaleza", "Caucaia", 15)

    distancias, _ = grafo.dijkstra("Fortaleza")

    # Assert: confirma distância finita para Caucaia e infinita para Sobral.
    assert distancias == {"Fortaleza": 0, "Caucaia": 15, "Sobral": float('inf')}


def test_dijkstra_escolhe_menor_caminho():
    # Arrange: monta um grafo com dois caminhos possíveis até Caucaia.
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Maracanau")

    # Act: adiciona as arestas e executa o Dijkstra pela origem.
    grafo.adicionar_aresta("Fortaleza", "Caucaia", 20)
    grafo.adicionar_aresta("Fortaleza", "Maracanau", 5)
    grafo.adicionar_aresta("Maracanau", "Caucaia", 7)

    distancias, _ = grafo.dijkstra("Fortaleza")

    # Assert: verifica que o menor caminho usa Maracanau e custa 12.
    assert distancias == {"Fortaleza": 0, "Maracanau": 5, "Caucaia": 12}



def test_recostruir_caminho():
    # Arrange: cria um grafo com alternativa mais curta até Caucaia.
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Maracanau")

    # Act: adiciona as arestas e calcula os predecessores pelo Dijkstra.
    grafo.adicionar_aresta("Fortaleza", "Caucaia", 20)
    grafo.adicionar_aresta("Fortaleza", "Maracanau", 5)
    grafo.adicionar_aresta("Maracanau", "Caucaia", 7)

    distancias, predecessores = grafo.dijkstra("Fortaleza")

    # Assert: reconstrói o caminho esperado e confirma a distância mínima.
    assert grafo.reconstruir_caminho("Fortaleza", "Caucaia", predecessores) == ["Fortaleza", "Maracanau", "Caucaia"]
    assert distancias["Caucaia"] == 12



def test_reconstruir_caminho_inexistente():
    # Arrange: cria uma origem, um destino conectado e um destino isolado.
    grafo = graph_module.Graph()
    grafo.adicionar_vertice("Fortaleza")
    grafo.adicionar_vertice("Caucaia")
    grafo.adicionar_vertice("Sobral")
    
    # Act: conecta Fortaleza a Caucaia e calcula os predecessores.
    grafo.adicionar_aresta("Fortaleza", "Caucaia", 15)
    distancias, predecessores = grafo.dijkstra("Fortaleza")

    # Assert: confirma que não há caminho reconstruído para Sobral.
    assert grafo.reconstruir_caminho("Fortaleza", "Sobral", predecessores) is None
    