from sqlalchemy import Integer, Column, Numeric
from app.config.database import Base

class CobrosAdministracion(Base):
    __tablename__="cobros_administracion"
    cobro_administracion_id=Column(Integer, primary_key=True)
    valor = Column(Numeric(precision=12, scale=2))