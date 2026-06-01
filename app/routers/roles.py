from fastapi import APIRouter, HTTPException, Depends
from app.schemas.roles import RolesCreate
from app.models.roles import Roles
from app.config.database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/roles",tags=["roles"])

@router.post("/")
def crear_rol(datos_entrada:RolesCreate, db:Session = Depends(get_db)):
    nuevo_rol = Roles(
        rol = datos_entrada.rol 
    )
    try:
        db.add(nuevo_rol)
        db.commit()
        db.refresh(nuevo_rol)
        return{"mensaje":"guardado correctamente", "datos":nuevo_rol}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.get("/")
def roles(db:Session = Depends(get_db)):
    try:
        obtener_roles=db.query(Roles).all()
        return obtener_roles
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
    
@router.get("/{id}")
def obtener_rol(id: int, db:Session=Depends(get_db)):
    try:
        rol = db.query(Roles).filter(Roles.rol_id==id).first()
        if not rol:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        return rol
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.delete("/{id}")
def borrar_rol(id:int, db:Session=Depends(get_db)):
    try:
        rol=db.query(Roles).filter(Roles.rol_id==id).first()
        if not rol:
            raise HTTPException(status_code=404,detail="No se encontro el elemento")
        db.delete(rol)
        db.commit()
        return {"mensaje":"Elemento borrado" }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error {str(e)}")
    
@router.put("/{id}")
def actualizar_rol(datos_entrada: RolesCreate, id: int, db: Session=Depends(get_db)):
    try:
        rol= db.query(Roles).filter(Roles.rol_id==id).first()
        if not rol:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        rol.rol=datos_entrada.rol
        db.commit()
        db.refresh(rol)
        return{"mensaje":"Actualizado correctamente", "datos":rol }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error {str(e)}")