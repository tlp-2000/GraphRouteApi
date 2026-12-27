# Graph Route API

API desenvolvida em Python com FastAPI para modelagem de grafos ponderados e cálculo de caminhos mínimos entre cidades utilizando o algoritmo de Dijkstra.

Este projeto foi desenvolvido com o objetivo de consolidar os conhecimentos adquiridos na disciplina de Algoritmos em Grafos, aplicando conceitos teóricos em uma solução prática. Além disso, o projeto serviu para praticar o desenvolvimento de APIs REST com Python e FastAPI.

## Conceitos de Grafos aplicados

- Grafos ponderados
- Grafos não direcionados
- Lista de adjacência
- Algoritmo de Dijkstra
- Relaxamento de arestas
- Reconstrução do caminho mínimo

## Tecnologias Utilizadas

- Python 3.13
- FastAPI
- Pydantic
- Uvicorn
- Poetry

## Estrutura do Projeto

```text
graph-route-api/
│
├── main.py        # Endpoints da API
├── graph.py       # Estrutura do grafo e algoritmo de Dijkstra
├── models.py      # Modelos Pydantic
└── pyproject.toml
```

## Funcionalidades

- Criar vértices.
- Criar arestas ponderadas.
- Calcular o menor caminho entre dois vértices.
- Reconstruir o caminho encontrado.
- Validar entradas inválidas.
- Retornar respostas em formato JSON.

## Como executar

1. Entre na pasta do projeto:

```bash
cd src/graph_route_api
```

2. Instale as dependências:

```bash
poetry install
```

3. Inicie a API:

```bash
poetry run uvicorn main:app --reload
```

4. Acesse a documentação interativa em:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## Exemplos de requisição

### Criar um vértice

```bash
curl -X POST "http://127.0.0.1:8000/vertice" \
  -H "Content-Type: application/json" \
  -d '{"name": "Fortaleza"}'
```

### Criar uma aresta

```bash
curl -X POST "http://127.0.0.1:8000/aresta" \
  -H "Content-Type: application/json" \
  -d '{"origem": "Fortaleza", "destino": "Mossoró", "peso": 5}'
```

### Consultar o menor caminho

```bash
curl "http://127.0.0.1:8000/menor-caminho?origem=Fortaleza&destino=Mossoró"
```

## Exemplos de resposta

### Resposta ao criar um vértice

```json
{
  "mensagem": "Vértice criado com sucesso",
  "vertice_name": "Fortaleza"
}
```

### Resposta ao criar uma aresta

```json
{
  "mensagem": "Aresta criada com sucesso",
  "origem": "Fortaleza",
  "destino": "Mossoró",
  "peso": 5
}
```

### Resposta ao calcular o menor caminho

```json
{
  "origem": "Fortaleza",
  "destino": "Mossoró",
  "caminho": ["Fortaleza", "Mossoró"],
  "distancia": 5
}
```

## Algoritmo utilizado

A API utiliza o algoritmo de Dijkstra para encontrar o menor caminho entre dois vértices em um grafo ponderado e não direcionado. O processo consiste em:

- inicializar as distâncias com valor infinito;
- marcar a origem com distância zero;
- selecionar o vértice com menor distância ainda não visitado;
- relaxar as arestas para encontrar caminhos mais curtos;
- reconstruir o caminho a partir dos predecessores.

Esse algoritmo é ideal para problemas em que todos os pesos das arestas são não negativos.

## Uso de IA generativa

A inteligência artificial generativa auxiliou no desenvolvimento deste projeto, contribuindo na correção de erros, na definição e implementação das funcionalidades e na elaboração e execução de testes.

## Autor

Desenvolvido por Thiago.

