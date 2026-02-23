from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database.config import get_db
from models.fixed_plan import FixedPlan
from typing import Optional
from datetime import datetime
import calendar

router = APIRouter(prefix="/fixed-plans", tags=["Rendas e Despesas"])

class FixedPlanCreate(BaseModel):
    description: str
    amount: float
    type: str
    category: str
    due_date: Optional[str] = None

class FixedPlanUpdate(BaseModel):
    due_date: Optional[str] = None
    is_paid: Optional[bool] = None
    amount: Optional[float] = None 
    payment_date: Optional[str] = None

# Função inteligente que calcula o próximo mês sem quebrar nos dias 31
def add_one_month(orig_date_str: str):
    if not orig_date_str:
        return None
    try:
        dt = datetime.strptime(orig_date_str, "%Y-%m-%d")
        month = dt.month
        year = dt.year
        day = dt.day
        
        if month == 12:
            month = 1
            year += 1
        else:
            month += 1
            
        last_day_of_new_month = calendar.monthrange(year, month)[1]
        if day > last_day_of_new_month:
            day = last_day_of_new_month

        new_dt = dt.replace(year=year, month=month, day=day)
        return new_dt.strftime("%Y-%m-%d")
    except ValueError:
        return orig_date_str

@router.post("/")
def create_fixed_plan(plan: FixedPlanCreate, db: Session = Depends(get_db)):
    novo_plano = FixedPlan(**plan.model_dump())
    db.add(novo_plano)
    db.commit()
    db.refresh(novo_plano)
    return novo_plano

@router.get("/")
def get_fixed_plans(db: Session = Depends(get_db)):
    return db.query(FixedPlan).order_by(FixedPlan.due_date.asc()).all()

@router.put("/{plan_id}")
def update_fixed_plan(plan_id: int, plan_update: FixedPlanUpdate, db: Session = Depends(get_db)):
    plano = db.query(FixedPlan).filter(FixedPlan.id == plan_id).first()
    if not plano:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    
    update_data = plan_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(plano, key, value)
        
    if 'is_paid' in update_data and update_data['is_paid'] == False:
        plano.payment_date = None

    db.commit()
    db.refresh(plano)
    return plano

# A NOVA ROTA MÁGICA: Virar o Mês
@router.post("/reset-month")
def reset_month(db: Session = Depends(get_db)):
    planos = db.query(FixedPlan).all()
    for plano in planos:
        plano.is_paid = False       # Tira o status de pago
        plano.payment_date = None   # Apaga o dia que foi pago
        if plano.due_date:
            plano.due_date = add_one_month(plano.due_date) # Joga o vencimento pro mês seguinte
            
    db.commit()
    return {"mensagem": "Mês virado com sucesso!"}

@router.delete("/{plan_id}")
def delete_fixed_plan(plan_id: int, db: Session = Depends(get_db)):
    plano = db.query(FixedPlan).filter(FixedPlan.id == plan_id).first()
    if plano:
        db.delete(plano)
        db.commit()
    return {"mensagem": "Removido com sucesso!"}