from sqlalchemy import create_engine #este sirve especificamente para pasar la URL de la BD a texto
from sqlalchemy.orm import sessionmaker #Esta es una función que configura cómo se van a comportar las conexiones. Se le pasan parámetros nombrados (argumentos clave-valor).
from sqlalchemy.ext.declarative import declarative_base #Es una función que devuelve una clase. No requiere parámetros para empezar, su sintaxis es: Base = declarative_base()
from app.config.config import enviroment

#la f es que es un f-string (cadena de texto con formato)
DATABASE_URL= f"mysql+mysqlconnector://{enviroment.DB_USER}:{enviroment.DB_PASSWORD}@{enviroment.DB_HOST}:{enviroment.DB_PORT}/{enviroment.DB_NAME}"
#en una variable creamos el URL de conexion a la base de datos con el formato user:pass@host:port/db
#y abrimos el motor para realizar la conexion
motor= create_engine(DATABASE_URL)
configuradorSesiones = sessionmaker(autocommit=False, autoflush=False, bind=motor)
#autocommit=False desactiva que guarde cosas en la bd sin mi autorizacion
#autoflush evita enviar consultas antes de tiempo
#amarra la sesion al motor creado

Base = declarative_base() #sirve para que al momento de crear las tablas en python, hereden informacion de MySQL

def get_db():
    db=configuradorSesiones()
    try:
        yield db #yield es un return te,poral que mantiene la funcion en pausa mientras se usa
    finally:
        db.close #luego que se realiza la funcion la cierra