from flask import (
    Blueprint,
    request,
    jsonify,
    render_template,
    redirect,
    url_for,
    session,
    Response
)
from app.services.GestionServices.ListaServices import ListaService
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

from datetime import datetime

lista_bp = Blueprint('lista', __name__, url_prefix='/Tmailscopiau/lista')

# Determina si la petición espera una respuesta JSON
def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )


@lista_bp.route('/', methods=['GET'])
@require_lectura('em_lista')
def get_all_listas():
    """Lista todas las listas con opción de búsqueda, filtros y ordenamiento"""
    try:
        # Usar utilidad para obtener parámetros
        page, per_page, search_query = get_pagination_params(request)
        
        # Obtener parámetros de ordenamiento
        order_by = request.args.get('order_by', 'lista_id')
        order_dir = request.args.get('order_dir', 'desc')
        
        # Obtener filtros del request
        filters = {}
        
        # Filtro por proyecto_id
        proyecto_id = request.args.get('proyecto_id', '').strip()
        if proyecto_id:
            filters['proyecto_id'] = proyecto_id
        
        # Filtro por estado_envio_id
        estado_envio_id = request.args.get('estado_envio_id', '').strip()
        if estado_envio_id:
            filters['estado_envio_id'] = estado_envio_id
        
        # Filtro por respuesta
        respuesta = request.args.get('respuesta', '').strip()
        if respuesta:
            filters['respuesta'] = respuesta
        
        # Filtro por rango de fechas
        fecha_desde = request.args.get('fecha_desde', '').strip()
        fecha_hasta = request.args.get('fecha_hasta', '').strip()
        
        if fecha_desde:
            filters['fecha_desde'] = fecha_desde
        if fecha_hasta:
            filters['fecha_hasta'] = fecha_hasta

        # Obtener datos paginados con filtros y ordenamiento
        pagination = ListaService.get_paginated_with_filters(
            page=page, 
            per_page=per_page, 
            search_query=search_query,
            filters=filters if filters else None,
            order_by=order_by,
            order_dir=order_dir
        )

        if not pagination:
            raise Exception("Error al obtener los datos paginados")

        search_message = get_search_message(search_query, pagination.total)

        # Obtener datos para filtros
        proyectos = ListaService.get_proyectos()
        estados_envio = ListaService.get_estados_envio()
        respuestas = ListaService.get_respuestas_distintas()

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
            'GestionTemplates/Listas/ListaListas.html',
            listas=pagination.items,
            pagination=pagination,
            search_query=search_query,
            search_message=search_message,
            success_message=success_message,
            error_message=error_message,
            proyectos=proyectos,
            estados_envio=estados_envio,
            respuestas=respuestas,
            filters=filters,
            order_by=order_by,
            order_dir=order_dir
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener las listas: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al obtener las listas: {str(e)}'
            return (
                render_template(
                    'GestionTemplates/Listas/ListaListas.html',
                    listas=[],
                    error_message=session.pop('error_message', None),
                ),
                500,
            )

@lista_bp.route('/count_filtered', methods=['GET'])
@require_lectura('em_lista')
def count_filtered():
    """Cuenta registros según filtros aplicados"""
    try:
        # Obtener filtros del request
        filters = {}
        
        proyecto_id = request.args.get('proyecto_id', '').strip()
        if proyecto_id:
            filters['proyecto_id'] = proyecto_id
        
        estado_envio_id = request.args.get('estado_envio_id', '').strip()
        if estado_envio_id:
            filters['estado_envio_id'] = estado_envio_id
        
        respuesta = request.args.get('respuesta', '').strip()
        if respuesta:
            filters['respuesta'] = respuesta
        
        fecha_desde = request.args.get('fecha_desde', '').strip()
        fecha_hasta = request.args.get('fecha_hasta', '').strip()
        
        if fecha_desde:
            filters['fecha_desde'] = fecha_desde
        if fecha_hasta:
            filters['fecha_hasta'] = fecha_hasta

        # Obtener query con filtros
        query = ListaService.get_filtered_query(filters if filters else None)
        
        # Contar registros
        count = query.count()
        
        return jsonify({
            'success': True,
            'count': count,
            'filters': filters
        }), 200

    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error al contar registros: {str(e)}',
            'count': 0
        }), 500

