import os
from google import genai
from google.genai import types

class AIAnalystService:
    def __init__(self):
        # A chave da API deve ficar salva no seu sistema (variáveis de ambiente)
        # Se você ainda não tem, pode testar colocando ela direto aqui, mas não é seguro!
        api_key = os.getenv("GEMINI_API_KEY", "AIzaSyD0Wx95klS_kUYan6O8pEqVcSx5WA7wHRw")
        
        # Inicia o cliente da API atualizado
        self.client = genai.Client(api_key=api_key)

    def generate_monthly_advice(self, available_investment: float, current_balance: float, target_amount: float) -> str:
        """
        Gera uma recomendação de investimento conservadora focada no Nubank.
        """
        if available_investment <= 0:
            return "Atenção: Seu saldo para aportes este mês foi negativo ou zerado. O foco agora deve ser analisar o dashboard de categorias e reduzir gastos no cartão de crédito."

        prompt = f"""
        Você é um analista de investimentos sênior, extremamente conservador, especializado no ecossistema do Nubank e NuInvest.
        
        Contexto do Cliente:
        - Objetivo: Juntar R$ {target_amount} para o início da construção de uma casa.
        - Saldo Atual: R$ {current_balance} (Maioria alocada em Caixinhas Ultravioleta a 100% ou 150% do CDI).
        - Aporte Disponível este mês: R$ {available_investment}.
        - Perfil: Conservador, não quer correr riscos com o dinheiro da obra.
        
        Tarefa:
        Escreva um parágrafo curto, direto e encorajador dizendo como ele deve alocar esses R$ {available_investment} este mês dentro do Nubank. 
        Mencione opções reais como CDBs de liquidez diária, LCI/LCA ou reforço nas Caixinhas. 
        Não sugira renda variável.
        """

        try:
            # Comando atualizado para a versão mais recente da API
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            return response.text
        except Exception as e:
            return f"Erro ao contatar o analista de IA: {str(e)}"