# los esquemas son la forma en la que se validaran los datos que entran a la BD, de modo que no vayan a pasar con error
#esto se hace con pydantic

#En lugar de traer cosas de SQLAlchemy, traemos BaseModel desde la librería pydantic.

from pydantic import BaseModel

# Se suele poner el sufijo "Create" para saber que es para crear
class AnunciosCreate(BaseModel): 
    anuncio: str     # Nota que aquí usamos los tipos de datos nativos de Python en minúscula
    descripcion: str
    adjuntos: str | None = None
    registra: int
    
    #Pydantic asume que todos esos campos son obligatorios, pero con | None = None podemos hacer que alguno sea opcional