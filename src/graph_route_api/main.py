from fastapi import FastAPI
from fastapi import HTTPException
from fastapi import status
from .models import Vertice, Aresta
from .graph import Graph

# Cria a aplicação FastAPI. Ela é o "motor" da API.
app = FastAPI(
    title="Graph Route API",
    version="1.0",
    description="API para cálculo de caminhos mínimos utilizando Dijkstra"
)

# Cria o grafo que vai armazenar os vértices e arestas da aplicação.
mapa = Graph()


@app.get("/")
def route():
    """Endpoint simples para verificar se a API está online."""
    return {
        "status": "online",
        "api": "Graph Route API",
        "version": "1.0"
    }


@app.post("/vertice", status_code=status.HTTP_201_CREATED)
def criar_vertice(vertice: Vertice):
    """Cria um novo vértice no grafo."""
    # Evita criar dois vértices com o mesmo nome.
    if vertice.name in mapa.graph:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Vértice já existe no grafo")

    # Adiciona o vértice ao grafo.
    mapa.adicionar_vertice(vertice.name)

    return {
        "mensagem": "Vértice criado com sucesso",
        "vertice_name": vertice.name
    }


@app.post("/aresta", status_code=status.HTTP_201_CREATED)
def criar_aresta(aresta: Aresta):
    """Cria uma conexão entre dois vértices com um peso."""
    # O peso não pode ser negativo, porque isso não faz sentido neste tipo de cálculo.
    if aresta.peso < 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Peso da aresta não pode ser negativo")

    # Não faz sentido ligar um vértice a ele mesmo.
    if aresta.origem == aresta.destino:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Origem e destino não podem ser iguais")

    # Adiciona a aresta ao grafo.
    mapa.adicionar_aresta(aresta.origem, aresta.destino, aresta.peso)

    return {
        "mensagem": "Aresta criada com sucesso",
        "origem": aresta.origem,
        "destino": aresta.destino,
        "peso": aresta.peso
    }


@app.get("/menor-caminho", status_code=status.HTTP_200_OK)
def menor_caminho(origem: str, destino: str):
    """Calcula o menor caminho entre dois vértices usando Dijkstra."""
    # Garante que os vértices informados existem no grafo.
    if origem not in mapa.graph:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vértice {origem} não encontrado no grafo."
        )

    if destino not in mapa.graph:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Vértice {destino} não encontrado no grafo."
        )

    # Não faz sentido calcular caminho de um vértice para ele mesmo.
    if origem == destino:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Origem e destino não podem ser iguais")

    # Calcula as distâncias mínimas a partir da origem.
    distancias, predecessores = mapa.dijkstra(origem)

    # Reconstrói o caminho até o destino.
    caminho = mapa.reconstruir_caminho(origem, destino, predecessores)

    # Se não existir caminho, retorna erro 404.
    if caminho is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Não existe caminho entre a origem e o destino")

    return {
        "origem": origem,
        "destino": destino,
        "caminho": caminho,
        "distancia": distancias[destino]
    }
