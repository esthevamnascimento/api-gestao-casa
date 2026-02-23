from sqlalchemy import Column, Integer, String, Float, Boolean
from database.config import Base

class FixedPlan(Base):
    __tablename__ = "fixed_plans"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, index=True)
    amount = Column(Float)
    type = Column(String) 
    category = Column(String)
    
    due_date = Column(String, nullable=True) 
    is_paid = Column(Boolean, default=False) 
    payment_date = Column(String, nullable=True) # <-- NOVA COLUNA DE DATA DE PAGAMENTO