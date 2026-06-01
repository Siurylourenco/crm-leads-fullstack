from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# --- CONFIGURAÇÃO DE SEGURANÇA (CORS) ---
# Isso permite que o seu Front-end converse com o seu Back-end
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Permite acesso de qualquer lugar (ideal para teste)
    allow_methods=["*"],
    allow_headers=["*"],
)

def conectar_banco():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="minicrm_db"
    )

class Lead(BaseModel):
    nome: str
    email: str
    telefone: str

# Rota de Status: Para o Front-end saber que o motor está ligado
@app.get("/")
def home():
    return {"status": "Online"}

# ROTA: LISTAR LEADS
@app.get("/leads")
def listar_leads():
    conexao = conectar_banco()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM leads ORDER BY id DESC")
    resultado = cursor.fetchall()
    cursor.close()
    conexao.close()
    return resultado

# ROTA: CRIAR LEAD
@app.post("/leads")
def criar_lead(novo_lead: Lead):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    sql = "INSERT INTO leads (nome, email, telefone, status) VALUES (%s, %s, %s, %s)"
    valores = (novo_lead.nome, novo_lead.email, novo_lead.telefone, "Novo")
    cursor.execute(sql, valores)
    conexao.commit()
    cursor.close()
    conexao.close()
    return {"mensagem": "Cadastrado!"}

# ROTA: ATUALIZAR STATUS (A novidade!)
# Essa rota permite mudar de 'Novo' para 'Em Atendimento' ou 'Venda Fechada'
@app.put("/leads/{lead_id}")
def atualizar_status(lead_id: int, novo_status: str):
    conexao = conectar_banco()
    cursor = conexao.cursor()
    sql = "UPDATE leads SET status = %s WHERE id = %s"
    cursor.execute(sql, (novo_status, lead_id))
    conexao.commit()
    cursor.close()
    conexao.close()
    return {"mensagem": "Status atualizado!"}