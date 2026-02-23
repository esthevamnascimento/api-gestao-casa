from pydantic import BaseModel
from typing import Optional

class GoalBase(BaseModel):
    name: str
    target_amount: float
    current_amount: float
    conservative_yield_rate: float # Ex: Rendimento da Caixinha (CDI)

class GoalCreate(GoalBase):
    pass

class GoalResponse(GoalBase):
    id: int
    months_to_achieve: Optional[int] = None

    class Config:
        from_attributes = True