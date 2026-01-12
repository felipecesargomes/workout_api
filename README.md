# Workout API

API para gerenciamento de atletas, categorias e centros de treinamento.

## Como Rodar a API

### Opção 1: Com Docker (Recomendado)

```bash
docker-compose up
```

A API estará disponível em: http://localhost:8000

### Opção 2: Sem Docker

1. Ativar o ambiente virtual:
```bash
# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

2. Instalar dependências:
```bash
pip install -r requirements.txt
```

3. Criar as tabelas do banco de dados:
```bash
python create_tables.py
```

4. Rodar a API:
```bash
uvicorn app.main:app --reload
```

A API estará disponível em: http://127.0.0.1:8000

## Documentação

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Rotas Disponíveis

### Atletas (`/atletas`)

- **GET** `/atletas` - Listar todos os atletas
- **GET** `/atletas/{id}` - Buscar atleta por ID
- **POST** `/atletas` - Criar novo atleta
- **PATCH** `/atletas/{id}` - Atualizar atleta
- **DELETE** `/atletas/{id}` - Deletar atleta

### Categorias (`/categorias`)

- **GET** `/categorias` - Listar todas as categorias
- **GET** `/categorias/{id}` - Buscar categoria por ID
- **POST** `/categorias` - Criar nova categoria

### Centros de Treinamento (`/centros-treinamento`)

- **GET** `/centros-treinamento` - Listar todos os centros
- **GET** `/centros-treinamento/{id}` - Buscar centro por ID
- **POST** `/centros-treinamento` - Criar novo centro

## Exemplos de Uso

### Criar uma Categoria

```bash
curl -X POST "http://127.0.0.1:8000/categorias" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Scale"
  }'
```

### Criar um Centro de Treinamento

```bash
curl -X POST "http://127.0.0.1:8000/centros-treinamento" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "CT King",
    "endereco": "Rua X, 10",
    "proprietario": "Marcos"
  }'
```

### Criar um Atleta

```bash
curl -X POST "http://127.0.0.1:8000/atletas" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva",
    "cpf": "12345678900",
    "idade": 25,
    "peso": 75.5,
    "altura": 1.80,
    "sexo": "M",
    "categoria_id": 1,
    "centro_treinamento_id": 1
  }'
```

### Listar Atletas

```bash
curl -X GET "http://127.0.0.1:8000/atletas"
```

### Buscar Atleta por Nome

```bash
curl -X GET "http://127.0.0.1:8000/atletas?nome=João"
```

### Buscar Atleta por CPF

```bash
curl -X GET "http://127.0.0.1:8000/atletas?cpf=12345678900"
```

### Atualizar Atleta

```bash
curl -X PATCH "http://127.0.0.1:8000/atletas/1" \
  -H "Content-Type: application/json" \
  -d '{
    "peso": 76.0
  }'
```

### Deletar Atleta

```bash
curl -X DELETE "http://127.0.0.1:8000/atletas/1"
```

## Tecnologias

- FastAPI - Framework web
- SQLAlchemy - ORM
- Pydantic - Validação de dados
- PostgreSQL/SQLite - Banco de dados
- Alembic - Migrações de banco de dados
- FastAPI Pagination - Paginação automática
- Uvicorn - Servidor ASGI

## Estrutura do Projeto

```
workout_api/
├── app/
│   ├── api/
│   │   └── v1/
│   │       ├── endpoints/
│   │       │   ├── atleta.py
│   │       │   ├── categoria.py
│   │       │   └── centro_treinamento.py
│   │       └── api.py
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   ├── models/
│   │   ├── atleta.py
│   │   ├── categoria.py
│   │   └── centro_treinamento.py
│   ├── schemas/
│   │   ├── atleta.py
│   │   ├── categoria.py
│   │   └── centro_treinamento.py
│   └── main.py
├── alembic/
├── create_tables.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```
