from app import db
from app.models.Gestion.seleccionar_registros_model import ClienteEmail
from app.services.Pagination.base_pagination_service import BasePaginationService
from sqlalchemy import or_, cast, String, asc, desc

class SeleccionarRegistrosService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return ClienteEmail

    @classmethod
    def get_search_fields(cls):
        return [
            ClienteEmail.identificacion,
            ClienteEmail.nombre,
            ClienteEmail.apellido,
            ClienteEmail.telefono,
            ClienteEmail.correo1,
            ClienteEmail.correo2,
            ClienteEmail.direccion,
            ClienteEmail.ciudad
        ]

    @classmethod
    def get_default_order(cls):
        return ClienteEmail.identificacion.asc()

    @classmethod
    def get_paginated(cls, page=1, per_page=10, search_query=None, tipo_cliente=None, sort_by='identificacion', sort_order='asc'):
        """Obtiene registros paginados con búsqueda, filtro y ordenamiento"""
        try:
            query = cls.get_model_class().query

            # Aplicar búsqueda
            if search_query:
                search_fields = cls.get_search_fields()
                search_conditions = []
                for field in search_fields:
                  search_conditions.append(field.ilike(f'%{search_query}%'))
                query = query.filter(or_(*search_conditions))

            # Aplicar filtro de tipo de cliente
            if tipo_cliente:
                if tipo_cliente.upper() == 'SI':
                    query = query.filter(ClienteEmail.tipo_cliente == 'SI')
                elif tipo_cliente.upper() == 'NO':
                    query = query.filter(ClienteEmail.tipo_cliente == 'NO')

            # Aplicar ordenamiento
            if sort_by and hasattr(ClienteEmail, sort_by):
                order_column = getattr(ClienteEmail, sort_by)
                if sort_order.lower() == 'desc':
                    query = query.order_by(desc(order_column))
                else:
                    query = query.order_by(asc(order_column))
            else:
                query = query.order_by(cls.get_default_order())

            # Paginar
            pagination = query.paginate(
                page=page,
                per_page=per_page,
                error_out=False
            )

            return pagination

        except Exception as e:
            print(f"Error en get_paginated: {e}")
            import traceback
            traceback.print_exc()
            return None

    @staticmethod
    def get_all():
        """Obtiene todos los registros"""
        try:
            return ClienteEmail.query.order_by(ClienteEmail.identificacion.asc()).all()
        except Exception as e:
            print(f"Error al obtener todos los registros: {e}")
            return []

    @staticmethod
    def get_by_ids(ids_list):
        """Obtiene registros por lista de IDs"""
        try:
            if not ids_list:
                return []
            return ClienteEmail.query.filter(ClienteEmail.identificacion.in_(ids_list)).all()
        except Exception as e:
            print(f"Error al obtener registros por IDs: {e}")
            return []

    @staticmethod
    def get_by_id(identificacion):
        """Obtiene un registro por su identificación"""
        try:
            if not identificacion:
                return None
            return ClienteEmail.query.filter_by(identificacion=identificacion).first()
        except Exception as e:
            print(f"Error al obtener registro por ID: {e}")
            return None
        
    