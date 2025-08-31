from pydantic import BaseModel

class TrainingBase(BaseModel):
    title: str
    description: str
    cpf: str

class TrainingCreate(TrainingBase):
    pass

class Training(TrainingBase):
    id: int

    class Config:
        orm_mode = True