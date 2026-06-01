from sqlalchemy import Numeric, Integer, Column, ForeignKey
from app.config.database import Base

class CostosParqueadero(Base):
    __tablename__="costos_parqueadero"
    costo_parqueadero_id = Column(Integer, primary_key=True)
    tipo_cobro_id = Column(Integer, ForeignKey("tipos_cobros_parqueadero.tipo_cobro_id"))
    costo = Column(Numeric(precision=12, scale=2))