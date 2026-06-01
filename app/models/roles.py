from sqlalchemy import String, Column, Integer
from app.config.database import Base

class Roles(Base):
    __tablename__="roles"
    rol_id= Column(Integer,primary_key=True)
    rol = Column(String(20))