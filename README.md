# Sistema de Atendimento de Energia

Esse é um projeto que fiz para simular um sistema de abertura e acompanhamento de chamados de atendimento voltado para serviços de energia. A ideia era criar algo parecido com o que uma concessionária usaria: o cliente abre um chamado, o sistema classifica o problema por categoria e subcategoria e já define automaticamente a prioridade do atendimento.

## Tecnologias usadas
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- HTML
- CSS
- JavaScript

## O que o sistema faz
- Cria chamados
- Gera o protocolo automaticamente
- Classifica por categoria e subcategoria
- Define a prioridade do atendimento sozinho, sem precisar de intervenção manual
- Permite consultar chamados pelo protocolo
- Lista todos os chamados
- Atualiza o status de um chamado
- Permite excluir chamados
- Tem uma interface web simples para abrir os chamados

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

## Como rodar o projeto na sua máquina

### 1. Clone o repositório

```bash
git clone https://github.com/DamejorSae/sistema-atendimento-energia.git
cd sistema-atendimento-energia
```

### 2. Crie o ambiente virtual

No Windows:
```powershell
python -m venv venv
```

E ative:
```powershell
.\venv\Scripts\activate
```

### 3. Instale as dependências

```powershell
pip install -r requirements.txt
```

### 4. Configure o PostgreSQL

Você vai precisar ter o PostgreSQL instalado na máquina.

Crie um banco de dados com o nome:

```text
support_system
```

### 5. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, usando o `.env.example` como base.

Exemplo:

```env
DATABASE_URL=postgresql+psycopg2://usuario:senha@localhost:5432/support_system
```

Troque `usuario` e `senha` pelas credenciais do seu PostgreSQL local.


### 6. Suba a API

Com o ambiente virtual ativado, roda:

```powershell
uvicorn main:app --reload
```

A API sobe em:

```text
http://127.0.0.1:8000
```

### 7. Testando a API

O FastAPI já vem com uma documentação interativa. Pra acessar:

```text
http://127.0.0.1:8000/docs
```

Dá pra testar todos os endpoints direto por lá, sem precisar de Postman nem nada.

## Usando o frontend

Se quiser usar a interface em vez de bater direto na API:

1. Abra a pasta `frontend` no VS Code.
2. Abra o `index.html`.
3. Rode com o Live Server.
4. Preencha o nome do cliente.
5. Descreva o problema.
6. Escolha a categoria.
7. Escolha a subcategoria.
8. Clique em **Criar chamado**.

Depois de criar, o sistema já mostra o protocolo, a prioridade calculada e o status do chamado.

## Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Verifica se a API está no ar |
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

A prioridade e o protocolo são gerados automaticamente pela API. Resposta esperada:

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

## Buscando um chamado

Pra consultar um chamado pelo protocolo:

```text
GET /tickets/{protocolo}
```

Exemplo:

```text
GET /tickets/1
```

## Sobre segurança

As credenciais do banco não ficam expostas no código  tudo passa por variáveis de ambiente. O `.env.example` está no repositório só como modelo, pra qualquer pessoa saber quais variáveis precisa configurar, mas sem nenhuma credencial real nele.

## Por que fiz esse projeto

Fiz esse projeto pra colocar em prática (e também aprender melhor) alguns conceitos que eu queria fixar:
- Construção de APIs REST
- FastAPI na prática
- SQLAlchemy
- PostgreSQL
- Validação de dados com Pydantic
- Integração entre backend e frontend
- Operações CRUD completas
- Uso correto de variáveis de ambiente
- Versionamento com Git e GitHub
