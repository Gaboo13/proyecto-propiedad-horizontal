from passlib.context import CryptContext

#configuramos el contexto:
#se le pasa el esquema que se encargara de hashear, en este caso bcript
#pero se le pasa tambien que si esto cambia en el futuro no habria lio
pdw_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class Hash:
    #lo usamos para que con solo esta clase se pueda usar siempre
    @staticmethod
    def bcrypt(contrasenia: str):
        return pdw_context.hash(contrasenia)
#Se toma la contraseña.
#Se le añade el salt (caracteres aleatorios).
#Se procesa.
#Se retorna un string largo y seguro (el hash) listo para guardarse en la DB.
    @staticmethod
    def verify(contrasenia_plana, contrasenia_hasheada):
        return pdw_context.verify(contrasenia_plana, contrasenia_hasheada)