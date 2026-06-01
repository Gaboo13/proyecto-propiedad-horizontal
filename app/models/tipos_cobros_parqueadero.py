from sqlalchemy import Column, Integer, String
from app.config.database import Base

class TiposCobroParqueadero(Base):
    __tablename__="tipos_cobros_parqueadero"
    tipo_cobro_id = Column(Integer, primary_key=True)
    periocidad = Column(String(25))
    tipo = Column(String(25))