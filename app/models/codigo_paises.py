from sqlalchemy import Column, Integer, String
from app.config.database import Base

class CodigoPaises(Base):
    __tablename__="codigo_paises"
    codigo_pais_id= Column(Integer, primary_key=True)
    pais =Column(String(50))
    codigo_pais= Column(String(6))