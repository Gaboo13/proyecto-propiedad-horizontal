from sqlalchemy import Integer, String, DateTime, Numeric, Boolean, ForeignKey, Column
from sqlalchemy.sql import func
from app.config.database import Base

class ZonasComunes(Base):
    __tablename__="zonas_comunes"
    id_zona = Column(Integer, primary_key=True)
    zona = Column(String(25))
    estado = Column(Boolean)