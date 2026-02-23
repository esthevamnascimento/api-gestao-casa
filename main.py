from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # <-- ESSA É A LINHA QUE FALTAVA
from database.config import engine, Base
from api import ai_routes
from models import user, transaction, goal
from api import ai_routes, transaction_routes, goal_routes
from models import user, transaction, goal, fixed_plan
from api import ai_routes, transaction_routes, goal_routes, fixed_plan_routes

# Importando as rotas (que criamos nos passos anteriores)
from api import transaction_routes, goal_routes

# Isso instrui o SQLAlchemy a criar as tabelas no SQLite se elas não existirem
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Gestão de Investimentos - Casa")

# --- CONFIGURAÇÃO DO CORS ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Na fase de testes, liberamos para qualquer origem
    allow_credentials=True,
    allow_methods=["*"], # Libera POST, GET, PUT, DELETE
    allow_headers=["*"],
)
# ----------------------------

# Registrando as rotas no app principal
app.include_router(transaction_routes.router)
app.include_router(goal_routes.router)
app.include_router(ai_routes.router)
app.include_router(fixed_plan_routes.router)

@app.get("/")
def read_root():
    return {"mensagem": "Sistema de Gestão Ativo e Banco de Dados Criado!"}