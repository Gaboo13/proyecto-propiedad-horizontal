from sqlalchemy import Integer, String, Column
from app.config.database import Base

class Nacionalidades(Base):
    __tablename__="nacionalidades"
    nacionalidad_id = Column(Integer, primary_key=True)
    nacionalidad = Column(String(30))