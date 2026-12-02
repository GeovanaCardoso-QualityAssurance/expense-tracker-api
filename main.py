from datetime import date
from typing import List, Optional
from database import Base, engine, get_db
from fastapi import Depends, FastAPI, HTTPException
import models
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

# Cria as tabelas na base de dados automaticamente ao arrancar
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Expense Tracker API",
    description="API com SQLite e SQLAlchemy para gestão de despesas",
    version="0.3.0",
)


# Schemas Pydantic
class DespesaCreate(BaseModel):
    descricao: str = Field(
        ..., example="Supermercado", min_length=3, max_length=100
    )
    valor: float = Field(..., gt=0, example=120.50)
    categoria: str = Field(..., example="Alimentação")
    data: date = Field(default_factory=date.today)


class DespesaResponse(DespesaCreate):
    id: int

    class Config:
        from_attributes = True


@app.get("/", tags=["Início"])
def read_root():
    return {
        "message": "API de Gestão de Despesas com SQLite ativa!",
        "status": "online",
    }


# 1. Listar despesas salvas no banco
@app.get("/despesas", response_model=List[DespesaResponse], tags=["Despesas"])
def listar_despesas(
    categoria: Optional[str] = None, db: Session = Depends(get_db)
):
    query = db.query(models.DespesaDB)
    if categoria:
        query = query.filter(models.DespesaDB.categoria.ilike(f"%{categoria}%"))
    return query.all()


# 2. Registar despesa no banco de dados SQLite
@app.post(
    "/despesas",
    response_model=DespesaResponse,
    status_code=201,
    tags=["Despesas"],
)
def criar_despesa(despesa: DespesaCreate, db: Session = Depends(get_db)):
    nova_despesa = models.DespesaDB(
        descricao=despesa.descricao,
        valor=despesa.valor,
        categoria=despesa.categoria,
        data=despesa.data,
    )
    db.add(nova_despesa)
    db.commit()
    db.refresh(nova_despesa)
    return nova_despesa


# 3. Eliminar uma despesa pelo ID
@app.delete("/despesas/{despesa_id}", tags=["Despesas"])
def eliminar_despesa(despesa_id: int, db: Session = Depends(get_db)):
    despesa = (
        db.query(models.DespesaDB)
        .filter(models.DespesaDB.id == despesa_id)
        .first()
    )
    if not despesa:
        raise HTTPException(
            status_code=404, detail="Despesa não encontrada para este ID"
        )

    db.delete(despesa)
    db.commit()
    return {"message": f"Despesa {despesa_id} eliminada com sucesso"}


# 4. Resumo financeiro calculado diretamente do banco
@app.get("/resumo", tags=["Relatórios"])
def resumo_financeiro(db: Session = Depends(get_db)):
    despesas = db.query(models.DespesaDB).all()
    total = sum(d.valor for d in despesas)
    return {
        "quantidade_despesas": len(despesas),
        "total_gasto": round(total, 2),
    }