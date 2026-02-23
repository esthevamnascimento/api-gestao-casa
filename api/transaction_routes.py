from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from schemas.transaction_schema import TransactionCreate, TransactionResponse
from services.finance_service import FinanceService
from repositories.transaction_repository import TransactionRepository
from database.config import get_db

router = APIRouter(prefix="/transactions", tags=["Transações"])

@router.post("/", response_model=TransactionResponse)
def add_transaction(transaction: TransactionCreate, db: Session = Depends(get_db)):
    """
    Recebe os dados do celular e salva a transação no banco de dados.
    """
    # Instanciamos o repositório passando a conexão do banco
    repo = TransactionRepository(db)
    
    # Criamos a transação. O user_id=1 é temporário (representando você ou sua esposa) 
    # até implementarmos o sistema de login no futuro.
    new_transaction = repo.create(transaction_data=transaction, user_id=1)
    
    return new_transaction

@router.get("/summary/current-month")
def get_current_month_summary(db: Session = Depends(get_db)):
    from models.transaction import Transaction
    from models.fixed_plan import FixedPlan
    from datetime import datetime

    mes_atual = datetime.now().strftime("%Y-%m")
    
    # 1. Pega os Gastos Variáveis do mês atual (Cartão UV, Pix, Dinheiro)
    transacoes_mes = db.query(Transaction).filter(Transaction.date.startswith(mes_atual)).all()
    
    # 2. Pega as regras do seu Plano Fixo (que valem para todos os meses)
    planos_fixos = db.query(FixedPlan).all()

    # 3. Faz a matemática unindo os dois mundos
    total_ganhos = sum(p.amount for p in planos_fixos if p.type == 'RECEITA_FIXA') + \
                   sum(t.amount for t in transacoes_mes if t.type == 'RECEITA_EXTRA')

    gastos_fixos = sum(p.amount for p in planos_fixos if p.type == 'GASTO_FIXO')

    # Considera como variável o que for lançado avulso
    fatura_cartao = sum(t.amount for t in transacoes_mes if t.type in ['CARTAO_CREDITO', 'DEBITO_PIX'])

    aporte_disponivel = total_ganhos - gastos_fixos - fatura_cartao

    return {
        "resumo": {
            "total_ganhos": total_ganhos,
            "gastos_fixos": gastos_fixos,
            "fatura_cartao": fatura_cartao,
            "aporte_disponivel": aporte_disponivel
        }
    }

@router.get("/history")
def get_transaction_history(db: Session = Depends(get_db)):
    """Busca todas as transações para exibir na tabela de histórico da tela"""
    # Importamos o modelo aqui para garantir que o SQLAlchemy o encontre
    from models.transaction import Transaction 
    
    # Busca tudo e ordena pela data em ordem decrescente (mais novas primeiro)
    transacoes = db.query(Transaction).order_by(Transaction.date.desc()).all()
    return transacoes

@router.get("/summary/annual")
def get_annual_summary(year: int = None, db: Session = Depends(get_db)):
    """Busca o resumo de ganhos, gastos e aportes para os 12 meses do ano."""
    from models.transaction import Transaction
    from models.fixed_plan import FixedPlan
    from datetime import datetime

    if not year:
        year = datetime.now().year

    # 1. Pega os valores fixos que se repetem todo mês
    planos_fixos = db.query(FixedPlan).all()
    renda_fixa_mensal = sum(p.amount for p in planos_fixos if p.type == 'RECEITA_FIXA')
    custo_fixo_mensal = sum(p.amount for p in planos_fixos if p.type == 'GASTO_FIXO')

    resumo_anual = []
    meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]

    # 2. Calcula mês a mês (de 1 a 12)
    for mes_idx in range(1, 13):
        mes_str = f"{year}-{mes_idx:02d}" # Formata para '2025-01', '2025-02', etc.
        
        # Busca transações variáveis daquele mês
        transacoes_mes = db.query(Transaction).filter(Transaction.date.startswith(mes_str)).all()
        
        renda_extra = sum(t.amount for t in transacoes_mes if t.type == 'RECEITA_EXTRA')
        fatura_cartao = sum(t.amount for t in transacoes_mes if t.type in ['CARTAO_CREDITO', 'DEBITO_PIX'])
        
        # Matemática do mês
        total_ganhos = renda_fixa_mensal + renda_extra
        total_gastos = custo_fixo_mensal + fatura_cartao
        aporte = total_ganhos - total_gastos

        resumo_anual.append({
            "mes": meses[mes_idx - 1],
            "ganhos": total_ganhos,
            "gastos": total_gastos,
            "aporte": aporte
        })

    return {"ano": year, "dados": resumo_anual}