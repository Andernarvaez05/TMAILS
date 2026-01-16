from flask import (
    Blueprint,
    request,
    jsonify,
    render_template,
    redirect,
    url_for,
    session,
)
from app.services.AdministracionServices.EstadoServices import EstadoService
from app.utils.pagination_utils import (
    get_pagination_params,
    prepare_pagination_response,
    get_search_message,
)

# DECORADORES DE PROTECCIÓN DE RUTAS
from middleware.auth_middleware import (
    require_lectura,
    require_escritura,
    require_edicion,
    require_administracion,
)

estado_bp = Blueprint('estado', __name__, url_prefix='/Tmailscopiau/estado')

# Determina si la petición espera una respuesta JSON
def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )

@estado_bp.route('/', methods=['GET'])
@require_lectura('em_estado')
def get_all_estados():
    """Lista todos los estados con opción de búsqueda"""
    try:
        # Usar utilidad para obtener parámetros
        page, per_page, search_query = get_pagination_params(request)

        # Obtener datos paginados
        pagination = EstadoService.get_paginated(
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
            'AdministracionTemplates/Estados/ListaEstados.html',
            estados=pagination.items,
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
                        'message': f'Error al obtener los estados: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al obtener los estados: {str(e)}'
            return (
                render_template(
                    'AdministracionTemplates/Estados/ListaEstados.html',
                    estados=[],
                    error_message=session.pop('error_message', None),
                ),
                500,
            )


@estado_bp.route('/by_id/<int:estado_id>', methods=['GET'])
@require_lectura('em_estado')
def get_estado_by_id(estado_id):
    """Obtiene un estado específico por ID"""
    try:
        estado = EstadoService.get_by_id(estado_id)

        if not estado:
            if is_api_request():
                return (
                    jsonify({'success': False, 'message': 'Estado no encontrado'}),
                    404,
                )
            else:
                session['error_message'] = 'Estado no encontrado'
                return redirect(url_for('estado.get_all_estados'))

        if is_api_request():
            return (
                jsonify(
                    {
                        'success': True,
                        'data': estado.to_dict(),
                        'message': 'Estado obtenido con éxito',
                    }
                ),
                200,
            )

        return render_template(
            'AdministracionTemplates/Estados/ListaEstados.html',
            estados=[estado]
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener el estado: {str(e)}',
                    }
                ),
                500,
            )
        session['error_message'] = f'Error al obtener el estado: {str(e)}'
        return redirect(url_for('estado.get_all_estados'))


@estado_bp.route('/agregar', methods=['GET'])
@require_escritura('em_estado')
def mostrar_formulario_agregar():
    """Muestra el formulario para agregar nuevo estado"""
    try:
        return render_template(
            'AdministracionTemplates/Estados/FormularioEstados.html',
            estado=None,
            accion='agregar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )
    except Exception as e:
        session['error_message'] = f'Error al mostrar el formulario: {str(e)}'
        return redirect(url_for('estado.get_all_estados'))


@estado_bp.route('/editar/<int:estado_id>', methods=['GET'])
@require_edicion('em_estado')
def mostrar_formulario_editar(estado_id):
    """Muestra el formulario para editar estado"""
    try:
        estado = EstadoService.get_by_id(estado_id)

        if not estado:
            session['error_message'] = 'Estado no encontrado'
            return redirect(url_for('estado.get_all_estados'))

        return render_template(
            'AdministracionTemplates/Estados/FormularioEstados.html',
            estado=estado,
            accion='editar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )

    except Exception as e:
        session['error_message'] = f'Error al obtener el estado: {str(e)}'
        return redirect(url_for('estado.get_all_estados'))


@estado_bp.route('/procesar', methods=['POST'])
@require_escritura('em_estado')
def procesar_formulario_crear():
    """Procesa el formulario de crear estado"""
    return _procesar_formulario_interno(None)


@estado_bp.route('/procesar/<int:estado_id>', methods=['POST'])
@require_edicion('em_estado')
def procesar_formulario_editar(estado_id):
    """Procesa el formulario de editar estado"""
    return _procesar_formulario_interno(estado_id)


def _procesar_formulario_interno(estado_id=None):
    """Procesa el formulario de agregar/editar estado"""
    try:
        # Obtener datos del formulario
        if request.is_json:
            data = request.get_json()
        else:
            data = {
                'estado_id': request.form.get('estado_id', '').strip(),
                'descripcion': request.form.get('descripcion', '').strip(),
            }

        # Determinar si es agregar o editar
        if estado_id:
            # EDITAR - usamos el estado_id de la URL
            resultado, errors = EstadoService.update(estado_id, data)
            mensaje_exito = 'Estado actualizado con éxito'
            accion = 'editar'
        else:
            # AGREGAR - el ID viene en el formulario
            resultado, errors = EstadoService.create(data)
            mensaje_exito = 'Estado creado con éxito'
            accion = 'agregar'

        # Si hay errores, regresar al formulario
        if errors:
            if is_api_request() or request.is_json:
                return (
                    jsonify(
                        {
                            'success': False,
                            'message': 'Errores de validación',
                            'errors': errors,
                        }
                    ),
                    400,
                )
            else:
                # Guardar errores y datos en sesión para mostrar en el formulario
                session['form_errors'] = errors
                session['form_data'] = data

                if estado_id:
                    return redirect(
                        url_for(
                            'estado.mostrar_formulario_editar',
                            estado_id=estado_id,
                        )
                    )
                else:
                    return redirect(url_for('estado.mostrar_formulario_agregar'))

        # Respuesta exitosa
        if is_api_request() or request.is_json:
            return jsonify(
                {'success': True, 'data': resultado.to_dict(), 'message': mensaje_exito}
            ), (200 if estado_id else 201)
        else:
            # Guardar mensaje de éxito en sesión
            session['success_message'] = mensaje_exito
            return redirect(url_for('estado.get_all_estados'))

    except Exception as e:
        if is_api_request() or request.is_json:
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al procesar el estado: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al procesar el estado: {str(e)}'
            if estado_id:
                return redirect(
                    url_for(
                        'estado.mostrar_formulario_editar',
                        estado_id=estado_id,
                    )
                )
            else:
                return redirect(url_for('estado.mostrar_formulario_agregar'))


@estado_bp.route('/<int:estado_id>', methods=['DELETE'])
@estado_bp.route('/eliminar/<int:estado_id>', methods=['POST'])
@require_administracion('em_estado')
def delete_estado(estado_id):
    """Elimina un estado"""
    try:
        eliminado, errors = EstadoService.delete(estado_id)

        if errors:
            if is_api_request() or request.method == 'DELETE':
                return (
                    jsonify(
                        {
                            'success': False,
                            'message': 'Error al eliminar',
                            'errors': errors,
                        }
                    ),
                    400,
                )
            else:
                session['error_message'] = ' '.join(errors)
                # Mantener parámetros de búsqueda y paginación al redirigir
                search_query = request.form.get('search', request.args.get('search', ''))
                page = request.form.get('page', request.args.get('page', 1))
                return redirect(url_for('estado.get_all_estados', 
                                      search=search_query, 
                                      page=page))

        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify({'success': True, 'message': 'Estado eliminado con éxito'}),
                200,
            )
        else:
            session['success_message'] = 'Estado eliminado con éxito'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('estado.get_all_estados', 
                                  search=search_query, 
                                  page=page))

    except Exception as e:
        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al eliminar estado: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al eliminar estado: {str(e)}'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('estado.get_all_estados', 
                                  search=search_query, 
                                  page=page))