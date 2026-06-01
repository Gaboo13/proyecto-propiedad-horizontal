#Reglas que exige SQLAlchemy
#toda clase que represente una tabla debe llevar "Base (variable usada en database.py)" al lado de su nombre, para que SQLAlchemy lo comprenda
#las clases deben llamarse igual a la tabla usando tablename = "tabla"
#cada campo de la BD es una variable igualada a la funcion Column().inside
#Los tipos de datos son los de SQLAlchemy: Integer,String(longitud),Boolean...

from sqlalchemy import Column, Integer, String
from app.config.database import Base

class TiposDocumento(Base):
    __tablename__="tipos_documento"
    documento_id= Column(Integer, primary_key=True)
    codigo = (String(10))
    tipo = Column(String(50))
    #el orden es: Nombre de la variable, = , Column, tipo de dato, configuraciones