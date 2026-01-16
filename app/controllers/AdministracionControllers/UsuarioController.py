from flask import (
    Blueprint,
    request,
    jsonify,
    render_template,
    redirect,
    flash,
    url_for,
    session,
)
from app.services.AdministracionServices.UsuarioServices import UsuarioService
from app.middleware.auth_middleware import solo_admin, require_login
from app.models.Login.LoginModel import Niveles 
from app import db 
from app.utils.pagination_utils import (
    get_pagination_params,
    prepare_pagination_response,
    get_search_message,
)

usuario_bp = Blueprint('usuario', __name__, url_prefix='/Tmailscopiau/usuario')

# Determina si la petición espera una respuesta JSON
def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )


@usuario_bp.route('/', methods=['GET'])
@solo_admin
def index_usuarios():
    """Lista todos los usuarios con opción de búsqueda"""
    try:
        # Usar utilidad para obtener parámetros
        page, per_page, search_query = get_pagination_params(request)

        # Obtener datos paginados
        pagination = UsuarioService.get_paginated(
            page=page, per_page=per_page, search_query=search_query
        )

        if not pagination:
            raise Exception("Error al obtener los datos paginados")

        search_message = get_search_message(search_query, pagination.total)

        if is_api_request():
            return (
                jsonify(
                    prepare_pagination_response(
                        pagination, search_query, lambda item: item.to_dict()
                    )
                ),
                200,
            )

        # Obtener mensajes flash
        success_message = session.pop('success_message', None)
        error_message = session.pop('error_message', None)

        return render_template(
            'Login/Usuarios/IndexUsuarios.html',
            usuarios=pagination.items,
            pagination=pagination,
            search_query=search_query,
            search_message=search_message,
            success_message=success_message,
            error_message=error_message,
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener los usuarios: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al obtener los usuarios: {str(e)}'
            return (
                render_template(
                    'Login/Usuarios/IndexUsuarios.html',
                    usuarios=[],
                    error_message=session.pop('error_message', None),
                ),
                500,
            )


@usuario_bp.route('/by_id/<int:usuario_id>', methods=['GET'])
@solo_admin
def get_usuario_by_id(usuario_id):
    """Obtiene un usuario específico por ID"""
    try:
        usuario = UsuarioService.get_by_id(usuario_id)

        if not usuario:
            if is_api_request():
                return (
                    jsonify({'success': False, 'message': 'Usuario no encontrado'}),
                    404,
                )
            else:
                session['error_message'] = 'Usuario no encontrado'
                return redirect(url_for('usuario.index_usuarios'))

        if is_api_request():
            return (
                jsonify(
                    {
                        'success': True,
                        'data': usuario.to_dict(),
                        'message': 'Usuario obtenido con éxito',
                    }
                ),
                200,
            )

        return render_template(
            'Login/Usuarios/IndexUsuarios.html',
            usuarios=[usuario]
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener el usuario: {str(e)}',
                    }
                ),
                500,
            )
        session['error_message'] = f'Error al obtener el usuario: {str(e)}'
        return redirect(url_for('usuario.index_usuarios'))

@usuario_bp.route('/registro')
@solo_admin
def registro_usuarios():
    """Mostrar formulario de registro de usuarios"""
    try:
        niveles = UsuarioService.get_all_niveles()
        return render_template(
            'Login/Usuarios/RegistroUsuarios.html',
            niveles=niveles,
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )
    except Exception as e:
        flash(f'Error al cargar formulario: {str(e)}', 'error')
        return redirect(url_for('usuario.index_usuarios'))


@usuario_bp.route('/crear', methods=['POST'])
@solo_admin
def create_usuario():
    """Crear nuevo usuario"""
    try:
        # Obtener datos del formulario
        data = {
            'usuario_id': request.form.get('usuario_id'),
            'nivel_id': request.form.get('nivel_id'),
            'email': request.form.get('email'),
            'nombres': request.form.get('nombres'),
            'apellidos': request.form.get('apellidos'),
            'telefono': request.form.get('telefono'),
            'username': request.form.get('username'),
            'password': request.form.get('password'),
        }

        # Crear usuario
        usuario, errores = UsuarioService.create(data)

        if errores:
            # Guardar errores y datos para mostrar en el formulario
            session['form_errors'] = errores
            session['form_data'] = data
            return redirect(url_for('usuario.registro_usuarios'))

        session['success_message'] = 'Usuario creado exitosamente'
        return redirect(url_for('usuario.index_usuarios'))

    except Exception as e:
        flash(f'Error al crear usuario: {str(e)}', 'error')
        return redirect(url_for('usuario.registro_usuarios'))


