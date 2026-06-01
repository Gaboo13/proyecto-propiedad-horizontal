from sqlalchemy import Integer, String, Column
from app.config.database import Base

class TiposVehiculos(Base):
    __tablename__= "tipos_vehiculo"
    vehiculo_tipo_id = Column(Integer, primary_key=True)
    tipo = Column(String(25))