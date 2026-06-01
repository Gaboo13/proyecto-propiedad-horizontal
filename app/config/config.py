from pydantic_settings import BaseSettings

class ConfigBase(BaseSettings):
    #aqui es donde se declaran las variables que entran del archivo .env
    DB_USER:str
    DB_PASSWORD:str
    DB_HOST:str
    DB_PORT:str
    DB_NAME:str

    #se configura para decirle donde esta el archivo
    model_config = {'env_file':".env"}


#luego se crea un objeto con esa clase para poder usarlo
enviroment = ConfigBase()

