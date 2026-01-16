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
from app.services.ReporteServices.ClienteEmailMalService import ClienteEmailMalService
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

cliente_email_mal_bp = Blueprint('cliente_email_mal', __name__, url_prefix='/Tmailscopiau/reportes/emails_mal')

def is_api_request():
    return (
        request.headers.get('Accept') == 'application/json'
        or request.headers.get('Content-Type') == 'application/json'
        or request.args.get('format') == 'json'
    )

@cliente_email_mal_bp.route('/', methods=['GET'])
@require_lectura('sl_clientes_emails_mal')
def get_all_clientes_email_mal():
    """Lista todos los clientes con emails mal formados con opción de búsqueda y ordenamiento"""
    try:
        page, per_page, search_query = get_pagination_params(request)
        order_by = request.args.get('order_by', 'identificacion')
        order_dir = request.args.get('order_dir', 'asc')
        
        pagination = ClienteEmailMalService.get_paginated(
            page=page,
            per_page=per_page,
            search_query=search_query,
            order_by=order_by,
            order_dir=order_dir
        )
        
        if not pagination:
            raise Exception("Error al obtener los datos paginados")
        
        search_message = get_search_message(search_query, pagination.total)
        
        if is_api_request():
            response_data = prepare_pagination_response(
                pagination, search_query, lambda item: item.to_dict()
            )
            return jsonify(response_data), 200
        
        success_message = session.pop('success_message', None)
        error_message = session.pop('error_message', None)
        
        return render_template(
            'ReportesTemplates/ListaClientesEmailMal.html',
            clientes=pagination.items,
            pagination=pagination,
            search_query=search_query,
            search_message=search_message,
            success_message=success_message,
            error_message=error_message,
            order_by=order_by,
            order_dir=order_dir
        )
    except Exception as e:
        if is_api_request():
            return jsonify({'success': False, 'message': f'Error al obtener los clientes: {str(e)}'}), 500
        else:
            session['error_message'] = f'Error al obtener los clientes: {str(e)}'
            return render_template('ReportesTemplates/ListaClientesEmailMal.html', clientes=[], error_message=session.pop('error_message', None)), 500

@cliente_email_mal_bp.route('/export_csv', methods=['GET'])
@require_lectura('sl_clientes_emails_mal')
def export_csv():
    """Exporta los registros a CSV"""
    try:
        page, per_page, search_query = get_pagination_params(request)
        order_by = request.args.get('order_by', 'identificacion')
        order_dir = request.args.get('order_dir', 'asc')

        if search_query:
            pagination = ClienteEmailMalService.get_paginated(page=1, per_page=10000, search_query=search_query, order_by=order_by, order_dir=order_dir)
            registros = pagination.items
            filename = "clientes_emails_mal_busqueda.csv"
        else:
            registros = ClienteEmailMalService.get_all(order_by=order_by, order_dir=order_dir)
            filename = "clientes_emails_mal.csv"

        csv_content = ClienteEmailMalService.export_to_csv(registros)
        if csv_content is None:
            session['error_message'] = 'Error al generar el archivo CSV'
            return redirect(url_for('cliente_email_mal.get_all_clientes_email_mal'))

        return Response(csv_content, mimetype='text/csv', headers={'Content-Disposition': f'attachment; filename={filename}'})
    except Exception as e:
        session['error_message'] = f'Error al exportar CSV: {str(e)}'
        return redirect(url_for('cliente_email_mal.get_all_clientes_email_mal'))

@cliente_email_mal_bp.route('/export_excel', methods=['GET'])
@require_lectura('sl_clientes_emails_mal')
def export_excel():
    """Exporta los registros a Excel"""
    try:
        page, per_page, search_query = get_pagination_params(request)
        order_by = request.args.get('order_by', 'identificacion')
        order_dir = request.args.get('order_dir', 'asc')

        if search_query:
            pagination = ClienteEmailMalService.get_paginated(page=1, per_page=10000, search_query=search_query, order_by=order_by, order_dir=order_dir)
            registros = pagination.items
            filename = "clientes_emails_mal_busqueda.xlsx"
        else:
            registros = ClienteEmailMalService.get_all(order_by=order_by, order_dir=order_dir)
            filename = "clientes_emails_mal.xlsx"

        excel_content = ClienteEmailMalService.export_to_excel(registros)
        if excel_content is None:
            session['error_message'] = 'Error al generar el archivo Excel'
            return redirect(url_for('cliente_email_mal.get_all_clientes_email_mal'))

        return Response(excel_content, mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', headers={'Content-Disposition': f'attachment; filename={filename}'})
    except Exception as e:
        session['error_message'] = f'Error al exportar Excel: {str(e)}'
        return redirect(url_for('cliente_email_mal.get_all_clientes_email_mal'))