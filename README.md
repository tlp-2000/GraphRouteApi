# Graph Route API

API REST para cadastrar vértices e conexões e calcular o menor caminho entre dois pontos usando o algoritmo de Dijkstra.

## Requisitos

- Python `>=3.13` (exceto `3.14.1`)
- [Poetry](https://python-poetry.org/)

## Instalação e execução

Na raiz do projeto:

```bash
poetry install
poetry run uvicorn graph_route_api.main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`. A documentação interativa do Swagger está em `http://127.0.0.1:8000/docs`.

## Endpoints

| Método | Rota | Descrição |
| --- | --- | --- |
| `GET` | `/` | Verifica se a API está online |
| `POST` | `/vertice` | Cria um vértice |
| `POST` | `/aresta` | Cria uma conexão não direcionada com peso |
| `GET` | `/menor-caminho` | Calcula o menor caminho entre origem e destino |

### Exemplos

Crie um vértice (PowerShell):

```powershell
curl.exe -X POST http://127.0.0.1:8000/vertice -H "Content-Type: application/json" -d '{"name":"Fortaleza"}'
```

Crie uma conexão:

```powershell
curl.exe -X POST http://127.0.0.1:8000/aresta -H "Content-Type: application/json" -d '{"origem":"Fortaleza","destino":"Caucaia","peso":10}'
```

Consulte o menor caminho:

```powershell
curl.exe "http://127.0.0.1:8000/menor-caminho?origem=Fortaleza&destino=Caucaia"
```

Resposta:

```json
{
  "origem": "Fortaleza",
  "destino": "Caucaia",
  "caminho": ["Fortaleza", "Caucaia"],
  "distancia": 10
}
```

As conexões são bidirecionais. Ao criar uma conexão, vértices ainda não cadastrados são adicionados automaticamente. Pesos negativos, vértices inexistentes e pares sem caminho retornam erros HTTP.

> Os dados ficam em memória e são perdidos quando a aplicação é reiniciada.

## Testes

Execute a suíte de testes com:

```bash
poetry run pytest -v
```