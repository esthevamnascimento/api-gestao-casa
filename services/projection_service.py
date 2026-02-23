import math

class ProjectionService:
    @staticmethod
    def calculate_months_to_goal(target_amount: float, current_amount: float, monthly_saving: float, monthly_rate: float) -> int:
        """
        Calcula os meses necessários para atingir a meta usando juros compostos.
        Garante que funções tenham nomes descritivos e façam apenas uma coisa.
        """
        if current_amount >= target_amount:
            return 0
            
        if monthly_saving <= 0 and monthly_rate <= 0:
            return -1 # Impossível atingir sem aportes ou rendimentos
            
        # Aplicação da fórmula matemática isolada do resto do sistema
        try:
            numerator = math.log((target_amount * monthly_rate + monthly_saving) / 
                                 (current_amount * monthly_rate + monthly_saving))
            denominator = math.log(1 + monthly_rate)
            months = numerator / denominator
            return math.ceil(months)
        except ValueError:
            return -1 # Tratamento de erro limpo