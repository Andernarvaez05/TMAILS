"""
Controller para manejar autenticación en SISPREV
"""

from flask import (
    Blueprint,
    request,
    render_template,
    redirect,
    url_for,
    flash,
    make_response,
    session,
    jsonify,
    g,
)
from app.services.Login.AuthService import AuthService
from flask_jwt_extended import decode_token

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


@auth_bp.route('/', methods=['GET'])
@auth_bp.route('/login', methods=['GET'])
def login_page():
    """Mostrar página de login"""
    # Verificar si ya hay una sesión activa
    token = request.cookies.get('access_token')
    if token:
        try:
            # Intentar decodificar el token
            decoded_token = decode_token(token)
            # Si el token es válido, redirigir al dashboard
            return redirect(url_for('auth.dashboard'))
        except:
            # Si el token no es válido, continuar al login
            pass

    return render_template('Login/InicioSesion.html')


@auth_bp.route('/login', methods=['POST'])
def login():
    """Procesar login de usuario"""
    try:
        # Verificar si ya hay sesión activa
        token = request.cookies.get('access_token')
        if token:
            try:
                decoded_token = decode_token(token)
                return redirect(url_for('auth.dashboard'))
            except:
                pass

        # Obtener datos del formulario
        username = request.form.get('usuario', '').strip()
        password = request.form.get('contrasena', '').strip()

        if not username or not password:
            flash('Por favor ingrese usuario y contraseña', 'error')
            return render_template('Login/InicioSesion.html')

        # Autenticar usuario con reconexión para BD
        usuario, error = AuthService.login_with_reconnection(username, password)

        if error:
            flash(error, 'error')
            return render_template('Login/InicioSesion.html')

        if not usuario:
            flash('Usuario o contraseña incorrectos', 'error')
            return render_template('Login/InicioSesion.html')

        # Crear tokens JWT
        access_token, refresh_token = AuthService.create_tokens(usuario)

        if not access_token:
            flash('Error interno del servidor', 'error')
            return render_template('Login/InicioSesion.html')

        # Crear respuesta y establecer cookies
        response = make_response(redirect(url_for('auth.dashboard')))
        response.set_cookie(
            'access_token',
            access_token,
            httponly=True,
            secure=False,  # True en producción con HTTPS
            max_age=3600,  # 1 hora cookie
        )

        if refresh_token:
            response.set_cookie(
                'refresh_token',
                refresh_token,
                httponly=True,
                secure=False,  # True en producción con HTTPS
                max_age=30 * 24 * 3600,  # 30 días
            )

        flash('Login exitoso', 'success')
        return response

    except Exception as e:
        print(f"Error en login: {e}")
        flash('Error interno del servidor', 'error')
        return render_template('Login/InicioSesion.html')


@auth_bp.route('/logout')
def logout():
    """Cerrar sesión"""
    response = make_response(redirect(url_for('auth.login_page')))
    response.set_cookie('access_token', '', expires=0)
    response.set_cookie('refresh_token', '', expires=0)
    flash('Sesión cerrada exitosamente', 'success')
    return response


@auth_bp.route('/dashboard')
def dashboard():
    """Dashboard principal después del login"""
    try:
        # Verificar que hay usuario autenticado
        if not hasattr(g, 'current_user') or g.current_user is None:
            flash('Debe iniciar sesión para acceder', 'error')
            return redirect(url_for('auth.login_page'))

        usuario = g.current_user
        nivel_id = g.current_user_level

        # Obtener permisos del usuario
        permisos = AuthService.get_user_permissions(nivel_id)

        return render_template(
            'dashboard.html',
            usuario=usuario,
            usuario_nombre=f"{usuario.nombres} {usuario.apellidos}",
            nivel_id=nivel_id,
            permisos=permisos,
            es_admin=nivel_id == -1,
        )

    except Exception as e:
        print(f"Error en dashboard: {e}")
        flash('Error interno del servidor', 'error')
        response = make_response(redirect(url_for('auth.login_page')))
        response.set_cookie('access_token', '', expires=0)
        return response


@auth_bp.route('/user-permissions', methods=['GET'])
def get_user_permissions():
    """API endpoint para obtener permisos del usuario actual"""
    try:
        if not hasattr(g, 'current_user') or g.current_user is None:
            return jsonify({'error': 'No autenticado'}), 401

        nivel_id = g.current_user_level
        permisos = AuthService.get_user_permissions(nivel_id)

        return jsonify({'success': True, 'data': permisos})

    except Exception as e:
        print(f"Error obteniendo permisos: {e}")
        return jsonify({'error': 'Error interno del servidor'}), 500


@auth_bp.route('/debug-token', methods=['GET'])
def debug_token():
    """Función temporal para debug del token"""
    token = request.cookies.get('access_token')
    if token:
        try:
            decoded = decode_token(token)
            return jsonify(
                {
                    'token_exists': True,
                    'decoded': decoded,
                    'sub': decoded.get('sub'),
                    'nivel_id': decoded.get('nivel_id'),
                }
            )
        except Exception as e:
            return jsonify({'token_exists': True, 'error': str(e)})
    return jsonify({'token_exists': False})


@auth_bp.route('/check-auth', methods=['GET'])
def check_auth():
    """Verificar estado de autenticación"""
    try:
        if hasattr(g, 'current_user') and g.current_user is not None:
            return jsonify(
                {
                    'authenticated': True,
                    'user': {
                        'id': g.current_user.usuario_id,
                        'username': g.current_user.username,
                        'nombre_completo': f"{g.current_user.nombres} {g.current_user.apellidos}",
                        'nivel_id': g.current_user_level,
                        'es_admin': g.current_user_level == -1,
                    },
                }
            )
        else:
            return jsonify({'authenticated': False})

    except Exception as e:
        print(f"Error verificando autenticación: {e}")
        return jsonify({'authenticated': False, 'error': str(e)})
