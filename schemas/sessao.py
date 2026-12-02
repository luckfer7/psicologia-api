from pydantic import BaseModel
from datetime import datetime
from enum import Enum

class StatusSessao(str, Enum):
    agendada = "agendada"
    realizada = "realizada"
    cancelada = "cancelada"
    faltou = "faltou"
class SessaoCreate(BaseModel):
    data_horario: datetime
    # anotacao: str 
    paciente_id: int
    status: StatusSessao

