from sqlalchemy import Integer, String, DateTime, Numeric, ForeignKey, Column
from sqlalchemy.sql import func
from app.config.database import Base

class Anuncios(Base):
    __tablename__="anuncios"
    anuncio_id= Column(Integer, primary_key=True)
    anuncio= Column(String(255))
    descripcion = Column(String(500)) 
    adjuntos = Column(String(500))
    fecha = Column(DateTime, default=func.now())
    registra = Column(Integer, ForeignKey("usuarios.usuario_id"))