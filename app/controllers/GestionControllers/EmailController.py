from flask import (
    Blueprint,
    request,
    jsonify,
    render_template,
    redirect,
    url_for,
    session,
)
from app.services.GestionServices.EmailServices import EmailService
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

email_bp = Blueprint('email', __name__, url_prefix='/Tmailscopiau/email')

# Determina si la petición espera una respuesta JSON
def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )


@email_bp.route('/', methods=['GET'])
@require_lectura('em_email')
def get_all_emails():
    """Lista todos los emails con opción de búsqueda"""
    try:
        # Usar utilidad para obtener parámetros
        page, per_page, search_query = get_pagination_params(request)

        # Obtener datos paginados
        pagination = EmailService.get_paginated(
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
            'GestionTemplates/Emails/ListaEmails.html',
            emails=pagination.items,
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
                        'message': f'Error al obtener los emails: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al obtener los emails: {str(e)}'
            return (
                render_template(
                    'GestionTemplates/Emails/ListaEmails.html',
                    emails=[],
                    error_message=session.pop('error_message', None),
                ),
                500,
            )


@email_bp.route('/by_id/<int:email_id>', methods=['GET'])
@require_lectura('em_email')
def get_email_by_id(email_id):
    """Obtiene un email específico por ID"""
    try:
        email = EmailService.get_by_id(email_id)

        if not email:
            if is_api_request():
                return (
                    jsonify({'success': False, 'message': 'Email no encontrado'}),
                    404,
                )
            else:
                session['error_message'] = 'Email no encontrado'
                return redirect(url_for('email.get_all_emails'))

        if is_api_request():
            return (
                jsonify(
                    {
                        'success': True,
                        'data': email.to_dict(),
                        'message': 'Email obtenido con éxito',
                    }
                ),
                200,
            )

        return render_template(
            'GestionTemplates/Emails/ListaEmails.html',
            emails=[email]
        )

    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener el email: {str(e)}',
                    }
                ),
                500,
            )
        session['error_message'] = f'Error al obtener el email: {str(e)}'
        return redirect(url_for('email.get_all_emails'))


@email_bp.route('/agregar', methods=['GET'])
@require_escritura('em_email')
def mostrar_formulario_agregar():
    """Muestra el formulario para agregar nuevo email"""
    try:
        proyectos = EmailService.get_proyectos()
        
        return render_template(
            'GestionTemplates/Emails/FormularioEmails.html',
            email=None,
            proyectos=proyectos,
            accion='agregar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )
    except Exception as e:
        session['error_message'] = f'Error al mostrar el formulario: {str(e)}'
        return redirect(url_for('email.get_all_emails'))


@email_bp.route('/editar/<int:email_id>', methods=['GET'])
@require_edicion('em_email')
def mostrar_formulario_editar(email_id):
    """Muestra el formulario para editar email"""
    try:
        email = EmailService.get_by_id(email_id)
        proyectos = EmailService.get_proyectos()

        if not email:
            session['error_message'] = 'Email no encontrado'
            return redirect(url_for('email.get_all_emails'))

        return render_template(
            'GestionTemplates/Emails/FormularioEmails.html',
            email=email,
            proyectos=proyectos,
            accion='editar',
            errors=session.pop('form_errors', []),
            form_data=session.pop('form_data', {}),
        )

    except Exception as e:
        session['error_message'] = f'Error al obtener el email: {str(e)}'
        return redirect(url_for('email.get_all_emails'))


@email_bp.route('/procesar', methods=['POST'])
@require_escritura('em_email')
def procesar_formulario_crear():
    """Procesa el formulario de crear email"""
    return _procesar_formulario_interno(None)


@email_bp.route('/procesar/<int:email_id>', methods=['POST'])
@require_edicion('em_email')
def procesar_formulario_editar(email_id):
    """Procesa el formulario de editar email"""
    return _procesar_formulario_interno(email_id)


def _procesar_formulario_interno(email_id=None):
    """Procesa el formulario de agregar/editar email"""
    try:
        # Obtener datos del formulario
        if request.is_json:
            data = request.get_json()
        else:
            data = {
                'proyecto_id': request.form.get('proyecto_id', '').strip(),
                'concepto': request.form.get('concepto', '').strip(),
                'cuerpo': request.form.get('cuerpo', '').strip(),
            }

        # Determinar si es agregar o editar
        if email_id:
            # EDITAR - usamos el email_id de la URL
            resultado, errors = EmailService.update(email_id, data)
            mensaje_exito = 'Email actualizado con éxito'
            accion = 'editar'
        else:
            # AGREGAR
            resultado, errors = EmailService.create(data)
            mensaje_exito = 'Email creado con éxito'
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

                if email_id:
                    return redirect(
                        url_for(
                            'email.mostrar_formulario_editar',
                            email_id=email_id,
                        )
                    )
                else:
                    return redirect(url_for('email.mostrar_formulario_agregar'))

        # Respuesta exitosa
        if is_api_request() or request.is_json:
            return jsonify(
                {'success': True, 'data': resultado.to_dict(), 'message': mensaje_exito}
            ), (200 if email_id else 201)
        else:
            # Guardar mensaje de éxito en sesión
            session['success_message'] = mensaje_exito
            return redirect(url_for('email.get_all_emails'))

    except Exception as e:
        if is_api_request() or request.is_json:
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al procesar el email: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al procesar el email: {str(e)}'
            if email_id:
                return redirect(
                    url_for(
                        'email.mostrar_formulario_editar',
                        email_id=email_id,
                    )
                )
            else:
                return redirect(url_for('email.mostrar_formulario_agregar'))


@email_bp.route('/<int:email_id>', methods=['DELETE'])
@email_bp.route('/eliminar/<int:email_id>', methods=['POST'])
@require_administracion('em_email')
def delete_email(email_id):
    """Elimina un email"""
    try:
        eliminado, errors = EmailService.delete(email_id)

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
                return redirect(url_for('email.get_all_emails', 
                                      search=search_query, 
                                      page=page))

        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify({'success': True, 'message': 'Email eliminado con éxito'}),
                200,
            )
        else:
            session['success_message'] = 'Email eliminado con éxito'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('email.get_all_emails', 
                                  search=search_query, 
                                  page=page))

    except Exception as e:
        if is_api_request() or request.method == 'DELETE':
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al eliminar email: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al eliminar email: {str(e)}'
            # Mantener parámetros de búsqueda y paginación al redirigir
            search_query = request.form.get('search', request.args.get('search', ''))
            page = request.form.get('page', request.args.get('page', 1))
            return redirect(url_for('email.get_all_emails', 
                                  search=search_query, 
                                  page=page))