from sqlalchemy import Integer, String, Date, Numeric, ForeignKey, Column
from app.config.database import Base

class EstadosCuenta(Base):
    __tablename__="estados_cuenta"
    estado_cuenta_id= Column(Integer, primary_key=True)
    estado= Column(String(20))
    propiedad_id=Column(Integer, ForeignKey("propiedades.propiedad_id"))
    fecha_Vencimiento= Column(Date)
    total_administracion_vencida = Column(Numeric(precision=12, scale=2))
    total_parqueadero_vencido = Column(Numeric(precision=12, scale=2))
    porcentaje_intereses = Column(Numeric(precision=10, scale=2))
    mes=Column(Integer)
    anio = Column(Integer)