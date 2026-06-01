from fastapi import APIRouter, HTTPException, Depends
from app.config.database import get_db
from app. schemas.codigo_paises import CodigoPaisesCreate
from sqlalchemy.orm import Session
from app.models.codigo_paises import CodigoPaises

router = APIRouter(prefix="/codigo_paises", tags=["Codigos de paises"])

@router.post("/")
def crear_codigo(datos_entrada:CodigoPaisesCreate, db:Session=Depends(get_db)):
    nuevo_codigo = CodigoPaises(
        pais=datos_entrada.pais,
        codigo_pais=datos_entrada.codigo_pais
    )
    try:
        db.add(nuevo_codigo)
        db.commit()
        db.refresh(nuevo_codigo)
        return {"mensaje":"guardado correctamente", "datos": nuevo_codigo}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.get("/")
def obtener_codigos(db:Session = Depends(get_db)):
    try:
        codigos=db.query(CodigoPaises).all()
        return codigos
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.get("/{id}")
def obtener_codigo(id:int, db:Session = Depends(get_db)):
    try:
        codigo = db.query(CodigoPaises).filter(CodigoPaises.codigo_pais_id==id).first()
        if not codigo:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        return codigo
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.delete("/{id}")
def borrar_codigo(id:int, db:Session = Depends(get_db)):
    try:
        codigo = db.query(CodigoPaises).filter(CodigoPaises.codigo_pais_id==id).first() 
        if not codigo:
            raise HTTPException (status_code=404 , detail="no se encontro el elemento")
        db.delete(codigo)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.put("/{id}")
def actualizar_codigo(id:int,datos_entrada: CodigoPaisesCreate, db:Session=Depends(get_db)):
    try:
        codigo_actualizado = db.query(CodigoPaises).filter(CodigoPaises.codigo_pais_id==id).first()
        if not codigo_actualizado:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        codigo_actualizado.pais=datos_entrada.pais
        codigo_actualizado.codigo_pais=datos_entrada.codigo_pais
        db.commit()
        db.refresh(codigo_actualizado)
        return {"mensaje": "Actualizado correctamente", "datos": codigo_actualizado}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error {str(e)}")