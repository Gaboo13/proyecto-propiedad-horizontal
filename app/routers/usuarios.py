from fastapi import APIRouter, HTTPException, Depends
from app.schemas.usuarios import UsuariosCreate
from app.models.usuarios import Usuarios
from app.config.database import get_db
from sqlalchemy.orm import Session
from app.utils.hash import Hash
router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.post("/")
def crear_usuario(datos_entrada: UsuariosCreate, db:Session=Depends(get_db)):
    
    contrasenia_hash = Hash.bcrypt(datos_entrada.contrasenia)
    nuevo_usuario=Usuarios(
        nombres = datos_entrada.nombres,
        apellidos = datos_entrada.apellidos,
        fecha_nacimiento=datos_entrada.fecha_nacimiento,
        numero_documento=datos_entrada.numero_documento,
        nacionalidad_id=datos_entrada.nacionalidad_id,
        telefono=datos_entrada.telefono,
        correo=datos_entrada.correo,
        codigo_pais_id=datos_entrada.codigo_pais_id,
        rol_id=datos_entrada.rol_id,
        contrasenia=contrasenia_hash
    )
    try:
        db.add(nuevo_usuario)
        db.commit()
        db.refresh(nuevo_usuario)
        return{"mensaje":"guardado correctamente", "datos":nuevo_usuario}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.get("/")
def obtener_usuarios(db:Session=Depends(get_db)):
    try:
        obtener_usuarios= db.query(Usuarios).all()
        return obtener_usuarios
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.get("/{id}")
def obtener_usuario(id:int, db:Session=Depends(get_db)):
    try:
        usuario = db.query(Usuarios).filter(Usuarios.usuario_id==id).first()
        if not usuario:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        return usuario
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.delete("/{id}")
def borrar_usuario(id:int, db:Session=Depends(get_db)):
    try:
        usuario = db.query(Usuarios).filter(Usuarios.usuario_id==id).first()
        if not usuario:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        db.delete(usuario)
        db.commit()
        return {"mensaje":"Elemento borrado" }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"ocurrio un error {str(e)}")
    
@router.put("/{id}")
def actualizar_usuario(datos_entrada: UsuariosCreate, id: int, db:Session=Depends(get_db)):
    try:
        usuario=db.query(Usuarios).filter(Usuarios.usuario_id==id).first()
        if not usuario:
            raise HTTPException (status_code=404, detail="no se encontro el elemento")
        if not Hash.verify(datos_entrada.contrasenia, usuario.contrasenia):
            usuario.contrasenia=Hash.bcrypt(datos_entrada.contrasenia)       
        usuario.nombres=datos_entrada.nombres
        usuario.apellidos=datos_entrada.apellidos
        usuario.fecha_nacimiento=datos_entrada.fecha_nacimiento
        usuario.numero_documento=datos_entrada.numero_documento
        usuario.nacionalidad_id=datos_entrada.nacionalidad_id
        usuario.telefono=datos_entrada.telefono
        usuario.correo=datos_entrada.correo
        usuario.codigo_pais_id=datos_entrada.codigo_pais_id
        usuario.rol_id=datos_entrada.rol_id
        db.commit()
        db.refresh(usuario)
        return {"mensaje": "Actualizado correctamente", "datos": usuario}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=f"Ocurrio un error {str(e)}")