@usuario_bp.route('/editar/<int:usuario_id>')
@solo_admin
def editar_usuario(usuario_id):
    """Mostrar formulario de edición de usuario"""
    try:
        usuario = UsuarioService.get_by_id(usuario_id)
        if not usuario:
            flash('Usuario no encontrado', 'error')
            return redirect(url_for('usuario.index_usuarios'))

        niveles = UsuarioService.get_all_niveles()
        return render_template(
            'Login/Usuarios/EditarUsuarios.html',
            usuario=usuario,
            niveles=niveles,
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )
    except Exception as e:
        flash(f'Error al cargar usuario: {str(e)}', 'error')
        return redirect(url_for('usuario.index_usuarios'))


@usuario_bp.route('/actualizar/<int:usuario_id>', methods=['POST'])
@solo_admin
def update_usuario(usuario_id):
    """Actualizar usuario existente"""
    try:
        # Obtener datos del formulario
        data = {
            'usuario_id': request.form.get('usuario_id'),
            'nivel_id': request.form.get('nivel_id'),
            'email': request.form.get('email'),
            'nombres': request.form.get('nombres'),
            'apellidos': request.form.get('apellidos'),
            'telefono': request.form.get('telefono'),
            'username': request.form.get('username'),
            'password': request.form.get('password'),  # Opcional para edición
        }

        # Actualizar usuario
        usuario, errores = UsuarioService.update(usuario_id, data)

        if errores:
            # Guardar errores y datos para mostrar en el formulario
            session['form_errors'] = errores
            session['form_data'] = data
            return redirect(url_for('usuario.editar_usuario', usuario_id=usuario_id))

        session['success_message'] = 'Usuario actualizado exitosamente'
        return redirect(url_for('usuario.index_usuarios'))

    except Exception as e:
        flash(f'Error al actualizar usuario: {str(e)}', 'error')
        return redirect(url_for('usuario.editar_usuario', usuario_id=usuario_id))


@usuario_bp.route('/eliminar/<int:usuario_id>', methods=['POST', 'DELETE'])
@solo_admin
def delete_usuario(usuario_id):
    """Eliminar usuario"""
    try:
        eliminado, errores = UsuarioService.delete(usuario_id)

        if errores:
            # Para peticiones AJAX
            if request.method == 'DELETE':
                return jsonify({'success': False, 'message': ' '.join(errores)}), 400

            flash(' '.join(errores), 'error')
        else:
            # Para peticiones AJAX
            if request.method == 'DELETE':
                return (
                    jsonify(
                        {'success': True, 'message': 'Usuario eliminado exitosamente'}
                    ),
                    200,
                )

            session['success_message'] = 'Usuario eliminado exitosamente'

        return redirect(url_for('usuario.index_usuarios'))

    except Exception as e:
        if request.method == 'DELETE':
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al eliminar usuario: {str(e)}',
                    }
                ),
                500,
            )

        flash(f'Error al eliminar usuario: {str(e)}', 'error')
        return redirect(url_for('usuario.index_usuarios'))


# ================ GESTIÓN DE NIVELES ================


# ================ GESTIÓN DE NIVELES ================

@usuario_bp.route('/niveles')
@solo_admin
def gestionar_niveles():
    """Gestionar niveles de acceso"""
    try:
        niveles = UsuarioService.get_all_niveles()
        
        # DEBUG - Puedes quitar esto después
        print(f"=== DEBUG NIVELES ===")
        print(f"Total niveles: {len(niveles) if niveles else 0}")
        if niveles:
            for nivel in niveles:
                print(f"ID: {nivel.nivel_id}, Nombre: {nivel.nivel_nombre}")
        print(f"===================")
        
        return render_template(
            'Login/Usuarios/GestionarNiveles.html',
            niveles=niveles,
            success_message=session.pop('success_message', None),
            error_message=session.pop('error_message', None),
        )
    except Exception as e:
        print(f"ERROR EN GESTIONAR_NIVELES: {str(e)}")
        import traceback
        traceback.print_exc()
        flash(f'Error al cargar niveles: {str(e)}', 'error')
        return render_template('Login/Usuarios/GestionarNiveles.html', niveles=[])