@lista_bp.route('/export_csv', methods=['GET'])
@require_lectura('em_lista')
def export_csv():
    """Exporta registros a CSV"""
    try:
        page, per_page, search_query = get_pagination_params(request)
        order_by = request.args.get('order_by', 'lista_id')
        order_dir = request.args.get('order_dir', 'desc')
        
        # Obtener filtros del request
        filters = {}
        
        proyecto_id = request.args.get('proyecto_id', '').strip()
        if proyecto_id:
            filters['proyecto_id'] = proyecto_id
        
        estado_envio_id = request.args.get('estado_envio_id', '').strip()
        if estado_envio_id:
            filters['estado_envio_id'] = estado_envio_id
        
        respuesta = request.args.get('respuesta', '').strip()
        if respuesta:
            filters['respuesta'] = respuesta
        
        fecha_desde = request.args.get('fecha_desde', '').strip()
        fecha_hasta = request.args.get('fecha_hasta', '').strip()
        
        if fecha_desde:
            filters['fecha_desde'] = fecha_desde
        if fecha_hasta:
            filters['fecha_hasta'] = fecha_hasta

        if search_query or filters:
            # Si hay búsqueda o filtros, usar resultados filtrados
            pagination = ListaService.get_paginated_with_filters(
                page=1,
                per_page=10000,
                search_query=search_query,
                filters=filters if filters else None,
                order_by=order_by,
                order_dir=order_dir
            )
            registros = pagination.items
            filename = "listas_filtradas.csv"
        else:
            # Si no hay búsqueda ni filtros, obtener todos
            registros = ListaService.get_all(order_by=order_by, order_dir=order_dir)
            filename = "listas.csv"

        csv_content = ListaService.export_to_csv(registros)
        if csv_content is None:
            session['error_message'] = 'Error al generar el archivo CSV'
            return redirect(url_for('lista.get_all_listas'))

        return Response(
            csv_content,
            mimetype='text/csv',
            headers={'Content-Disposition': f'attachment; filename={filename}'}
        )
    except Exception as e:
        session['error_message'] = f'Error al exportar CSV: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))


@lista_bp.route('/export_excel', methods=['GET'])
@require_lectura('em_lista')
def export_excel():
    """Exporta registros a Excel"""
    try:
        page, per_page, search_query = get_pagination_params(request)
        order_by = request.args.get('order_by', 'lista_id')
        order_dir = request.args.get('order_dir', 'desc')
        
        # Obtener filtros del request
        filters = {}
        
        proyecto_id = request.args.get('proyecto_id', '').strip()
        if proyecto_id:
            filters['proyecto_id'] = proyecto_id
        
        estado_envio_id = request.args.get('estado_envio_id', '').strip()
        if estado_envio_id:
            filters['estado_envio_id'] = estado_envio_id
        
        respuesta = request.args.get('respuesta', '').strip()
        if respuesta:
            filters['respuesta'] = respuesta
        
        fecha_desde = request.args.get('fecha_desde', '').strip()
        fecha_hasta = request.args.get('fecha_hasta', '').strip()
        
        if fecha_desde:
            filters['fecha_desde'] = fecha_desde
        if fecha_hasta:
            filters['fecha_hasta'] = fecha_hasta

        if search_query or filters:
            # Si hay búsqueda o filtros, usar resultados filtrados
            pagination = ListaService.get_paginated_with_filters(
                page=1,
                per_page=10000,
                search_query=search_query,
                filters=filters if filters else None,
                order_by=order_by,
                order_dir=order_dir
            )
            registros = pagination.items
            filename = "listas_filtradas.xlsx"
        else:
            # Si no hay búsqueda ni filtros, obtener todos
            registros = ListaService.get_all(order_by=order_by, order_dir=order_dir)
            filename = "listas.xlsx"

        excel_content = ListaService.export_to_excel(registros)
        if excel_content is None:
            session['error_message'] = 'Error al generar el archivo Excel'
            return redirect(url_for('lista.get_all_listas'))

        return Response(
            excel_content,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            headers={'Content-Disposition': f'attachment; filename={filename}'}
        )
    except Exception as e:
        session['error_message'] = f'Error al exportar Excel: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))


