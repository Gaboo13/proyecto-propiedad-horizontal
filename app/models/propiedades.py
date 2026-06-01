from sqlalchemy import Integer, String, Column
from app.config.database import Base

class Propiedades(Base):
    __tablename__="propiedades"
    propiedad_id =Column(Integer, primary_key=True)
    bloque =Column(String(10))
    numero =Column(String(10))