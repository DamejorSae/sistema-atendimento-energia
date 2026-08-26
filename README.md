# Sistema de Atendimento de Energia

API para registro e consulta de chamados de atendimento relacionados a serviços de energia.
O sistema permite cadastrar chamados, classificar problemas por categoria e subcategoria e definir automaticamente a prioridade do atendimento.

## Tecnologias
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- HTML
- CSS
- JavaScript

## Funcionalidades
- Criação de chamados
- Geração de protocolo
- Classificação por categoria e subcategoria
- Definição automática de prioridade
- Consulta de chamados por protocolo
- Listagem de chamados
- Atualização de status
- Exclusão de chamados
- Interface web para abertura de chamados

## Estrutura do projeto
```text
sistema-atendimento-energia/
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── main.py
├── models.py
├── database.py
├── database_session.py
├── test_database.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Como executar

### 1. Clonar o projeto

```bash
git clone https://github.com/DamejorSae/sistema-atendimento-energia.git
cd sistema-atendimento-energia
```

### 2. Criar o ambiente virtual

No Windows:
```powershell
python -m venv venv
```

Ative o ambiente:
```powershell
.\venv\Scripts\activate
```

### 3. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 4. Configurar o PostgreSQL

É necessário ter o PostgreSQL instalado.

Crie um banco de dados chamado:

```text
support_system
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo chamado `.env` na raiz do projeto.

Use o arquivo `.env.example` como modelo.

Exemplo:

```env
DATABASE_URL=postgresql+psycopg2://usuario:senha@localhost:5432/support_system
```

Substitua `usuario` e `senha` pelas credenciais do seu PostgreSQL.

> O arquivo `.env` não deve ser enviado para o GitHub.

### 6. Executar a API

Com o ambiente virtual ativado:

```powershell
uvicorn main:app --reload
```

A API estará disponível em:

```text
http://127.0.0.1:8000
```

### 7. Testar a API

Acesse a documentação interativa do FastAPI:

```text
http://127.0.0.1:8000/docs
```

Nessa página é possível testar os endpoints diretamente pelo navegador.

## Frontend

Para utilizar a interface:

1. Abra a pasta `frontend` no VS Code.
2. Abra o arquivo `index.html`.
3. Execute utilizando o Live Server.
4. Preencha o nome do cliente.
5. Descreva o problema.
6. Selecione a categoria.
7. Selecione a subcategoria.
8. Clique em **Criar chamado**.

Após o cadastro, o sistema apresenta:

- Protocolo
- Prioridade
- Status

## Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Verifica se a API está funcionando |
| POST | `/tickets` | Cria um chamado |
| GET | `/tickets` | Lista os chamados |
| GET | `/tickets/{protocolo}` | Busca um chamado pelo protocolo |
| PUT | `/tickets/{protocolo}` | Atualiza o status |
| DELETE | `/tickets/{protocolo}` | Exclui um chamado |

## Exemplo de criação de chamado

```json
{
    "cliente": "João Silva",
    "problema": "Minha residência está sem energia",
    "categoria": "energia",
    "subcategoria": "falta_residencia"
}
```

A API calcula automaticamente a prioridade e gera o protocolo do chamado.
Exemplo de resposta:
```json
{
    "id": 1,
    "protocolo": 1,
    "cliente": "João Silva",
    "problema": "Minha residência está sem energia",
    "categoria": "energia",
    "subcategoria": "falta_residencia",
    "prioridade": "alta",
    "status": "aberto"
}
```

## Busca de chamado

Para consultar um chamado pelo protocolo:

```text
GET /tickets/{protocolo}
```

Exemplo:

```text
GET /tickets/1
```

## Segurança

As credenciais do banco de dados são armazenadas através de variáveis de ambiente.
O arquivo `.env.example` serve apenas como modelo para configuração.
## Objetivo do projeto

Projeto desenvolvido como uma aplicação prática para demonstrar conhecimentos em:
- Desenvolvimento de APIs REST
- FastAPI
- SQLAlchemy
- PostgreSQL
- Validação de dados
- Integração entre backend e frontend
- Operações CRUD
- Variáveis de ambiente
- Versionamento com Git e GitHub
