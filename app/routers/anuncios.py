from fastapi import APIRouter #main.py es la regleta principal de electricidad, y los APIRouter son los enchufes que le vas a conectar.

from fastapi import Depends #esto lo que hara sera inyectar a la BD
from sqlalchemy.orm import Session #le dice a python cual es la variable de la bd

from fastapi import HTTPException #Para poder hacer rolback

from app.config.database import get_db
from app.models.anuncios import Anuncios #modelo de sqlalchemy
from app.schemas.anuncios import AnunciosCreate


router = APIRouter(prefix="/anuncios", tags=["Anuncios"])

#APIRouter() Es una clase de FastAPI que crea un "mini-servidor" de rutas. Funciona exactamente igual que la variable app de tu main.py, pero está diseñado para vivir en un archivo secundario y luego ser exportado.

#prefix="/anuncios" Este parámetro define una ruta base para absolutamente todas las funciones que programes dentro de ese archivo, para no tener que hacerlo en cada http sentence

#tags=["Anuncios"] Este parámetro es exclusivo para tu documentación (Swagger UI).


@router.post("/")
def crear_anuncio(datos_entrada: AnunciosCreate, db:Session=Depends(get_db)):
    # PASO A: Crear una instancia del MODELO de SQLAlchemy usando los datos del ESQUEMA
    nuevo_anuncio=Anuncios(
        anuncio=datos_entrada.anuncio,
        descripcion=datos_entrada.descripcion,
        adjuntos=datos_entrada.adjuntos,
        registra=datos_entrada.registra
        
    )
    try:
        
        # PASO B: Decirle a la sesión que agregue ese objeto al túnel
        db.add(nuevo_anuncio)
        
        # PASO C: Confirmar los cambios en MySQL (Hacer el Commit)
        db.commit()
        
        # PASO D: Refrescar nuestro objeto para que MySQL le asigne el ID autoincremental
        db.refresh(nuevo_anuncio)
        
        # PASO E: Retornar el objeto guardado
        return {"mensaje":"anuncio guardado", "datos": nuevo_anuncio}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error al guardar: {str(e)}")
    
    
@router.get("/")
def obtener_anuncios(db: Session=Depends(get_db)):
    try:
        return db.query(Anuncios).all()
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"ocurrio un error al buscar: {str(e)}")
    
@router.get("/{id}")
def obtener_anuncio(id: int ,db: Session=Depends(get_db)):
    try:
        anuncio = db.query(Anuncios).filter(Anuncios.anuncio_id == id).first()
        if not anuncio:
                raise HTTPException(status_code=404, detail=f"el anuncio no existe")
            
        return anuncio
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"error buscando el anuncio: {str(e)}")
    
    
@router.delete("/{id}")
def borrar_anuncio(id: int, db: Session=Depends(get_db)):
    try:
        anuncio = db.query(Anuncios).filter(Anuncios.anuncio_id == id).first()
        if not anuncio:
            raise HTTPException(status_code=404, detail=f"No se encontro el anuncio")
        db.delete(anuncio)
        db.commit()
        return {"mensaje":"Elemento borrado: ", "elemento":anuncio  }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"error borrando el anuncio: {str(e)}")
    
@router.put("/{id}")
def actualizar_anuncio(datos_entrada: AnunciosCreate, id: int, db: Session=Depends(get_db)):
    try:
        # basicamente hacemos una query en la cual filtramos la clase Anuncios y comparamos el ID
        anuncio = db.query(Anuncios).filter(Anuncios.anuncio_id == id).first()
        if not anuncio:
            raise HTTPException(status_code=404, detail=f"No se encontro el anuncio")
        
        #anuncio (la variable) es el objeto que trajiste de la base de datos mediante la consulta: db.query(Anuncios).filter(...).first().
        #Al poner el punto (.), estás accediendo a los atributos (o columnas) de ese objeto específico que vive en la memoria de Python, pero que está "conectado" a una fila real en tu base de datos MySQL.
        
        anuncio.anuncio=datos_entrada.anuncio,
        anuncio.descripcion=datos_entrada.descripcion,
        anuncio.adjuntos=datos_entrada.adjuntos,
        anuncio.registra=datos_entrada.registra

        db.commit()
        db.refresh(anuncio)
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Error al actualizar: {str(e)}")