@lista_bp.route('/export_pdf', methods=['GET'])
@require_lectura('em_lista')
def export_pdf():
    """Exporta registros a PDF"""
    try:
        page, per_page, search_query = get_pagination_params(request)
        order_by = request.args.get('order_by', 'lista_id')
        order_dir = request.args.get('order_dir', 'desc')
        
        # Obtener filtros del request
        filters = {}
        
        proyecto_id = request.args.get('proyecto_id', '').strip()
        if proyecto_id:
            filters['proyecto_id'] = proyecto_id
        
        estado_envio_id = request.args.get('estado_envio_id', '').strip()
        if estado_envio_id:
            filters['estado_envio_id'] = estado_envio_id
        
        respuesta = request.args.get('respuesta', '').strip()
        if respuesta:
            filters['respuesta'] = respuesta
        
        fecha_desde = request.args.get('fecha_desde', '').strip()
        fecha_hasta = request.args.get('fecha_hasta', '').strip()
        
        if fecha_desde:
            filters['fecha_desde'] = fecha_desde
        if fecha_hasta:
            filters['fecha_hasta'] = fecha_hasta

        if search_query or filters:
            # Si hay búsqueda o filtros, usar resultados filtrados
            pagination = ListaService.get_paginated_with_filters(
                page=1,
                per_page=10000,
                search_query=search_query,
                filters=filters if filters else None,
                order_by=order_by,
                order_dir=order_dir
            )
            registros = pagination.items
            filename = "listas_filtradas.pdf"
        else:
            # Si no hay búsqueda ni filtros, obtener todos
            registros = ListaService.get_all(order_by=order_by, order_dir=order_dir)
            filename = "listas.pdf"

        pdf_content = ListaService.export_to_pdf(registros)
        if pdf_content is None:
            session['error_message'] = 'Error al generar el archivo PDF'
            return redirect(url_for('lista.get_all_listas'))

        return Response(
            pdf_content,
            mimetype='application/pdf',
            headers={'Content-Disposition': f'attachment; filename={filename}'}
        )
    except Exception as e:
        session['error_message'] = f'Error al exportar PDF: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))


@lista_bp.route('/by_id/<int:lista_id>', methods=['GET'])
@require_lectura('em_lista')
def get_lista_by_id(lista_id):
    """Obtiene una lista específica por ID"""
    try:
        lista = ListaService.get_by_id(lista_id)

        if not lista:
            if is_api_request():
                return (
                    jsonify({'success': False, 'message': 'Lista no encontrada'}),
                    404,
                )
            else:
                session['error_message'] = 'Lista no encontrada'
                return redirect(url_for('lista.get_all_listas'))

        if is_api_request():
            return (
                jsonify(
                    {
                        'success': True,
                        'data': lista.to_dict(),
                        'message': 'Lista obtenida con éxito',
                    }
                ),
                200,
            )

        return render_template(
            'GestionTemplates/Listas/ListaListas.html',
            listas=[lista]
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener la lista: {str(e)}',
                    }
                ),
                500,
            )
        session['error_message'] = f'Error al obtener la lista: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))


