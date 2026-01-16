import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env
load_dotenv()


class Config:
    ######## POSTGRESQL ########
    # Clave secreta para Flask - CRÍTICO: En producción debe ser una variable de entorno
    # Esta clave se usa para firmar cookies de sesión y tokens CSRF
    # SECRET_KEY = 'clave_super_secreta_segura'

    # URI de conexión a PostgreSQL con el formato:
    # postgresql://[usuario]:[contraseña]@[host]:[puerto]/[base_de_datos]
    # - Usuario: postgres (superusuario de PostgreSQL)
    # - Contraseña: tecservin
    # - Host: localhost (servidor local)
    # - Puerto: 5432 (puerto predeterminado de PostgreSQL)
    # - Base de datos: tecsePrue
    # -SQLALCHEMY_DATABASE_URI = "postgresql://postgres:tecservin@localhost:5432/tecsePrue"

    # Desactiva el sistema de eventos de SQLAlchemy para ahorrar memoria
    # Esto evita que SQLAlchemy rastree modificaciones automáticamente
    # SQLALCHEMY_TRACK_MODIFICATIONS = False

    ######## ORACLE ########
    # === CONFIGURACIÓN DE SEGURIDAD ===
    # En PRODUCCIÓN, jamás hardcodees credenciales en el código
    # Usa variables de entorno para datos sensibles
    SECRET_KEY = os.environ.get('SECRET_KEY') or '[Zu49JprbR##B4f6d|km{;73S^$L%Ss|'

    # # === CONFIGURACIÓN DE ORACLE DATABASE ===
    #Parámetros de conexión Oracle extraídos de variables de entorno
    SQLALCHEMY_DATABASE_URI = "oracle+cx_oracle://system:12345@172.16.2.201:1521/tmail"
    ORACLE_USER = os.environ.get('ORACLE_USER') or 'system'
    ORACLE_PASSWORD = os.environ.get('ORACLE_PASSWORD') or '12345'
    #ORACLE_HOST = os.environ.get('ORACLE_HOST') or '172.16.1.214'  # TEST
    ORACLE_HOST = os.environ.get('ORACLE_HOST') or '172.16.2.201'  # PRODUCCIÓN
    ORACLE_PORT = os.environ.get('ORACLE_PORT') or '1521'  # Puerto estándar Oracle
    ORACLE_SID = (
    os.environ.get('ORACLE_SID') or 'XE'
     )   #Del resultado de tu v$instance

    # # URI de conexión para Oracle usando oracledb
    # # Formato: oracle+oracledb://[usuario]:[contraseña]@[host]:[puerto]/?service_name=[sid]
    # # Nota: En Oracle 11g típicamente se usa SID, pero si es service name cambia el parámetro
    SQLALCHEMY_DATABASE_URI = f"oracle+oracledb://{ORACLE_USER}:{ORACLE_PASSWORD}@{ORACLE_HOST}:{ORACLE_PORT}/?service_name={ORACLE_SID}"

    # # === CONFIGURACIÓN SQLALCHEMY ===
    # # Pool de conexiones para producción - Oracle maneja bien conexiones concurrentes
    SQLALCHEMY_ENGINE_OPTIONS = {
         'pool_size': 10,  # Número de conexiones permanentes en el pool
         'pool_timeout': 20,  # Timeout para obtener conexión del pool (segundos)
         'pool_recycle': 3600,  # Reciclar conexiones cada hora (evita timeouts)
        'max_overflow': 20,  # Conexiones adicionales cuando el pool está lleno
         'pool_pre_ping': True,  # Verificar conexión antes de usarla
     }

    # # Desactivar tracking de modificaciones (optimización)
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # # === CONFIGURACIÓN DE PRODUCCIÓN ===
    DEBUG = False  # NUNCA True en producción
    TESTING = False

    # # Configuración adicional para Oracle en producción
    ORACLE_THICK_MODE = False  # False para thin mode (recomendado para contenedores)