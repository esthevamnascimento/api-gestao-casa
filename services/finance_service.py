from typing import List
from schemas.transaction_schema import TransactionResponse, TransactionType

class FinanceService:
    @staticmethod
    def calculate_monthly_summary(transactions: List[TransactionResponse]) -> dict:
        """
        Consolida todas as transações do mês e define o valor do aporte.
        Responsabilidade Única: Apenas cálculos financeiros.
        """
        total_income = 0.0
        total_fixed = 0.0
        total_credit_card = 0.0

        for t in transactions:
            if t.type == TransactionType.INCOME:
                total_income += t.amount
            elif t.type == TransactionType.FIXED_EXPENSE:
                total_fixed += t.amount
            elif t.type == TransactionType.CREDIT_CARD:
                total_credit_card += t.amount

        total_expenses = total_fixed + total_credit_card
        available_for_investment = total_income - total_expenses

        return {
            "total_ganhos": total_income,
            "gastos_fixos": total_fixed,
            "fatura_cartao": total_credit_card,
            "total_gastos": total_expenses,
            "aporte_disponivel": available_for_investment
        }