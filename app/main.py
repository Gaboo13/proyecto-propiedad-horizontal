# vamos a trabajar con el main.py, la idea es llamar el Framework
from fastapi import FastAPI
# tambien llamamos la BD y el motor de la misma
from app.config.database import Base, motor

#El siguiente paso es que sqlalchemy cree las tablas que no existen, para ello las debe leer antes de encender el motor de bd, entonces hay que importar todos los modelos
from app.models.anuncios import *
from app.models.asignaciones_parqueadero import *
from app.models.bitacora_paquetes import *
from app.models.bitacora_visitas import *
from app.models.bitacora_parqueadero import *
from app.models.cobros_administracion import *
from app.models.codigo_paises import *
from app.models.costos_parqueadero import *
from app.models.estados_cuenta import *
from app.models.nacionalidades import *
from app.models.parqueaderos import *
from app.models.pqrs import *
from app.models.propiedades import *
from app.models.recibos_caja import *
from app.models.reservas import *
from app.models.roles import *
from app.models.tarifas_zonas_comunes import *
from app.models.tipos_cobros_parqueadero import *
from app.models.tipos_documento import *
from app.models.tipos_parqueadero import *
from app.models.tipos_vehiculo import *
from app.models.usuarios_propiedades import *
from app.models.usuarios import *
from app.models.vehiculos import *
from app.models.zonas_comunes import *

#tambien es importante importar las rutas (las conexiones) a la regleta principal

from app.routers import anuncios
from app.routers import codigo_paises
from app.routers import nacionalidades
from app.routers import tipos_documento
from app.routers import roles
from app.routers import usuarios
from app.routers import propiedades
#ahora lo que hacemos es crear la variable que iniciara la api 

app = FastAPI(title=("API Propiedad Horizontal"))

#y creamos las tablas:, 
Base.metadata.create_all(bind=motor)
#.metadata: Es un objeto contenedor que colecciona y guarda de forma automática la estructura, campos y tipos de datos de todas las tablas que declaraste bajo esa clase Base
#bind=motor: Especifica el conector (el engine o motor) que debe usar para comunicarse con la base de datos



#y es importante conectar el primer router:
app.include_router(anuncios.router)
app.include_router(codigo_paises.router)
app.include_router(nacionalidades.router)
app.include_router(tipos_documento.router)
app.include_router(roles.router)
app.include_router(propiedades.router)
app.include_router(usuarios.router)

# a continuacion vamos a hacer nuestro primer EndPoint, que nos muestre que todo funciona:
@app.get("/")
def raiz():
    return{"mensaje":"El servidor se pudo levantar satisfactoriamente"}

#ya para iniciar el servidor, usamos esto: uvicorn app.main:app --reload

#tambien podemos revisar la documentacion (El swagger) desde aqui: http://127.0.0.1:8000/docs#/ 

