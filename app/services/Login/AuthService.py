from app.models.Administracion.em_usuario_model import Usuario
from app.models.Login.LoginModel import Permisos
from flask_jwt_extended import create_access_token, create_refresh_token, decode_token
import bcrypt
from app import db

class AuthService:
    
    @staticmethod
    def hash_password(password):
        """Hashear contraseña usando bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    @staticmethod
    def check_password(password, hashed):
        """Verificar contraseña hasheada"""
        try:
            return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
        except Exception as e:
            print(f"Error verificando contraseña: {e}")
            return False

    @staticmethod
    def authenticate_user(username, password):
        """
        Autenticar usuario con username y password
        Returns: (usuario, error_message)
        """
        try:
            if not username or not password:
                return None, "Username y contraseña son requeridos"

            # Buscar usuario por username
            usuario = Usuario.query.filter_by(username=username.strip()).first()

            if not usuario:
                return None, "Usuario no encontrado"

            # Verificar contraseña
            if not AuthService.check_password(password, usuario.password):
                return None, "Contraseña incorrecta"

            return usuario, None

        except Exception as e:
            print(f"Error en autenticación: {e}")
            return None, "Error interno del servidor"

    @staticmethod
    def create_tokens(usuario):
        """
        Crear tokens JWT para el usuario
        Returns: (access_token, refresh_token)
        """
        try:
            access_token = create_access_token(
                identity=str(usuario.usuario_id),
                additional_claims={'nivel_id': usuario.nivel_id},
            )

            refresh_token = create_refresh_token(identity=str(usuario.usuario_id))

            return access_token, refresh_token

        except Exception as e:
            print(f"Error creando tokens: {e}")
            return None, None

    @staticmethod
    def verify_token(token):
        """
        Verificar si un token es válido
        Returns: (usuario_id, nivel_id, error)
        """
        try:
            decoded_token = decode_token(token)
            usuario_id = decoded_token['sub']
            nivel_id = decoded_token.get('nivel_id')

            return usuario_id, nivel_id, None

        except Exception as e:
            return None, None, str(e)

    @staticmethod
    def get_user_by_id(usuario_id):
        """Obtener usuario por ID"""
        try:
            return Usuario.query.filter_by(usuario_id=int(usuario_id)).first()
        except Exception as e:
            print(f"Error obteniendo usuario: {e}")
            return None

    @staticmethod
    def get_user_permissions(nivel_id):
        """Obtener permisos del usuario basado en su nivel"""
        try:
            if nivel_id == -1:
                # Administrador tiene todos los permisos
                return {'es_admin': True, 'permisos': {}}

            permisos = Permisos.query.filter_by(nivel_id=nivel_id).all()
            permissions_dict = {}

            for permiso in permisos:
                permissions_dict[permiso.nombre_tabla] = {
                    'nivel': permiso.permisos,
                    'lectura': permiso.permisos >= 1,
                    'escritura': permiso.permisos >= 2,
                    'edicion': permiso.permisos >= 3,
                    'administracion': permiso.permisos >= 4,
                }

            return {
                'es_admin': False,
                'nivel_id': nivel_id,
                'permisos': permissions_dict,
            }

        except Exception as e:
            print(f"Error obteniendo permisos: {e}")
            return {'es_admin': False, 'permisos': {}}

    @staticmethod
    def has_permission(nivel_id, tabla, nivel_requerido=1):
        """
        Verificar si un usuario tiene permisos para una tabla específica
        """
        try:
            # Administrador tiene acceso total
            if nivel_id == -1:
                return True

            permiso = Permisos.query.filter_by(
                nivel_id=nivel_id, nombre_tabla=tabla
            ).first()

            if not permiso:
                return False

            return permiso.permisos >= nivel_requerido

        except Exception as e:
            print(f"Error verificando permisos: {e}")
            return False

    @staticmethod
    def login_with_reconnection(username, password, max_retries=3):
        """
        Login con manejo de reconexión a BD (útil para Oracle)
        """
        retry_count = 0
        usuario = None

        while retry_count < max_retries:
            try:
                # Intentar autenticación
                usuario, error = AuthService.authenticate_user(username, password)

                if error and "no encontrado" not in error.lower():
                    # Si hay error que no es de usuario no encontrado, podría ser BD
                    raise Exception(error)

                return usuario, error  # Salir del bucle si no hay errores de BD

            except Exception as e:
                retry_count += 1
                print(
                    f"Error de conexión BD (intento {retry_count}/{max_retries}): {e}"
                )

                # Si es un error de conexión Oracle o BD
                if any(
                    error_code in str(e)
                    for error_code in ["DPI-1080", "ORA-3113", "connection", "timeout"]
                ):
                    try:
                        # Cerrar y recrear la sesión de BD
                        db.session.close()
                        db.engine.dispose()

                        # Esperar un poco antes del siguiente intento
                        import time

                        time.sleep(1)

                    except Exception as cleanup_error:
                        print(f"Error al limpiar conexión: {cleanup_error}")
                else:
                    # Si no es error de conexión, no reintentar
                    return None, str(e)

                # Si es el último intento, devolver error
                if retry_count >= max_retries:
                    return (
                        None,
                        "Error de conexión con la base de datos. Intente nuevamente.",
                    )

        return usuario, None