@lista_bp.route('/agregar', methods=['GET'])
@require_escritura('em_lista')
def mostrar_formulario_agregar():
    """Muestra el formulario para agregar nueva lista"""
    try:
        proyectos = ListaService.get_proyectos()
        estados_envio = ListaService.get_estados_envio()
        
        return render_template(
            'GestionTemplates/Listas/FormularioListas.html',
            lista=None,
            proyectos=proyectos,
            estados_envio=estados_envio,
            accion='agregar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )
    except Exception as e:
        session['error_message'] = f'Error al mostrar el formulario: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))


@lista_bp.route('/editar/<int:lista_id>', methods=['GET'])
@require_edicion('em_lista')
def mostrar_formulario_editar(lista_id):
    """Muestra el formulario para editar lista"""
    try:
        lista = ListaService.get_by_id(lista_id)
        proyectos = ListaService.get_proyectos()
        estados_envio = ListaService.get_estados_envio()

        if not lista:
            session['error_message'] = 'Lista no encontrada'
            return redirect(url_for('lista.get_all_listas'))

        return render_template(
            'GestionTemplates/Listas/FormularioListas.html',
            lista=lista,
            proyectos=proyectos,
            estados_envio=estados_envio,
            accion='editar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )

    except Exception as e:
        session['error_message'] = f'Error al obtener la lista: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))


@lista_bp.route('/procesar', methods=['POST'])
@require_escritura('em_lista')
def procesar_formulario_crear():
    """Procesa el formulario de crear lista"""
    return _procesar_formulario_interno(None)


@lista_bp.route('/procesar/<int:lista_id>', methods=['POST'])
@require_edicion('em_lista')
def procesar_formulario_editar(lista_id):
    """Procesa el formulario de editar lista"""
    return _procesar_formulario_interno(lista_id)


def _procesar_formulario_interno(lista_id=None):
    """Procesa el formulario de agregar/editar lista"""
    try:
        # Obtener datos del formulario
        if request.is_json:
            data = request.get_json()
        else:
            data = {
                'proyecto_id': request.form.get('proyecto_id', '').strip(),
                'estado_envio_id': request.form.get('estado_envio_id', '').strip(),
                'fecha_envio': request.form.get('fecha_envio', '').strip(),
                'ip_envio': request.form.get('ip_envio', '').strip(),
                'email_envio': request.form.get('email_envio', '').strip(),
                'correo_destinatario': request.form.get('correo_destinatario', '').strip(),
                'nombre_destinatario': request.form.get('nombre_destinatario', '').strip(),
                'fecha_apertura': request.form.get('fecha_apertura', '').strip(),
                'url_formulario': request.form.get('url_formulario', '').strip(),
                'fecha_aceptacion': request.form.get('fecha_aceptacion', '').strip(),
                'identificacion': request.form.get('identificacion', '').strip(),
                'ip': request.form.get('ip', '').strip(),
                'os': request.form.get('os', '').strip(),
                'browser': request.form.get('browser', '').strip(),
                'respuesta': request.form.get('respuesta', '').strip(),
                'fecha_anterior': request.form.get('fecha_anterior', '').strip(),
                'correo_cc': request.form.get('correo_cc', '').strip(),
            }

        # Determinar si es agregar o editar
        if lista_id:
            # EDITAR - usamos el lista_id de la URL
            resultado, errors = ListaService.update(lista_id, data)
            mensaje_exito = 'Lista actualizada con éxito'
            accion = 'editar'
        else:
            # AGREGAR
            resultado, errors = ListaService.create(data)
            mensaje_exito = 'Lista creada con éxito'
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

                if lista_id:
                    return redirect(
                        url_for(
                            'lista.mostrar_formulario_editar',
                            lista_id=lista_id,
                        )
                    )
                else:
                    return redirect(url_for('lista.mostrar_formulario_agregar'))

        # Respuesta exitosa
        if is_api_request() or request.is_json:
            return jsonify(
                {'success': True, 'data': resultado.to_dict(), 'message': mensaje_exito}
            ), (200 if lista_id else 201)
        else:
            # Guardar mensaje de éxito en sesión
            session['success_message'] = mensaje_exito
            return redirect(url_for('lista.get_all_listas'))

    except Exception as e:
        if is_api_request() or request.is_json:
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al procesar la lista: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al procesar la lista: {str(e)}'
            if lista_id:
                return redirect(
                    url_for(
                        'lista.mostrar_formulario_editar',
                        lista_id=lista_id,
                    )
                )
            else:
                return redirect(url_for('lista.mostrar_formulario_agregar'))


@lista_bp.route('/<int:lista_id>', methods=['DELETE'])
@lista_bp.route('/eliminar/<int:lista_id>', methods=['POST'])
@require_administracion('em_lista')
def delete_lista(lista_id):
    """Elimina una lista"""
    try:
        eliminado, errors = ListaService.delete(lista_id)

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
                return redirect(url_for('lista.get_all_listas', 
                                      search=search_query, 
                                      page=page))

        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify({'success': True, 'message': 'Lista eliminada con éxito'}),
                200,
            )
        else:
            session['success_message'] = 'Lista eliminada con éxito'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('lista.get_all_listas', 
                                  search=search_query, 
                                  page=page))

    except Exception as e:
        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al eliminar lista: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al eliminar lista: {str(e)}'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('lista.get_all_listas', 
                                  search=search_query, 
                                  page=page))

