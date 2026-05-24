# Exercício 10.4 - API RESTful com FastAPI, Docker, Azure e CI/CD

## Descrição

Este projeto implementa uma API RESTful utilizando FastAPI.

A aplicação foi containerizada com Docker, testada localmente, publicada no Docker Hub e hospedada na Azure App Service.

Também foi configurado um pipeline de CI/CD com GitHub Actions para realizar o build da imagem Docker, enviar a imagem para o Docker Hub e fazer o deploy automático na Azure.

## Tecnologias utilizadas

- Python
- FastAPI
- Uvicorn
- Docker
- Docker Hub
- Azure App Service
- GitHub Actions
- Postman

## Link da aplicação

https://fastapi-restful-104-container-d3etdtcwafgzf2ht.canadacentral-01.azurewebsites.net/

## Documentação da API

https://fastapi-restful-104-container-d3etdtcwafgzf2ht.canadacentral-01.azurewebsites.net/docs

## Repositório

https://github.com/Felipenar-x/Exercicio10.4

## Imagem Docker Hub

```txt
felipenar/fastapi-restful:latest
```

## Rotas da API

### GET /

Retorna uma mensagem informando que a API está funcionando.

Exemplo de resposta:

```json
{
  "mensagem": "API RESTful FastAPI funcionando"
}
```

---

### GET /tarefas

Lista todas as tarefas cadastradas.

Exemplo de resposta:

```json
[
  {
    "id": 1,
    "titulo": "Estudar FastAPI",
    "concluida": false
  },
  {
    "id": 2,
    "titulo": "Testar com Postman",
    "concluida": true
  }
]
```

---

### GET /tarefas/{tarefa_id}

Busca uma tarefa pelo ID.

Exemplo:

```txt
GET /tarefas/1
```

---

### POST /tarefas

Cria uma nova tarefa.

Exemplo de body:

```json
{
  "titulo": "Nova tarefa",
  "concluida": false
}
```

---

### PUT /tarefas/{tarefa_id}

Atualiza uma tarefa existente.

Exemplo:

```txt
PUT /tarefas/1
```

Exemplo de body:

```json
{
  "titulo": "Tarefa atualizada",
  "concluida": true
}
```

---

### DELETE /tarefas/{tarefa_id}

Remove uma tarefa pelo ID.

Exemplo:

```txt
DELETE /tarefas/1
```

## Como rodar localmente

### 1. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 2. Rodar a aplicação

```bash
uvicorn main:app --reload
```

A aplicação estará disponível em:

```txt
http://localhost:8000
```

A documentação estará disponível em:

```txt
http://localhost:8000/docs
```

## Como rodar com Docker

### 1. Criar a imagem Docker

```bash
docker build -t fastapi-restful .
```

### 2. Rodar o container

```bash
docker run -d --name fastapi-restful -p 8000:8000 fastapi-restful
```

### 3. Verificar se o container está rodando

```bash
docker ps
```

### 4. Acessar a API

```txt
http://localhost:8000
```

## Deploy na Azure

A aplicação foi hospedada na Azure utilizando App Service com container Docker.

Imagem utilizada:

```txt
felipenar/fastapi-restful:latest
```

URL da aplicação:

```txt
https://fastapi-restful-104-container-d3etdtcwafgzf2ht.canadacentral-01.azurewebsites.net/
```

## CI/CD

O projeto utiliza GitHub Actions para automatizar o processo de build e deploy.

Fluxo do pipeline:

1. O código é enviado para o GitHub.
2. O GitHub Actions executa o build da imagem Docker.
3. A imagem é enviada para o Docker Hub.
4. O deploy é realizado automaticamente na Azure App Service.

## Testes com Postman

A API foi testada com Postman utilizando as rotas:

```txt
GET /
GET /tarefas
GET /tarefas/1
POST /tarefas
PUT /tarefas/1
DELETE /tarefas/1
```

## Entregáveis

- Link da aplicação na Azure
- Link do repositório GitHub
- Collection do Postman
- Prints dos testes locais
- Prints do Docker funcionando
- Prints do App Service na Azure
- Prints do pipeline CI/CD no GitHub Actions