from sqlalchemy import Integer, String, DateTime, Column, ForeignKey
from sqlalchemy.sql import func
from app.config.database import Base

class BitacoraVisitas(Base):
    __tablename__="bitacora_visitas"
    visita_id =Column(Integer, primary_key= True)
    nombre_visitante = Column(String(25))
    apellido_visitante  = Column(String(25))
    documento_id = Column(Integer, ForeignKey("tipos_documento.documento_id"))
    numero_documento = Column(String(20))
    nacionalidad_id =Column(Integer, ForeignKey("nacionalidades.nacionalidad_id"))
    placa_vehiculo = Column(String(10))
    fecha_entrada = Column(DateTime, default=func.now())
    fecha_salida =Column(DateTime)
    propiedad_id = Column(Integer, ForeignKey("propiedades.propiedad_id"))
    parqueadero_id = Column(Integer, ForeignKey("parqueaderos.parqueadero_id"))
    tipo_cobro_id = Column(Integer, ForeignKey("tipos_cobros_parqueadero.tipo_cobro_id"))
    registra = Column(Integer, ForeignKey("usuarios.usuario_id"))