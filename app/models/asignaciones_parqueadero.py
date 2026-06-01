from sqlalchemy import String, Integer, Column, ForeignKey
from app.config.database import Base

class AsignacionesParqueadero(Base):
    __tablename__="asignaciones_parqueadero"
    asignacion_id = Column(Integer, primary_key=True )
    parqueadero_id = Column(Integer, ForeignKey("parqueaderos.parqueadero_id"))
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.vehiculo_id") )
    registro = Column(Integer, ForeignKey("usuarios.usuario_id") )