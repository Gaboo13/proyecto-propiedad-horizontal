from sqlalchemy import Integer, String, DateTime, Numeric, Boolean, ForeignKey, Column
from sqlalchemy.sql import func
from app.config.database import Base

class Reservas(Base):
    __tablename__="reservas"
    reserva_id = Column(Integer, primary_key=True)
    id_zona = Column(Integer, ForeignKey("zonas_comunes.id_zona"))
    propiedad_id = Column(Integer, ForeignKey("propiedades.propiedad_id"))
    fecha_reserva = Column(DateTime)
    fecha_entrega = Column(DateTime)
    estado = Column(Boolean)
    aprueba = Column(Integer, ForeignKey("usuarios.usuario_id"))
    tarifa_zona_comun_id = Column(Integer, ForeignKey("tarifas_zonas_comunes.tarifa_zona_comun_id"))
    valor_pagado = Column(Numeric(precision=12,scale=2))
    observaciones = Column(String(25))