@usuario_bp.route('/niveles/crear', methods=['POST'])
@solo_admin
def create_nivel():
    """Crear nuevo nivel de acceso"""
    try:
        data = {
            'nivel_nombre': request.form.get('nivel_nombre'),
        }

        nivel, errores = UsuarioService.create_nivel(data)

        if errores:
            session['error_message'] = ' '.join(errores)
        else:
            session['success_message'] = 'Nivel creado exitosamente'

        return redirect(url_for('usuario.gestionar_niveles'))

    except Exception as e:
        session['error_message'] = f'Error al crear nivel: {str(e)}'
        return redirect(url_for('usuario.gestionar_niveles'))


# ================ GESTIÓN DE PERMISOS ================


@usuario_bp.route('/permisos')
@solo_admin
def gestionar_permisos():
    """Gestionar permisos por nivel"""
    try:
        # Obtener todos los niveles (excepto admin)
        todos_niveles = UsuarioService.get_all_niveles()
        niveles = [n for n in todos_niveles if n.nivel_id != -1]

        # Obtener nivel seleccionado
        nivel_seleccionado = request.args.get('nivel_id', type=int)

        permisos_actuales = {}
        tablas_sistema = []

        if nivel_seleccionado is not None:
            # Obtener permisos actuales
            permisos_actuales = UsuarioService.get_permisos_nivel(nivel_seleccionado)

        # Obtener tablas del sistema
        tablas_sistema = UsuarioService.get_tablas_sistema()

        # Paginación básica
        page = request.args.get('page', 1, type=int)
        per_page = 20

        total_tablas = len(tablas_sistema)
        start = (page - 1) * per_page
        end = start + per_page
        tablas_paginadas = tablas_sistema[start:end]
        total_pages = (
            (total_tablas + per_page - 1) // per_page if total_tablas > 0 else 0
        )

        return render_template(
            'Login/Usuarios/GestionarPermisos.html',
            niveles=niveles,
            nivel_seleccionado=nivel_seleccionado,
            tablas=tablas_paginadas,
            permisos_actuales=permisos_actuales,
            page=page,
            total_pages=total_pages,
            success_message=session.pop('success_message', None),
            error_message=session.pop('error_message', None),
        )

    except Exception as e:
        flash(f'Error al cargar permisos: {str(e)}', 'error')
        return render_template(
            'Login/Usuarios/GestionarPermisos.html', niveles=[], tablas=[]
        )


@usuario_bp.route('/permisos/actualizar', methods=['POST'])
@solo_admin
def update_permisos():
    """Actualizar permisos de un nivel"""
    try:
        nivel_id = int(request.form.get('nivel_id'))

        # Obtener todos los permisos del formulario
        permisos_data = {}
        for key, value in request.form.items():
            if key.startswith('permiso_'):
                permisos_data[key] = value

        # Actualizar permisos
        actualizado, errores = UsuarioService.update_permisos(nivel_id, permisos_data)

        if errores:
            flash(' '.join(errores), 'error')
        else:
            session['success_message'] = 'Permisos actualizados exitosamente'

        return redirect(url_for('usuario.gestionar_permisos', nivel_id=nivel_id))

    except Exception as e:
        flash(f'Error al actualizar permisos: {str(e)}', 'error')
        return redirect(url_for('usuario.gestionar_permisos'))


# ================ API ENDPOINTS ================


@usuario_bp.route('/api', methods=['GET'])
@require_login()
def get_usuarios():
    """API: Obtener todos los usuarios"""
    try:
        usuarios = UsuarioService.get_all()
        return jsonify([usuario.to_dict() for usuario in usuarios])
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@usuario_bp.route('/api/<int:usuario_id>', methods=['GET'])
@require_login()
def get_usuario(usuario_id):
    """API: Obtener usuario específico"""
    try:
        usuario = UsuarioService.get_by_id(usuario_id)
        if not usuario:
            return jsonify({'error': 'Usuario no encontrado'}), 404
        return jsonify(usuario.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500