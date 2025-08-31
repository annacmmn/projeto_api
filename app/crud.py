from sqlalchemy.orm import Session
from app import models, schemas

def get_trainings(db: Session, skip: int = 0, limit: int = 10, order_by: str = "id", cpf: str = None):
    query = db.query(models.Training)
    if cpf:
        query = query.filter(models.Training.cpf == cpf)
    query = query.order_by(getattr(models.Training, order_by))
    return query.offset(skip).limit(limit).all()
