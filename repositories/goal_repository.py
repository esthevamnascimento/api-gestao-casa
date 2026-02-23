from sqlalchemy.orm import Session
from models.goal import Goal
from schemas.goal_schema import GoalCreate

class GoalRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, goal_data: GoalCreate) -> Goal:
        """
        Cria uma nova meta (Ex: Construção da Casa).
        """
        db_goal = Goal(**goal_data.model_dump())
        self.db.add(db_goal)
        self.db.commit()
        self.db.refresh(db_goal)
        return db_goal

    def get_active_goal(self) -> Goal:
        """
        Retorna o objetivo principal atual.
        """
        # Pegando o primeiro objetivo cadastrado para simplificar
        return self.db.query(Goal).first()

    def update_current_amount(self, goal_id: int, added_amount: float) -> Goal:
        """
        Soma o aporte mensal ao valor que vocês já têm investido nas caixinhas.
        """
        goal = self.db.query(Goal).filter(Goal.id == goal_id).first()
        if goal:
            goal.current_amount += added_amount
            self.db.commit()
            self.db.refresh(goal)
        return goal