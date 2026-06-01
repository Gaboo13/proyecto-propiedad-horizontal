from sqlalchemy import Integer, String, DateTime, ForeignKey, Column
from sqlalchemy.sql import func
from app.config.database import Base

class RecibosCaja(Base):
    __tablename__="recibos_caja"
    recibos_caja_id =Column(Integer, primary_key=True)
    estado_cuenta_id =Column(Integer, ForeignKey("estados_cuenta.estado_cuenta_id"))
    fecha_pago = Column(DateTime, default=func.now())
    tipo_pago = Column(String(25))
    metodo_pago = Column(String(25))
    soporte_pago = Column(String(255))
    registra  =Column(Integer, ForeignKey("usuarios.usuario_id"))