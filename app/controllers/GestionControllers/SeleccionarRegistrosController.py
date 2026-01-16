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
from app.services.GestionServices.SeleccionarRegistrosServices import SeleccionarRegistrosService
from app.models.Gestion.em_proyecto_model import Proyecto
from utils.pagination_utils import (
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


seleccionar_registros_bp = Blueprint('seleccionar_registros', __name__, url_prefix='/Tmailscopiau/seleccionar_registros')

def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )

@seleccionar_registros_bp.route('/', methods=['GET'])
@require_lectura('sl_clientes_emails')
def get_all_registros():
    """Lista todos los registros con opciones de búsqueda y filtro"""
    try:

        page, per_page, search_query = get_pagination_params(request)
        tipo_cliente_filter = request.args.get('tipo_cliente', '')
        sort_by = request.args.get('sort_by', 'identificacion')
        sort_order = request.args.get('sort_order', 'asc')
        
  
        pagination = SeleccionarRegistrosService.get_paginated(
            page=page,
            per_page=per_page,
            search_query=search_query,
            tipo_cliente=tipo_cliente_filter,
            sort_by=sort_by,
            sort_order=sort_order
        )
        
        if not pagination:
            raise Exception("Error al obtener los datos paginados")
        
        search_message = get_search_message(search_query, pagination.total)
        
        # Obtener todos los proyectos para el select
        proyectos = Proyecto.query.order_by(Proyecto.descripcion.asc()).all()
        
        if is_api_request():
            response_data = prepare_pagination_response(
                pagination, search_query, lambda item: item.to_dict()
            )
            return jsonify(response_data), 200
        
        # Obtener mensajes flash
        success_message = session.pop('success_message', None)
        error_message = session.pop('error_message', None)
        
        return render_template(
            'GestionTemplates/SeleccionarRegistros/ListaSeleccionarRegistros.html',
            registros=pagination.items,
            pagination=pagination,
            search_query=search_query,
            search_message=search_message,
            success_message=success_message,
            error_message=error_message,
            tipo_cliente_filter=tipo_cliente_filter,
            sort_by=sort_by,
            sort_order=sort_order,
            proyectos=proyectos
        )
    except Exception as e:
        if is_api_request():
            return (
                jsonify(
                    {
                        'success': False,
                        'message': f'Error al obtener los registros: {str(e)}',
                    }
                ),
                500,
            )
        else:
            session['error_message'] = f'Error al obtener los registros: {str(e)}'
            return (
                render_template(
                    'GestionTemplates/SeleccionarRegistros/ListaSeleccionarRegistros.html',
                    registros=[],
                    error_message=session.pop('error_message', None),
                    proyectos=[]
                ),
                500,
            )

@seleccionar_registros_bp.route('/asignar-proyecto', methods=['POST'])
@require_escritura('sl_clientes_emails')
def asignar_proyecto():
    """Asigna un proyecto a los registros seleccionados"""
    try:
        data = request.get_json()
        registros_ids = data.get('registros_ids', [])
        proyecto_id = data.get('proyecto_id')
        
        # Obtener estados de los checkboxes del modal
        seleccionar_generales = data.get('seleccionar_generales', False)
        seleccionar_masivos = data.get('seleccionar_masivos', False)
        actualizacion_automatica = data.get('actualizacion_automatica', False)
        
        # Validar que se seleccionó un proyecto
        if not proyecto_id:
            return jsonify({
                'success': False,
                'message': 'Debe seleccionar un proyecto'
            }), 400
        
        # Importar el servicio
        from app.services.GestionServices.ListaServices import ListaService
        
        # Llamar al servicio para hacer las inserciones
        success, messages = ListaService.insertar_desde_clientes_emails(
            proyecto_id=proyecto_id,
            registros_ids=registros_ids if registros_ids else None,
            seleccionar_generales=seleccionar_generales,
            seleccionar_masivos=seleccionar_masivos,
            actualizacion_automatica=actualizacion_automatica
        )
        
        if success:
            return jsonify({
                'success': True,
                'message': messages[0] if messages else 'Operación exitosa'
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': messages[0] if messages else 'Error en la operación'
            }), 400
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Error al asignar proyecto: {str(e)}'
        }), 500