from sqlalchemy import String, Boolean, Integer, ForeignKey, Column
from app.config.database import Base

class TiposParqueadero(Base):
    __tablename__= "tipos_parqueadero"
    parqueadero_tipo_id = Column(Integer, primary_key=True)
    tipo = Column(String(25))