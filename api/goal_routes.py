from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from schemas.goal_schema import GoalResponse, GoalCreate
from repositories.goal_repository import GoalRepository
from database.config import get_db

router = APIRouter(prefix="/goals", tags=["Objetivos"])

# Esquema para receber os dados novos da tela de Configurações
class GoalUpdate(BaseModel):
    target_amount: float
    current_amount: float
    conservative_yield_rate: float

@router.get("/active", response_model=dict)
def get_active_goal_summary(db: Session = Depends(get_db)):
    """Busca a meta da casa no banco de dados para a tela inicial."""
    repo = GoalRepository(db)
    meta = repo.get_active_goal()
    
    # Se o banco estiver vazio, cria a meta zerada para você preencher depois
    if not meta:
        nova_meta = GoalCreate(
            name="Construção da Casa",
            target_amount=100000.00,
            current_amount=0.00,  # <--- Agora começa zerado!
            conservative_yield_rate=0.0085 # 0.85% ao mês (padrão)
        )
        meta = repo.create(nova_meta)

    # Evita erro de divisão por zero caso a meta alvo seja alterada para 0 acidentalmente
    if meta.target_amount > 0:
        porcentagem = (meta.current_amount / meta.target_amount) * 100
    else:
        porcentagem = 0

    return {
        "nome": meta.name,
        "saldo_atual": meta.current_amount,
        "meta_alvo": meta.target_amount,
        "taxa_rendimento": meta.conservative_yield_rate,
        "porcentagem": round(porcentagem, 1)
    }

@router.put("/active")
def update_active_goal(dados: GoalUpdate, db: Session = Depends(get_db)):
    """Atualiza os valores da Meta no banco de dados (O botão de Configuração)"""
    repo = GoalRepository(db)
    meta = repo.get_active_goal()
    
    if not meta:
        raise HTTPException(status_code=404, detail="Meta não encontrada no banco.")
        
    # Salva os novos valores que vieram do formulário de configurações
    meta.target_amount = dados.target_amount
    meta.current_amount = dados.current_amount
    meta.conservative_yield_rate = dados.conservative_yield_rate
    
    db.commit()
    db.refresh(meta)
    
    return {"mensagem": "Sistema atualizado com sucesso!"}