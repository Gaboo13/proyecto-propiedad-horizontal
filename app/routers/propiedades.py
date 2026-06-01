from fastapi import APIRouter, HTTPException, Depends
from app.config.database import get_db
from app.schemas.propiedades import PropiedadesCreate
from app.models.propiedades import Propiedades
from sqlalchemy.orm import Session

router  = APIRouter(prefix="/usuarios",tags=["Usuarios"] )

@router.post("/")
def crear_propiedad(datos_entrada:PropiedadesCreate, db: Session=Depends(get_db)):
    nueva_propiedad = Propiedades(
        bloque = datos_entrada.bloque,
        numero = datos_entrada.numero
    )
    try:
        db.add(nueva_propiedad)
        db.commit()
        db.refresh(nueva_propiedad)
        return {"mensaje":"guardado correctamente", "datos": nueva_propiedad}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.get("/")
def obtener_propiedades(db:Session=Depends(get_db)):
    try:
        propiedades = db.query(Propiedades).all()
        return propiedades
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.get("/{id}")
def obtener_propiedad(id:int, db:Session=Depends(get_db)):
    try:
        propiedad = db.query(Propiedades).filter(Propiedades.propiedad_id==id).first()
        if not propiedad:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        return propiedad
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.delete("/{id}")
def borrar_propiedad(id: int, db:Session=Depends(get_db)):
    try:
        propiedad = db.query(Propiedades).filter(Propiedades.propiedad_id==id).first
        if not propiedad:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        db.delete(propiedad)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")  
    
@router.put("/{id}")
def actualizar_propiedad(datos_entrada : PropiedadesCreate, id: int, db: Session=Depends(get_db)):
    try:    
        propiedad = db.query(Propiedades).filter(Propiedades.propiedad_id).first()
        if not propiedad:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        propiedad.bloque = datos_entrada.bloque
        propiedad.numero = datos_entrada.numero
        db.commit()
        db.refresh(propiedad)
        return {"mensaje": "Actualizado correctamente", "datos": propiedad}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error {str(e)}")