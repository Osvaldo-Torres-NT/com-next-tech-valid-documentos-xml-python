import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import quote_plus
from Config.settings import db_host,db_user,db_pass,db_name,db_port,pool_recycle,pool_size,max_overflow

SQL_SERVER_CONFIG = {
    'server': db_host,
    'database': db_name,
    'username': db_user,
    'password': db_pass,
    'port': db_port,
    'driver': 'ODBC Driver 18 for SQL Server',
}

conn_str = (
    f"mssql+pyodbc://{quote_plus(SQL_SERVER_CONFIG['username'])}:{quote_plus(SQL_SERVER_CONFIG['password'])}@"
    f"{SQL_SERVER_CONFIG['server']},{SQL_SERVER_CONFIG['port']}/{SQL_SERVER_CONFIG['database']}?"
    f"driver={SQL_SERVER_CONFIG['driver'].replace(' ', '+')}&TrustServerCertificate=yes"
)

def create_engine_special():
    flag = False
    ret = 0
    while not flag and ret <= 5:
        try:
            engine = create_engine(conn_str, pool_recycle=int(pool_recycle), pool_pre_ping=True, pool_size=int(pool_size), max_overflow=int(max_overflow))
            with engine.connect() as conn:
                conn.execute(text('SELECT 1'))
            flag = True
            return engine
        except Exception as e:
            print("error query SQL Server:", str(e))
            print(f"Intento de conexion: {ret}")
            ret += 1

db_session = sessionmaker(autocommit=False, autoflush=False, bind=create_engine_special())
session = db_session()
Base = declarative_base()