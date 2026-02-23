from pydantic import BaseModel
from datetime import date
from enum import Enum
from typing import Optional

# Atualizamos a lista para aceitar os novos tipos que criamos no Front-end
class TransactionType(str, Enum):
    RECEITA = "RECEITA" # Mantido por compatibilidade
    GASTO_FIXO = "GASTO_FIXO" # Mantido por compatibilidade
    CARTAO_CREDITO = "CARTAO_CREDITO"
    DEBITO_PIX = "DEBITO_PIX"
    RECEITA_EXTRA = "RECEITA_EXTRA"

class TransactionBase(BaseModel):
    description: str
    amount: float
    date: date
    type: TransactionType
    category: str
    installments: Optional[int] = 1

class TransactionCreate(TransactionBase):
    pass

class TransactionResponse(TransactionBase):
    id: int

    class Config:
        from_attributes = True