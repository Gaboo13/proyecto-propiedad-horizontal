from sqlalchemy import Integer, String, ForeignKey, Column
from app.config.database import Base

class Vehiculos(Base):
    __tablename__="vehiculos"
    vehiculo_id= Column(Integer, primary_key=True)
    placa = Column(String(25))
    marca = Column(String(30))
    modelo = Column(String(30))
    vehiculo_tipo_id = Column(Integer, ForeignKey("tipos_vehiculo.vehiculo_tipo_id"))
    usuario_id = Column(Integer, ForeignKey("usuarios.usuario_id"))
