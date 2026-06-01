from fastapi import APIRouter, HTTPException
from app.schemas.nacionalidades import NacionalidadesCreate
from fastapi import Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.nacionalidades import Nacionalidades


router = APIRouter(prefix="/nacionalidades", tags=["Nacionalidades"])

@router.post("/")
def crear_nacionalidad(datos_entrada: NacionalidadesCreate, db:Session = Depends(get_db)):
    nueva_nacionalidad = Nacionalidades(
        nacionalidad = datos_entrada.nacionalidad
    )
    try: 
        db.add(nueva_nacionalidad)
        db.commit()
        db.refresh(nueva_nacionalidad)
        return{"mensaje":"Nacionalidad guardada","datos":nueva_nacionalidad}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error al guardar: {str(e)}")
    
@router.get("/")
def obtener_nacionalidades(db: Session=Depends(get_db)):
    try:
        return db.query(Nacionalidades).all()
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Ocurrio un error al buscar {str(e)}")
    

@router.get("/{id}")
def obtener_nacionalidad(id: int, db: Session=Depends(get_db)):
    try:
        nacionalidad=db.query(Nacionalidades).filter(Nacionalidades.nacionalidad_id==id).first()
        if not nacionalidad:
            raise HTTPException (status_code=404, detail=f"la nacionalidad no existe")
        return nacionalidad
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Ocurrio un error al buscar {str(e)}")
    
@router.delete("/{id}")
def borrar_nacionalidad(id: int, db: Session=Depends(get_db)):
    try:
        nacionalidad=db.query(Nacionalidades).filter(Nacionalidades.nacionalidad_id==id).first()
        if not nacionalidad:
            raise HTTPException (status_code=404, detail=f"la nacionalidad no existe")
        db.delete(nacionalidad)
        db.commit()
        return {"mensaje": "Nacionalidad borrada"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error al buscar {str(e)}")
    
    
@router.put("/{id}")
def actualizar_nacionalidad(datos_entrada: NacionalidadesCreate, id: int, db: Session=Depends(get_db)):
    try:
        nacionalidad=db.query(Nacionalidades).filter(Nacionalidades.nacionalidad_id==id).first()
        if not nacionalidad:
            raise HTTPException(status_code=404, detail="No se encontro la nacionalidad")
        nacionalidad.nacionalidad=datos_entrada.nacionalidad
        db.commit()
        db.refresh(nacionalidad)
        return {"mensaje": "Actualizado correctamente", "datos": nacionalidad}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Error al actualizar {str(e)}")