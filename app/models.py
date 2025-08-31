from sqlalchemy import Column, Integer, String
from app.database import Base

class Training(Base):
    __tablename__ = "trainings"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    cpf = Column(String, index=True)