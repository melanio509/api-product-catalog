
# Sistema de Gestão de Catálogo de Produtos

API REST para gestão do catálogo de produtos e stock de uma loja online.

## Tecnologias

- Python 3
- FastAPI
- Uvicorn
- MongoDB
- PyMongo
- Pydantic
---

## Estrutura do projeto

```text
api-product-catalog/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   └── exceptions.py
│   │
│   ├── repositories/
│   │   └── product_repository.py
│   │
│   ├── routes/
│   │   └── products.py
│   │
│   ├── schemas/
│   │   └── product.py
│   │
│   ├── services/
│   │   └── product_service.py
│   │
│   └── main.py
├── scripts/
│   └── seed_products.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```
---

## Pré-requisitos

Antes de executar a aplicação, é necessário ter instalado:

- Python 3
- MongoDB
- Git (opcional)

O MongoDB pode ser executado localmente ou através de um container Docker.

---

## 1. Instalar o projeto
Baixar e descompactar o projeto. Abra o terminal e mude para a pasta do projeto:
```text
cd api-product-catalog
```

---

## 2. Criar o ambiente virtual

```text
python3 -m venv .venv
```
Para ativar o ambiente virtual:
```text
source .venv/bin/activate
```

---

## 3. Instalar as dependências
```text
pip install -r requirements.txt
```
---

## 4. Configurar as variáveis de ambiente

Criar o ficheiro:

.env

com uma configuração semelhante a:
```text
MONGODB_URL=mongodb://localhost:27017
MONGODB_DATABASE=lojadb
MONGODB_USERNAME=seu_utilizador
MONGODB_PASSWORD=sua_password
MONGODB_AUTH_SOURCE=admin
```
Consulte o ficheiro .env.example para conhecer as variáveis necessárias.

---

## 5. Executar a API

Com o ambiente virtual ativo:
```text
uvicorn app.main:app --reload
```
A API ficará disponível em:
```text
http://127.0.0.1:8000
```
---

## 6. Documentação da API

O FastAPI disponibiliza automaticamente o Swagger:
```text
http://127.0.0.1:8000/docs
```
Poderá testar os endpoints da aplicação através do Swagger UI.

---

## 7. Verificar a ligação ao MongoDB

A aplicação disponibiliza um endpoint de verificação:
```text
GET /health/database
```
URL:
```text
http://127.0.0.1:8000/health/database
```
Uma ligação bem-sucedida deverá devolver:

```text
JSON:
{
  "status": "ok",
  "database": "MongoDB",
  "connection": "established"
}
```

---


## Dados iniciais

Na raiz do projeto, execute o comando abaixo para inserir produtos de teste na base de dados:

```text
python -m scripts.seed_products
```

## Principais operações - Rotas

| Método | Endpoint                                       | Descrição                  |
| ------ | ---------------------------------------------- | -------------------------- |
| POST   | `/produtos`                                    | Criar produto              |
| GET    | `/produtos`                                    | Listar produtos            |
| GET    | `/produtos/stock?minimo=x`                     | Filtrar por stock          |
| GET    | `/produtos/categoria/{categoria}`              | Filtrar por categoria      |
| GET    | `/produtos/caracteristicas?nome=...&valor=...` | Filtrar por característica |
| PATCH  | `/produtos/{id}/stock`                         | Atualizar stock            |
| PATCH  | `/produtos/{id}`                               | Atualizar nome             |
| DELETE | `/produtos/{id}`                               | Soft delete                |


---

## Funcionalidades
- Criar produtos;
- Listar produtos;
- Filtrar produtos por stock;
- Filtrar produtos por categoria;
- Pesquisar por características;
- Aumentar ou diminuir o stock;
- Atualizar o nome de um produto;
- Eliminar produtos através de soft delete;

---

Para terminar a execução do Servidor no terminal:
```text
CTRL + C
```

Para sair do ambiente virtual:
```text
deactivate
```