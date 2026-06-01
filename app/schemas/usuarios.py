from pydantic import BaseModel
from datetime import date
class UsuariosCreate(BaseModel):
    nombres: str
    apellidos: str
    fecha_nacimiento: date
    documento_id: int
    numero_documento: str
    nacionalidad_id: int
    telefono: int
    correo: str
    codigo_pais_id: int
    rol_id: int
    contrasenia: str