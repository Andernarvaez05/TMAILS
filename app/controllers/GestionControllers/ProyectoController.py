from flask import (
    Blueprint,
    request,
    jsonify,
    render_template,
    redirect,
    url_for,
    session,
)
from app.services.GestionServices.ProyectoServices import ProyectoService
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

proyecto_bp = Blueprint('proyecto', __name__, url_prefix='/Tmailscopiau/proyecto')

# Determina si la petición espera una respuesta JSON
def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )


@proyecto_bp.route('/', methods=['GET'])
@require_lectura('em_proyecto')
def get_all_proyectos():
    """Lista todos los proyectos con opción de búsqueda"""
    try:
        # Usar utilidad para obtener parámetros
        page, per_page, search_query = get_pagination_params(request)

        # Obtener datos paginados
        pagination = ProyectoService.get_paginated(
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
            'GestionTemplates/Proyectos/ListaProyectos.html',
            proyectos=pagination.items,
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
                        'message': f'Error al obtener los proyectos: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al obtener los proyectos: {str(e)}'
            return (
                render_template(
                    'GestionTemplates/Proyectos/ListaProyectos.html',
                    proyectos=[],
                    error_message=session.pop('error_message', None),
                ),
                500,
            )


@proyecto_bp.route('/by_id/<int:proyecto_id>', methods=['GET'])
@require_lectura('em_proyecto')
def get_proyecto_by_id(proyecto_id):
    """Obtiene un proyecto específico por ID"""
    try:
        proyecto = ProyectoService.get_by_id(proyecto_id)

        if not proyecto:
            if is_api_request():
                return (
                    jsonify({'success': False, 'message': 'Proyecto no encontrado'}),
                    404,
                )
            else:
                session['error_message'] = 'Proyecto no encontrado'
                return redirect(url_for('proyecto.get_all_proyectos'))

        if is_api_request():
            return (
                jsonify(
                    {
                        'success': True,
                        'data': proyecto.to_dict(),
                        'message': 'Proyecto obtenido con éxito',
                    }
                ),
                200,
            )

        return render_template(
            'GestionTemplates/Proyectos/ListaProyectos.html',
            proyectos=[proyecto]
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener el proyecto: {str(e)}',
                    }
                ),
                500,
            )
        session['error_message'] = f'Error al obtener el proyecto: {str(e)}'
        return redirect(url_for('proyecto.get_all_proyectos'))


@proyecto_bp.route('/agregar', methods=['GET'])
@require_escritura('em_proyecto')
def mostrar_formulario_agregar():
    """Muestra el formulario para agregar nuevo proyecto"""
    try:
        estados = ProyectoService.get_estados()
        niveles = ProyectoService.get_niveles()
        
        return render_template(
            'GestionTemplates/Proyectos/FormularioProyectos.html',
            proyecto=None,
            estados=estados,
            niveles=niveles,
            accion='agregar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )
    except Exception as e:
        session['error_message'] = f'Error al mostrar el formulario: {str(e)}'
        return redirect(url_for('proyecto.get_all_proyectos'))


@proyecto_bp.route('/editar/<int:proyecto_id>', methods=['GET'])
@require_edicion('em_proyecto')
def mostrar_formulario_editar(proyecto_id):
    """Muestra el formulario para editar proyecto"""
    try:
        proyecto = ProyectoService.get_by_id(proyecto_id)
        estados = ProyectoService.get_estados()
        niveles = ProyectoService.get_niveles()

        if not proyecto:
            session['error_message'] = 'Proyecto no encontrado'
            return redirect(url_for('proyecto.get_all_proyectos'))

        return render_template(
            'GestionTemplates/Proyectos/FormularioProyectos.html',
            proyecto=proyecto,
            estados=estados,
            niveles=niveles,
            accion='editar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )

    except Exception as e:
        session['error_message'] = f'Error al obtener el proyecto: {str(e)}'
        return redirect(url_for('proyecto.get_all_proyectos'))


@proyecto_bp.route('/procesar', methods=['POST'])
@require_escritura('em_proyecto')
def procesar_formulario_crear():
    """Procesa el formulario de crear proyecto"""
    return _procesar_formulario_interno(None)


@proyecto_bp.route('/procesar/<int:proyecto_id>', methods=['POST'])
@require_edicion('em_proyecto')
def procesar_formulario_editar(proyecto_id):
    """Procesa el formulario de editar proyecto"""
    return _procesar_formulario_interno(proyecto_id)


def _procesar_formulario_interno(proyecto_id=None):
    """Procesa el formulario de agregar/editar proyecto"""
    try:
        # Obtener datos del formulario
        if request.is_json:
            data = request.get_json()
        else:
            data = {
                'descripcion': request.form.get('descripcion', '').strip(),
                'estado_id': request.form.get('estado_id', '').strip(),
                'nivel_id': request.form.get('nivel_id', '').strip(),
                'fecha_inicio': request.form.get('fecha_inicio', '').strip(),
                'fecha_fin': request.form.get('fecha_fin', '').strip(),
                'url': request.form.get('url', '').strip(),
            }

        # Determinar si es agregar o editar
        if proyecto_id:
            # EDITAR - usamos el proyecto_id de la URL
            resultado, errors = ProyectoService.update(proyecto_id, data)
            mensaje_exito = 'Proyecto actualizado con éxito'
            accion = 'editar'
        else:
            # AGREGAR
            resultado, errors = ProyectoService.create(data)
            mensaje_exito = 'Proyecto creado con éxito'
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

                if proyecto_id:
                    return redirect(
                        url_for(
                            'proyecto.mostrar_formulario_editar',
                            proyecto_id=proyecto_id,
                        )
                    )
                else:
                    return redirect(url_for('proyecto.mostrar_formulario_agregar'))

        # Respuesta exitosa
        if is_api_request() or request.is_json:
            return jsonify(
                {'success': True, 'data': resultado.to_dict(), 'message': mensaje_exito}
            ), (200 if proyecto_id else 201)
        else:
            # Guardar mensaje de éxito en sesión
            session['success_message'] = mensaje_exito
            return redirect(url_for('proyecto.get_all_proyectos'))

    except Exception as e:
        if is_api_request() or request.is_json:
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al procesar el proyecto: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al procesar el proyecto: {str(e)}'
            if proyecto_id:
                return redirect(
                    url_for(
                        'proyecto.mostrar_formulario_editar',
                        proyecto_id=proyecto_id,
                    )
                )
            else:
                return redirect(url_for('proyecto.mostrar_formulario_agregar'))


@proyecto_bp.route('/<int:proyecto_id>', methods=['DELETE'])
@proyecto_bp.route('/eliminar/<int:proyecto_id>', methods=['POST'])
@require_administracion('em_proyecto')
def delete_proyecto(proyecto_id):
    """Elimina un proyecto"""
    try:
        eliminado, errors = ProyectoService.delete(proyecto_id)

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
                return redirect(url_for('proyecto.get_all_proyectos', 
                                      search=search_query, 
                                      page=page))

        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify({'success': True, 'message': 'Proyecto eliminado con éxito'}),
                200,
            )
        else:
            session['success_message'] = 'Proyecto eliminado con éxito'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('proyecto.get_all_proyectos', 
                                  search=search_query, 
                                  page=page))

    except Exception as e:
        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al eliminar proyecto: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al eliminar proyecto: {str(e)}'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('proyecto.get_all_proyectos', 
                                  search=search_query, 
                                  page=page))