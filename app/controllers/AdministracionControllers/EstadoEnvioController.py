from flask import (
    Blueprint,
    request,
    jsonify,
    render_template,
    redirect,
    url_for,
    session,
)
from app.services.AdministracionServices.EstadoEnvioServices import EstadoEnvioService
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

estado_envio_bp = Blueprint('estado_envio', __name__, url_prefix='/Tmailscopiau/estado_envio')

# Determina si la petición espera una respuesta JSON
def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )


@estado_envio_bp.route('/', methods=['GET'])
@require_lectura('em_estado_envio')
def get_all_estados_envio():
    """Lista todos los estados de envío con opción de búsqueda"""
    try:
        # Usar utilidad para obtener parámetros
        page, per_page, search_query = get_pagination_params(request)

        # Obtener datos paginados
        pagination = EstadoEnvioService.get_paginated(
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
            'AdministracionTemplates/EstadosEnvio/ListaEstadosEnvio.html',
            estados_envio=pagination.items,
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
                        'message': f'Error al obtener los estados de envío: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al obtener los estados de envío: {str(e)}'
            return (
                render_template(
                    'AdministracionTemplates/EstadosEnvio/ListaEstadosEnvio.html',
                    estados_envio=[],
                    error_message=session.pop('error_message', None),
                ),
                500,
            )


@estado_envio_bp.route('/by_id/<int:estado_envio_id>', methods=['GET'])
@require_lectura('em_estado_envio')
def get_estado_envio_by_id(estado_envio_id):
    """Obtiene un estado de envío específico por ID"""
    try:
        estado_envio = EstadoEnvioService.get_by_id(estado_envio_id)

        if not estado_envio:
            if is_api_request():
                return (
                    jsonify({'success': False, 'message': 'Estado de envío no encontrado'}),
                    404,
                )
            else:
                session['error_message'] = 'Estado de envío no encontrado'
                return redirect(url_for('estado_envio.get_all_estados_envio'))

        if is_api_request():
            return (
                jsonify(
                    {
                        'success': True,
                        'data': estado_envio.to_dict(),
                        'message': 'Estado de envío obtenido con éxito',
                    }
                ),
                200,
            )

        return render_template(
            'AdministracionTemplates/EstadosEnvio/ListaEstadosEnvio.html',
            estados=[estado_envio]
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener el estado de envío: {str(e)}',
                    }
                ),
                500,
            )
        session['error_message'] = f'Error al obtener el estado de envío: {str(e)}'
        return redirect(url_for('estado_envio.get_all_estados_envio'))


@estado_envio_bp.route('/agregar', methods=['GET'])
@require_escritura('em_estado_envio')
def mostrar_formulario_agregar():
    """Muestra el formulario para agregar nuevo estado de envío"""
    try:
        return render_template(
            'AdministracionTemplates/EstadosEnvio/FormularioEstadosEnvio.html',
            estado_envio=None,
            accion='agregar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )
    except Exception as e:
        session['error_message'] = f'Error al mostrar el formulario: {str(e)}'
        return redirect(url_for('estado_envio.get_all_estados_envio'))


@estado_envio_bp.route('/editar/<int:estado_envio_id>', methods=['GET'])
@require_edicion('em_estado_envio')
def mostrar_formulario_editar(estado_envio_id):
    """Muestra el formulario para editar estado de envío"""
    try:
        estado_envio = EstadoEnvioService.get_by_id(estado_envio_id)

        if not estado_envio:
            session['error_message'] = 'Estado de envío no encontrado'
            return redirect(url_for('estado_envio.get_all_estados_envio'))

        return render_template(
            'AdministracionTemplates/EstadosEnvio/FormularioEstadosEnvio.html',
            estado_envio=estado_envio,
            accion='editar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )

    except Exception as e:
        session['error_message'] = f'Error al obtener el estado de envío: {str(e)}'
        return redirect(url_for('estado_envio.get_all_estados_envio'))


@estado_envio_bp.route('/procesar', methods=['POST'])
@require_escritura('em_estado_envio')
def procesar_formulario_crear():
    """Procesa el formulario de crear estado de envío"""
    return _procesar_formulario_interno(None)


@estado_envio_bp.route('/procesar/<int:estado_envio_id>', methods=['POST'])
@require_edicion('em_estado_envio')
def procesar_formulario_editar(estado_envio_id):
    """Procesa el formulario de editar estado de envío"""
    return _procesar_formulario_interno(estado_envio_id)


def _procesar_formulario_interno(estado_envio_id=None):
    """Procesa el formulario de agregar/editar estado de envío"""
    try:
        # Obtener datos del formulario
        if request.is_json:
            data = request.get_json()
        else:
            data = {
                'estado_envio_id': request.form.get('estado_envio_id', '').strip(),
                'descripcion': request.form.get('descripcion', '').strip(),
            }

        # Determinar si es agregar o editar
        if estado_envio_id:
            # EDITAR - usamos el estado_envio_id de la URL
            resultado, errors = EstadoEnvioService.update(estado_envio_id, data)
            mensaje_exito = 'Estado de envío actualizado con éxito'
            accion = 'editar'
        else:
            # AGREGAR - el ID viene en el formulario
            resultado, errors = EstadoEnvioService.create(data)
            mensaje_exito = 'Estado de envío creado con éxito'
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

                if estado_envio_id:
                    return redirect(
                        url_for(
                            'estado_envio.mostrar_formulario_editar',
                            estado_envio_id=estado_envio_id,
                        )
                    )
                else:
                    return redirect(url_for('estado_envio.mostrar_formulario_agregar'))

        # Respuesta exitosa
        if is_api_request() or request.is_json:
            return jsonify(
                {'success': True, 'data': resultado.to_dict(), 'message': mensaje_exito}
            ), (200 if estado_envio_id else 201)
        else:
            # Guardar mensaje de éxito en sesión
            session['success_message'] = mensaje_exito
            return redirect(url_for('estado_envio.get_all_estados_envio'))

    except Exception as e:
        if is_api_request() or request.is_json:
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al procesar el estado de envío: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al procesar el estado de envío: {str(e)}'
            if estado_envio_id:
                return redirect(
                    url_for(
                        'estado_envio.mostrar_formulario_editar',
                        estado_envio_id=estado_envio_id,
                    )
                )
            else:
                return redirect(url_for('estado_envio.mostrar_formulario_agregar'))


@estado_envio_bp.route('/<int:estado_envio_id>', methods=['DELETE'])
@estado_envio_bp.route('/eliminar/<int:estado_envio_id>', methods=['POST'])
@require_administracion('em_estado_envio')
def delete_estado_envio(estado_envio_id):
    """Elimina un estado de envío"""
    try:
        eliminado, errors = EstadoEnvioService.delete(estado_envio_id)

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
                return redirect(url_for('estado_envio.get_all_estados_envio', 
                                      search=search_query, 
                                      page=page))

        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify({'success': True, 'message': 'Estado de envío eliminado con éxito'}),
                200,
            )
        else:
            session['success_message'] = 'Estado de envío eliminado con éxito'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('estado_envio.get_all_estados_envio', 
                                  search=search_query, 
                                  page=page))

    except Exception as e:
        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al eliminar estado de envío: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al eliminar estado de envío: {str(e)}'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('estado_envio.get_all_estados_envio', 
                                  search=search_query, 
                                  page=page))