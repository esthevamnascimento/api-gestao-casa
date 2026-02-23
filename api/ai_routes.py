from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from services.ai_analyst_service import AIAnalystService
from services.projection_service import ProjectionService # <-- Importamos a matemática
from repositories.goal_repository import GoalRepository
from database.config import get_db

router = APIRouter(prefix="/ai-analyst", tags=["Analista IA"])

@router.get("/advice/simulate")
def simulate_investment_advice(aporte: float, db: Session = Depends(get_db)):
    """
    Simula o tempo necessário para atingir a meta com base no aporte e pede conselho à IA.
    """
    goal_repo = GoalRepository(db)
    meta_casa = goal_repo.get_active_goal() 
    
    # Puxa os dados reais ou usa os padrões da sua conta
    saldo_atual = meta_casa.current_amount if meta_casa else 50632.92
    meta_alvo = meta_casa.target_amount if meta_casa else 100000.00
    taxa_mensal = meta_casa.conservative_yield_rate if meta_casa and meta_casa.conservative_yield_rate else 0.0085
    
    # 1. CÁLCULO DE TEMPO (Juros Compostos da Caixinha UV)
    meses_restantes = ProjectionService.calculate_months_to_goal(
        target_amount=meta_alvo,
        current_amount=saldo_atual,
        monthly_saving=aporte,
        monthly_rate=taxa_mensal
    )
    
    # Transforma "20 meses" em "1 ano e 8 meses" para ficar fácil de ler
    anos = meses_restantes // 12
    meses = meses_restantes % 12
    if anos > 0:
        tempo_formatado = f"{anos} ano(s) e {meses} mês(es)"
    else:
        tempo_formatado = f"{meses} meses"

    # 2. IA ANALISA O CENÁRIO
    ai_service = AIAnalystService()
    conselho = ai_service.generate_monthly_advice(
        available_investment=aporte,
        current_balance=saldo_atual,
        target_amount=meta_alvo
    )
    
    return {
        "aporte_simulado": aporte,
        "meses_restantes": meses_restantes,
        "tempo_formatado": tempo_formatado,
        "conselho_ia": conselho
    }