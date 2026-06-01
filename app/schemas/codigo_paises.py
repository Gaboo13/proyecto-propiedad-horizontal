from pydantic import BaseModel

class CodigoPaisesCreate(BaseModel):
    pais: str
    codigo_pais: str 