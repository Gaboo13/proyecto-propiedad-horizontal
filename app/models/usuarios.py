from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.sql import func
from app.config.database import Base

class Usuarios(Base):
    __tablename__="usuarios"
    usuario_id = Column(Integer, primary_key=True)
    nombres = Column(String(25))
    apellidos = Column(String(25))
    fecha_nacimiento = Column(Date)
    documento_id  = Column(Integer, ForeignKey("tipos_documento.documento_id"))
    numero_documento  = Column(String(20))
    nacionalidad_id  = Column(Integer, ForeignKey("nacionalidades.nacionalidad_id") )
    telefono = Column(String(20)) 
    correo  = Column(String(20))
    codigo_pais_id  = Column(Integer, ForeignKey("codigo_paises.codigo_pais_id"))
    rol_id  = Column(Integer, ForeignKey("roles.rol_id"))
    contrasenia = Column(String(50))