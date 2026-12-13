# Importando bibliotecas para manipulação e visualização de grafos (embora não totalmente usadas aqui)
import networkx as nx
import matplotlib.pyplot as plt


# A classe Graph representa um conjunto de pontos (vértices) e as conexões entre eles (arestas)
class Graph:
    def __init__(self):
        # O grafo é guardado como um dicionário de dicionários
        # Ex: {'Cidade A': {'Cidade B': 10}} significa que de A para B a distância é 10
        self.graph = {}


    def adicionar_vertice(self, vertice):
        # Adiciona um novo ponto (como uma cidade) ao nosso mapa
        if vertice not in self.graph:
            self.graph[vertice] = {}

        else :
            return False  # Retorna False se o vértice já existir

        return self.graph


    def adicionar_aresta(self, origem, destino, peso):
        # Cria uma conexão (estrada) entre dois pontos com um peso (distância/tempo)
        # Se os pontos não existirem, eles são criados primeiro

        if peso < 0:
            raise ValueError("Peso não pode ser negativo. Por favor, insira um valor válido.")
        
        if origem not in self.graph:
            self.adicionar_vertice(origem)

        if destino not in self.graph:
            self.adicionar_vertice(destino)

        # Como é um grafo não direcionado, a estrada vai e volta com o mesmo peso
        self.graph[origem][destino] = peso 
        self.graph[destino][origem] = peso


    def visualizar_vizinhos(self, vertice):
        # Mostra quais cidades estão conectadas diretamente a uma cidade específica
        if vertice in self.graph:
            for vizinho, peso in self.graph[vertice].items():
                print(f"Vizinho: {vizinho}, Peso: {peso}")

        else:
            print(f"Vértice {vertice} não encontrado no grafo.")


    def visualizar_grafo(self):
      """Exibe a estrutura completa do dicionário."""
      """Exibe a estrutura completa do mapa (quem se conecta com quem)."""
      print("\n--- Estrutura Atual do Grafo ---")

      for vertice, conexoes in self.graph.items():
          print(f"Vertice: {vertice} -> Conexoes: {conexoes}")

      print("--------------------------------\n")
        

    
    def inicializar_distancia(self, origem):
        # Define a distância inicial de todas as cidades como "infinito"
        # Exceto a cidade de origem, que a distância para ela mesma é 0
        distancia = {vertice:float('inf') for vertice in self.graph}
        distancia[origem] = 0
        return distancia

    
    def relaxar(self, origem, vizinho, peso, distancia):
        # Tenta encontrar um atalho: se a distância atual até o vizinho for maior do que
        # vir pela 'origem', atualizamos para o novo caminho mais curto.
        if distancia[origem] + peso < distancia[vizinho]:
            distancia[vizinho] = distancia[origem] + peso
            return True

        return False

    
    def menor_distancia_nao_visitada(self, distancias, visitados):
        # Busca entre as cidades que ainda não finalizamos aquela que tem a menor distância acumulada
        menor_distancia = float('inf')
        vertice_mais_proximo = None

        for vertice, distancia in distancias.items():
            if vertice not in visitados and distancia < menor_distancia:
                menor_distancia = distancia
                vertice_mais_proximo = vertice

        return vertice_mais_proximo 


    def inicializar_predecessores(self):
        # Cria um registro para saber "de onde viemos" para chegar em cada cidade
        predecessores = {vertice: None for vertice in self.graph}
        return predecessores



    def dijkstra(self, origem):
        if origem not in self.graph:
            raise ValueError(f"Vértice {origem} não encontrado no grafo.")

        # O algoritmo principal: encontra o caminho mais curto da origem para todos os outros pontos
        distancias = self.inicializar_distancia(origem)
        predecessores = self.inicializar_predecessores()
        visitados = set()
        
        while len(visitados) < len(self.graph):
            # Pega a cidade mais próxima ainda não visitada
            vertice_atual = self.menor_distancia_nao_visitada(distancias, visitados)
            if vertice_atual is None:
                break
            
            visitados.add(vertice_atual)
            
            # Checa todos os vizinhos dessa cidade para ver se encontramos caminhos melhores
            for vizinho, peso in self.graph[vertice_atual].items():
                if vizinho not in visitados:
                    if self.relaxar(vertice_atual, vizinho, peso, distancias):
                        predecessores[vizinho] = vertice_atual
        return distancias, predecessores
            

            
    def reconstruir_caminho(self, origem, destino, predecessores):
        # Depois de rodar o Dijkstra, usamos os "predecessores" para montar a lista do caminho
        caminho = []
        vertice_atual = destino
        
        # Vai voltando do destino até chegar na origem
        while vertice_atual is not None:
            caminho.append(vertice_atual)
            vertice_atual = predecessores[vertice_atual] 
            
        caminho.reverse()
        
        if caminho[0] == origem:
             return caminho
        else:
            return None 


# --- Testando o código ---
mapa = Graph()
mapa.adicionar_vertice("Fortaleza")
mapa.adicionar_vertice("Mossoró")
# Cria uma estrada de 5km entre Fortaleza e Mossoró
mapa.adicionar_aresta("Fortaleza","Mossoró",5)
visualizar = mapa.visualizar_grafo()
print(visualizar)
print()
vizinho = mapa.visualizar_vizinhos("Fortaleza")
print(vizinho)
print()
inicializar = mapa.inicializar_distancia("Fortaleza")
print(inicializar)
print()
relaxar = mapa.relaxar("Fortaleza", "Mossoró", 5, inicializar)
print(relaxar)
print()
predecessores = mapa.inicializar_predecessores()
print(predecessores)

print()
resultado = dijkstra_resultado = mapa.dijkstra("Fortaleza")
print(resultado)