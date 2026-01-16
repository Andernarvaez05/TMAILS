"""
Middleware de autenticación para protección automática de rutas en SISPREV
"""

from flask import request, redirect, url_for, flash, g
from flask_jwt_extended import decode_token
from app.models.Login.LoginModel import Permisos
from app.models.Administracion.em_usuario_model import Usuario
from functools import wraps


class AuthMiddleware:
    """Middleware para verificación automática de autenticación y permisos"""

    def __init__(self, app=None):
        self.app = app
        if app is not None:
            self.init_app(app)

    def init_app(self, app):
        """Inicializar el middleware con la aplicación Flask"""
        app.before_request(self.check_auth)

    def check_auth(self):
        """Verificar autenticación antes de cada request"""
        # Rutas que no requieren autenticación
        public_routes = [
            '/static/',
        ]

        # Verificar si la ruta actual es pública
        if any(request.path.startswith(route) for route in public_routes):
            return None

        # Verificar token JWT
        token = request.cookies.get('access_token')
        if not token:
            if request.path != '/auth/login':
                flash('Debe iniciar sesión para acceder al sistema', 'error')
                return redirect(url_for('auth.login_page'))
            return None

        try:
            # Decodificar y verificar token
            decoded_token = decode_token(token)
            user_id = int(decoded_token['sub'])
            nivel_id = decoded_token.get('nivel_id')

            # Verificar si el usuario aún existe
            usuario = Usuario.query.filter_by(usuario_id=user_id).first()
            if not usuario:
                flash('Usuario no válido', 'error')
                return redirect(url_for('auth.login_page'))

            # Agregar información del usuario al contexto de la request
            g.current_user = usuario
            g.current_user_level = nivel_id

            return None

        except Exception as e:
            # Token inválido o expirado
            if request.path != '/auth/login':
                flash('Sesión expirada, por favor inicie sesión nuevamente', 'error')
                return redirect(url_for('auth.login_page'))
            return None


def verificar_permiso_modulo(nombre_modulo, nivel_requerido=1):
    """
    Decorador para verificar permisos específicos de módulo

    Args:
        nombre_modulo (str): Nombre del módulo a verificar
        nivel_requerido (int): Nivel mínimo de permiso requerido (1=lectura, 2=escritura, 3=edición, 4=administración)
    """

    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            # Obtener información del usuario actual
            if not hasattr(g, 'current_user_level'):
                flash('Error de autenticación', 'error')
                return redirect(url_for('auth.login_page'))

            nivel_id = g.current_user_level

            # Administrador (nivel -1) tiene acceso total
            if nivel_id == -1:
                return f(*args, **kwargs)

            # Verificar permisos específicos
            permiso = Permisos.query.filter_by(
                nivel_id=nivel_id, nombre_tabla=nombre_modulo
            ).first()

            if not permiso or permiso.permisos < nivel_requerido:
                flash(
                    f'No tiene permisos suficientes para acceder a {nombre_modulo}',
                    'error',
                )
                return redirect(url_for('auth.dashboard'))

            return f(*args, **kwargs)

        return decorated_function

    return decorator


def solo_admin(f):
    """Decorador para rutas que solo pueden acceder administradores"""

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not hasattr(g, 'current_user_level') or g.current_user_level != -1:
            flash('Solo los administradores pueden acceder a esta sección', 'error')
            return redirect(url_for('auth.dashboard'))
        return f(*args, **kwargs)

    return decorated_function


def require_login():
    """Decorador básico para requerir login"""

    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not hasattr(g, 'current_user') or g.current_user is None:
                flash('Debe iniciar sesión para acceder', 'error')
                return redirect(url_for('auth.login_page'))
            return f(*args, **kwargs)

        return decorated_function

    return decorator


def get_user_module_permissions(nivel_id):
    """Obtener permisos de módulos para un nivel específico"""
    if nivel_id == -1:
        # Administrador tiene todos los permisos
        return {'all_modules': True}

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

    return permissions_dict


# Decoradores específicos por nivel de permiso
def require_lectura(tabla):
    """Decorador que requiere permisos de lectura (nivel 1)"""
    return verificar_permiso_modulo(tabla, 1)


def require_escritura(tabla):
    """Decorador que requiere permisos de escritura (nivel 2)"""
    return verificar_permiso_modulo(tabla, 2)


def require_edicion(tabla):
    """Decorador que requiere permisos de edición (nivel 3)"""
    return verificar_permiso_modulo(tabla, 3)


def require_administracion(tabla):
    """Decorador que requiere permisos de administración (nivel 4)"""
    return verificar_permiso_modulo(tabla, 4)

# ============ MIDDLEWARE DE AUDITORÍA ============

def audit_middleware():
    """
    Middleware para registrar automáticamente todas las peticiones de usuarios autenticados.
    
    Este middleware se ejecuta ANTES de cada petición (before_request) y registra
    la acción en la tabla de auditoría. Es la forma más eficiente de asegurar que
    no olvidamos registrar ninguna acción del usuario.
    """
    from flask import g, request
    
    # Solo auditar si hay usuario autenticado
    if hasattr(g, 'current_user') and g.current_user is not None:
        # Obtener información de la petición
        ruta = request.path
        metodo = request.method
        
        # Excluir rutas de auditoría para evitar recursión infinita
        # También excluimos archivos estáticos y recursos
        rutas_excluidas = [
            '/static/',
            '/audit/',
            '/auth/check-auth',
            '/auth/debug-token',
            '/favicon.ico'
        ]
        
        # Verificar si la ruta debe ser excluida
        debe_excluir = any(ruta.startswith(excluida) for excluida in rutas_excluidas)
        
        if not debe_excluir:
            # Obtener parámetros según el método
            parametros = None
            if metodo == 'GET' and request.args:
                parametros = request.args.to_dict()
            elif metodo in ['POST', 'PUT', 'PATCH'] and request.form:
                parametros = request.form.to_dict()
