from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from sqlalchemy.sql import func
from app.config.database import Base

class BitacoraPaquetes(Base):
    __tablename__="bitacora_paquetes"
    paquete_id =Column(Integer, primary_key=True)
    entrega = Column(String(50))
    propiedad_id = Column(Integer, ForeignKey("propiedades.propiedad_id"))
    fecha_entrada = Column (DateTime, default=func.now())
    fecha_salida = Column (DateTime)
    registra = Column(Integer, ForeignKey("usuarios.usuario_id"))
    recibe = Column(Integer, ForeignKey("usuarios.usuario_id"))
    firma_entrega = Column(String(255))
    observaciones = Column(String(255))