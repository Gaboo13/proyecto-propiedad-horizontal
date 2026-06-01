from sqlalchemy import Integer, String, DateTime, Column, ForeignKey
from sqlalchemy.sql import func
from app.config.database import Base

class BitacoraParqueadero(Base):
    __tablename__="bitacora_parqueadero"
    bitacora_parqueadero_id = Column(Integer, primary_key=True)
    parqueadero_id = Column(Integer, ForeignKey("parqueaderos.parqueadero_id"))
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.vehiculo_id"))
    fecha_ingreso = Column(DateTime, default=func.now())
    fecha_salida = Column(DateTime)
    registro  = Column(Integer, ForeignKey("usuarios.usuario_id"))