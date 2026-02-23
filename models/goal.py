from sqlalchemy import Column, Integer, String, Float
from database.config import Base

class Goal(Base):
    __tablename__ = "goals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)          # Ex: "Construção da Casa"
    target_amount = Column(Float, nullable=False)  # 100000.00
    current_amount = Column(Float, default=0.0)    # O que vocês já têm investido
    conservative_yield_rate = Column(Float)        # Taxa mensal da caixinha do Nubank