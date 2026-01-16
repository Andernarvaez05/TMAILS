def get_pagination_params(request):
    """Extrae y valida parámetros de paginación de la request"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 15, type=int)
    search_query = request.args.get('search', '').strip()

    # Validar parámetros
    if page < 1:
        page = 1
    if per_page < 1 or per_page > 100:
        per_page = 10

    if search_query in ['None', 'null', '']:
        search_query = None

    return page, per_page, search_query if search_query else None

def prepare_pagination_response(pagination, search_query, items_transform_func=None):
    """Prepara la respuesta estándar para APIs con paginación"""
    items = pagination.items
    if items_transform_func:
        items = [items_transform_func(item) for item in items]

    return {
        'success': True,
        'data': items,
        'message': 'Datos obtenidos con éxito',
        'pagination': {
            'page': pagination.page,
            'pages': pagination.pages,
            'per_page': pagination.per_page,
            'total': pagination.total,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        },
        'search_query': search_query
    }

def get_search_message(search_query, total_found):
    """Genera mensaje de búsqueda estándar"""
    if search_query:
        return f"Resultados para: '{search_query}' ({total_found} encontrado(s))"
    return None