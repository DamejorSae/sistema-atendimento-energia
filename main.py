from enum import Enum
from typing import Annotated

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, StringConstraints, Field
from sqlalchemy.orm import Session

from database_session import get_db
from models import Ticket as TicketModel, Cliente as ClienteModel


app = FastAPI()


# Permite que o frontend do Live Server
# se comunique com o FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Categoria(str, Enum):
    ENERGIA = "energia"
    RISCO = "risco"
    FATURAMENTO = "faturamento"
    CADASTRO = "cadastro"
    OUTRO = "outro"


class Subcategoria(str, Enum):
    OSCILACAO = "oscilacao"
    FALTA_RESIDENCIA = "falta_residencia"
    FALTA_RUA = "falta_rua"
    INCENDIO = "incendio"
    ACIDENTE_VITIMA = "acidente_com_vitima"
    CONTA_NAO_RECEBIDA = "conta_nao_recebida"
    COBRANCA_INDEVIDA = "cobranca_indevida"
    NEGOCIACAO = "negociacao"
    ALTERACAO_ENDERECO = "alteracao_endereco"
    ALTERACAO_DADOS = "alteracao_dados"


class Status(str, Enum):
    ABERTO = "aberto"
    EM_ATENDIMENTO = "em_atendimento"
    RESOLVIDO = "resolvido"
    FECHADO = "fechado"


class Prioridade(str, Enum):
    ALTA = "alta"
    MEDIA = "media"
    BAIXA = "baixa"
    CRITICA = "critica"


class TicketUpdate(BaseModel):
    status: Status


def definir_prioridade(
    categoria: Categoria,
    subcategoria: Subcategoria
) -> Prioridade:

    if categoria == Categoria.RISCO:

        if subcategoria == Subcategoria.INCENDIO:
            return Prioridade.CRITICA

        if subcategoria == Subcategoria.ACIDENTE_VITIMA:
            return Prioridade.CRITICA

    if categoria == Categoria.ENERGIA:

        if subcategoria == Subcategoria.FALTA_RESIDENCIA:
            return Prioridade.ALTA

        if subcategoria == Subcategoria.FALTA_RUA:
            return Prioridade.ALTA

        if subcategoria == Subcategoria.OSCILACAO:
            return Prioridade.ALTA

    if categoria == Categoria.FATURAMENTO:
        return Prioridade.MEDIA

    if categoria == Categoria.CADASTRO:
        return Prioridade.MEDIA

    return Prioridade.BAIXA


class TicketCreate(BaseModel):

    cliente: Annotated[
        str,
        StringConstraints(
            strict=True,
            pattern=r"^[^\d]+$"
        )
    ] = Field(examples=["João Silva"])

    problema: str = Field(
        examples=["Minha residência está sem energia"]
    )

    categoria: Categoria

    subcategoria: Subcategoria


class TicketResponse(BaseModel):
    id: int
    protocolo: int
    cliente: str
    problema: str
    categoria: Categoria
    subcategoria: Subcategoria
    prioridade: Prioridade
    status: Status


@app.get("/")
def home():
    return {
        "message": "Sistema de atendimento de energia funcionando!"
    }


@app.post("/tickets", response_model=TicketResponse)
def criar_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db)
):
    cliente = db.query(ClienteModel).filter(
        ClienteModel.nome == ticket.cliente
    ).first()

    if not cliente:
        cliente = ClienteModel(nome=ticket.cliente)
        db.add(cliente)
        db.commit()
        db.refresh(cliente)

    prioridade = definir_prioridade(
        ticket.categoria,
        ticket.subcategoria
    )

    novo_ticket = TicketModel(
        cliente_id=cliente.id,
        problema=ticket.problema,
        categoria=ticket.categoria.value,
        subcategoria=ticket.subcategoria.value,
        prioridade=prioridade.value,
        status=Status.ABERTO.value
    )

    db.add(novo_ticket)
    db.commit()
    db.refresh(novo_ticket)

    return TicketResponse(
        id=novo_ticket.id,
        protocolo=novo_ticket.protocolo,
        cliente=cliente.nome,
        problema=novo_ticket.problema,
        categoria=novo_ticket.categoria,
        subcategoria=novo_ticket.subcategoria,
        prioridade=novo_ticket.prioridade,
        status=novo_ticket.status
    )


@app.get("/tickets")
def listar_tickets(
    db: Session = Depends(get_db)
):
    return db.query(TicketModel).all()


@app.get("/tickets/{protocolo}")
def buscar_ticket(
    protocolo: int,
    db: Session = Depends(get_db)
):
    ticket = db.query(TicketModel).filter(
        TicketModel.protocolo == protocolo
    ).first()

    if not ticket:
        return {
            "message": "Chamado não encontrado"
        }

    return ticket


@app.put("/tickets/{protocolo}")
def atualizar_ticket(
    protocolo: int,
    ticket: TicketUpdate,
    db: Session = Depends(get_db)
):
    ticket_db = db.query(TicketModel).filter(
        TicketModel.protocolo == protocolo
    ).first()

    if not ticket_db:
        return {
            "message": "Chamado não encontrado"
        }

    ticket_db.status = ticket.status.value

    db.commit()
    db.refresh(ticket_db)

    return ticket_db


@app.delete("/tickets/{protocolo}")
def deletar_ticket(
    protocolo: int,
    db: Session = Depends(get_db)
):
    ticket_db = db.query(TicketModel).filter(
        TicketModel.protocolo == protocolo
    ).first()

    if not ticket_db:
        return {
            "message": "Chamado não encontrado"
        }

    db.delete(ticket_db)
    db.commit()

    return {
        "message": "Chamado deletado com sucesso"
    }