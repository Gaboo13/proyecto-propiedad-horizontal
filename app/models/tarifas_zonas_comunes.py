from sqlalchemy import Integer, String, DateTime, Numeric, Boolean, ForeignKey, Column
from app.config.database import Base

class TarifasZonasComunes(Base):
    __tablename__="tarifas_zonas_comunes"
    tarifa_zona_comun_id = Column(Integer, primary_key=True)
    id_zona = Column(Integer, ForeignKey("zonas_comunes.id_zona"))
    nombre_tarifa = Column(String(25) )
    valor = Column(Numeric(precision=12, scale=2))