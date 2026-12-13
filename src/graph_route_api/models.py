from pydantic import BaseModel

# Modelo para representar um vértice do grafo.
# O FastAPI usa esse modelo para validar os dados enviados na requisição.
class Vertice(BaseModel):
    name: str


# Modelo para representar uma aresta do grafo.
# Cada aresta tem uma origem, um destino e um peso.
class Aresta(BaseModel):
    origem: str
    destino: str
    peso: int