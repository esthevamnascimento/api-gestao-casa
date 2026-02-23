from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from database.config import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, index=True, nullable=False)
    amount = Column(Float, nullable=False)
    date = Column(Date, nullable=False)
    type = Column(String, nullable=False)      # RECEITA, GASTO_FIXO, CARTAO_CREDITO
    category = Column(String, nullable=False)  # Ex: Moradia, Alimentação
    installments = Column(Integer, default=1)
    
    # Relacionamento: Quem cadastrou esse gasto/ganho?
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User")