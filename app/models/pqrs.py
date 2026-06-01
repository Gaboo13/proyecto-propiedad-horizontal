from sqlalchemy import Integer, String, DateTime, Numeric, ForeignKey, Column
from sqlalchemy.sql import func
from app.config.database import Base


class Pqrs(Base):
    __tablename__="pqrs"
    pqrs_id = Column(Integer, primary_key=True)
    titulo= Column(String(255))
    descripcion = Column(String(500)) 
    adjuntos = Column(String(500))
    fecha = Column(DateTime, default=func.now())
    registra = Column(Integer, ForeignKey("usuarios.usuario_id"))
    estado = Column(String(20))