@lista_bp.route('/enviar_individual/<int:lista_id>', methods=['POST'])
@require_administracion('em_lista')
def enviar_correo_individual_route(lista_id):
    """Envía correo individual (EM ENVÍO)"""
    try:
        # Obtener correo_cc del formulario
        correo_cc = request.form.get('correo_cc', '').strip()
        
        # Enviar correo
        exito, mensajes, lista_actualizada = ListaService.enviar_correo_simple(lista_id, correo_cc)
        
        if exito:
            session['success_message'] = mensajes[0]
        else:
            session['error_message'] = ' '.join(mensajes)
        
        # Mantener parámetros de búsqueda
        search_query = request.form.get('search', request.args.get('search', ''))
        page = request.form.get('page', request.args.get('page', 1))
        
        return redirect(url_for('lista.get_all_listas', search=search_query, page=page))
        
    except Exception as e:
        session['error_message'] = f'Error al enviar correo: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))

@lista_bp.route('/enviar_masivo', methods=['POST'])
@require_administracion('em_lista')
def enviar_correo_masivo_route():
    """Envía correos masivos según filtros"""
    try:
        # Obtener filtros del request
        filters = {}
        
        proyecto_id = request.form.get('proyecto_id', '').strip()
        if proyecto_id:
            filters['proyecto_id'] = proyecto_id
        
        estado_envio_id = request.form.get('estado_envio_id', '').strip()
        if estado_envio_id:
            filters['estado_envio_id'] = estado_envio_id
        
        respuesta = request.form.get('respuesta', '').strip()
        if respuesta:
            filters['respuesta'] = respuesta
        
        fecha_desde = request.form.get('fecha_desde', '').strip()
        if fecha_desde:
            filters['fecha_desde'] = fecha_desde
            
        fecha_hasta = request.form.get('fecha_hasta', '').strip()
        if fecha_hasta:
            filters['fecha_hasta'] = fecha_hasta
        
        # Enviar correos masivos
        resultado = ListaService.enviar_correos_masivos_filtrados(filters if filters else None)
        
        if resultado['exito']:
            session['success_message'] = resultado['mensaje']
        else:
            session['error_message'] = resultado['mensaje']
            if resultado['errores']:
                session['error_message'] += f" Primeros errores: {', '.join(resultado['errores'][:3])}"
        
        return redirect(url_for('lista.get_all_listas'))
        
    except Exception as e:
        session['error_message'] = f'Error en envío masivo: {str(e)}'
        return redirect(url_for('lista.get_all_listas'))