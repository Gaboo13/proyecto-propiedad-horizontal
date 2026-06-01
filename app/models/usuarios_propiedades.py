from sqlalchemy import Integer, Column, ForeignKey
from app.config.database import Base

class UsuariosPropiedades(Base):
    __tablename__="usuarios_propiedades"
    usuario_id = Column(Integer, ForeignKey("usuarios.usuario_id"), primary_key=True)
    propiedad_id  = Column(Integer, ForeignKey("propiedades.propiedad_id"), primary_key=True)