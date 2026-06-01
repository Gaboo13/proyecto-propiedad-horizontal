from sqlalchemy import Integer, Column, ForeignKey,  Boolean, String
from app.config.database import Base

class Parqueadero(Base):
    __tablename__="parqueaderos"
    parqueadero_id = Column(Integer, primary_key=True)
    parqueadero = Column(String(5))
    zona = Column(String(20))
    estado = Column(Boolean, default=False)
    parqueadero_tipo_id = Column(Integer, ForeignKey("tipos_parqueadero.parqueadero_tipo_id"))