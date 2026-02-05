from asyncio.log import logger
import os
from pydoc_data.topics import topics
from Errors.error_handler import MissingEnvironmentVariable
from dotenv import dotenv_values

"""
Módulo con las variables de entorno necesarias para la aplicación, dichas variables pueden estar configuradas de manera 
local en un archivo .env, para fines de desarrollo y por seguridad el .env no esta dentro del commit de los archivos
"""

config_env = {
    **dotenv_values(".env"),  # Carga variables desde el archivo .env
    **os.environ  # Sobrescribe con variables de entorno del sistema
}

try:
    db_user = os.environ["SQL_USER"]
    db_pass = os.environ["SQL_PASSWORD"]
    db_name = os.environ["SQL_DATABASE"]
    db_host = os.environ["SQL_SERVER"]
    db_port = os.environ["SQL_PORT"]
    db_driver = os.environ["SQL_DRIVER"]
    pool_recycle = int(os.environ.get('POOL_RECYCLE_DB', 1800))
    pool_size = int(os.environ.get('POOL_SIZE_DB', 100))
    max_overflow = int(os.environ.get('MAX_OVERFLOW_DB', 1))
except KeyError as e:
    raise MissingEnvironmentVariable(f"No se encuentra configurada la variable de entorno [{e.args[0]}] revisar el archivo local .env")