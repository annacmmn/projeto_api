from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app import crud, schemas, database

router = APIRouter()

@router.get("/trainings", response_model=list[schemas.Training])
def read_trainings(
    skip: int = 0,
    limit: int = 10,
    order_by: str = "id",
    cpf: str = Query(None),
    db: Session = Depends(database.SessionLocal)
):
    if cpf and not db.query(models.Training).filter(models.Training.cpf == cpf).first():
       raise HTTPException(status_code=404, detail=f"Usuário com CPF {cpf} não encontrado")

    trainings = crud.get_trainings(db, skip=skip, limit=limit, order_by=order_by, cpf=cpf)
    return trainings

