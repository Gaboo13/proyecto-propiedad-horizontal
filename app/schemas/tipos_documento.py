from pydantic import BaseModel

class TiposDocumentoCreate(BaseModel):
    codigo: str
    tipo: str