from fastapi import APIRouter, HTTPException, Depends
from app.schemas.tipos_documento import TiposDocumentoCreate
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.tipos_documento import TiposDocumento

router = APIRouter(prefix="/tipos_documento", tags=["Tipos de documento"])


@router.post("/")
def crear_tipo_documento (datos_entrada: TiposDocumentoCreate, db :Session=Depends(get_db)):
    nuevo_documento= TiposDocumento(
        codigo=datos_entrada.codigo,
        tipo=datos_entrada.tipo
    )
    try:
        db.add (nuevo_documento)
        db.commit()
        db.refresh(nuevo_documento)
        return {"mensaje":"guardado correctamente", "datos": nuevo_documento}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    

@router.get("/")
def obtener_tipos_documento(db : Session=Depends(get_db)):
    try: 
        tipos_documento = db.query(TiposDocumento).all()
        return tipos_documento
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")

@router.get("/{id}")
def obtener_tipo_documento(id: int, db : Session= Depends(get_db)):
    try:
        tipo_documento = db.query(TiposDocumento).filter(TiposDocumento.documento_id==id).first()
        if not tipo_documento:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        return tipo_documento
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")


@router.delete("/{id}")
def borrar_tipo_documento(id: int, db : Session= Depends(get_db)):
    try: 
        tipo_documento = db.query(TiposDocumento).filter(TiposDocumento.documento_id==id).first()
        if not tipo_documento:
            raise HTTPException (status_code=404 , detail="no se encontro el elemento")
        db.delete(tipo_documento)
        db.commit()
        return {"mensaje":"Elemento borrado" }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error {str(e)}")
    
@router.put("/{id}")
def actualizar_documento(datos_entrada:TiposDocumentoCreate ,id:int, db:Session=Depends(get_db)):
    try:
        tipo_documento = db.query(TiposDocumento).filter(TiposDocumento.documento_id==id).first()
        if not tipo_documento:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        tipo_documento.codigo=datos_entrada.codigo,
        tipo_documento.tipo=datos_entrada.tipo
        db.commit()
        db.refresh(tipo_documento)
        return {"mensaje": "Actualizado correctamente", "datos": tipo_documento}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error {str(e)}")