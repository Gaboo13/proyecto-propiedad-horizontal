from pydantic import BaseModel

class PropiedadesCreate(BaseModel):
    bloque:str | None = None
    numero:str | None = None
    