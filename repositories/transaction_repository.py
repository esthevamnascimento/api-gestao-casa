from sqlalchemy.orm import Session
from sqlalchemy import extract
from models.transaction import Transaction
from schemas.transaction_schema import TransactionCreate
from datetime import date

class TransactionRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, transaction_data: TransactionCreate, user_id: int) -> Transaction:
        """
        Salva um novo gasto ou ganho no banco de dados.
        """
        # Converte o schema validado em um modelo do banco
        db_transaction = Transaction(
            **transaction_data.model_dump(),
            user_id=user_id
        )
        
        self.db.add(db_transaction)
        self.db.commit()
        self.db.refresh(db_transaction) # Atualiza para pegar o ID gerado
        
        return db_transaction

    def get_by_month_and_year(self, month: int, year: int) -> list[Transaction]:
        """
        Busca todas as transações de um mês específico.
        Fundamental para o Dashboard saber quanto foi gasto no cartão Ultravioleta.
        """
        return self.db.query(Transaction).filter(
            extract('month', Transaction.date) == month,
            extract('year', Transaction.date) == year
        ).all()