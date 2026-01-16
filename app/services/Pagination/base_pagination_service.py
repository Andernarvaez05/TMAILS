from abc import ABC, abstractmethod


class BasePaginationService(ABC):

    @classmethod
    @abstractmethod
    def get_model_class(cls):
        """Debe retornar la clase del modelo SQLAlchemy"""
        pass

    @classmethod
    @abstractmethod
    def get_search_fields(cls):
        """Debe retornar lista de campos por los que se puede buscar"""
        pass

    @classmethod
    @abstractmethod
    def get_default_order(cls):
        """Debe retornar el campo de ordenamiento por defecto"""
        pass

    @classmethod
    def apply_additional_filters(cls, query, **kwargs):
        """
        Método que puede ser sobrescrito por las clases hijas
        para aplicar filtros adicionales específicos
        """
        return query

    @classmethod
    def get_paginated(cls, page=1, per_page=1, search_query=None, **kwargs):
        """Método genérico de paginación con soporte para filtros adicionales"""
        try:
            query = cls.get_model_class().query

            # Aplicar filtro de búsqueda si existe
            if search_query and search_query.strip():
                search_fields = cls.get_search_fields()
                search_filter = None

                for field in search_fields:
                    field_filter = field.ilike(f'%{search_query.strip()}%')
                    if search_filter is None:
                        search_filter = field_filter
                    else:
                        search_filter = search_filter | field_filter

                if search_filter is not None:
                    query = query.filter(search_filter)

            # Aplicar filtros adicionales específicos de cada servicio
            query = cls.apply_additional_filters(query, **kwargs)

            # Aplicar ordenamiento y paginar
            pagination = query.order_by(cls.get_default_order()).paginate(
                page=page, per_page=per_page, error_out=False
            )

            return pagination

        except Exception as e:
            print(f"Error al obtener datos paginados: {e}")
            return None

    @classmethod
    def get_total_count(cls, search_query=None, **kwargs):
        """Método genérico para contar registros con filtros adicionales"""
        try:
            query = cls.get_model_class().query

            if search_query and search_query.strip():
                search_term = f"%{search_query.strip()}%"
                search_conditions = []
                for field in cls.get_search_fields():
                    search_conditions.append(field.ilike(search_term))

                from sqlalchemy import or_

                query = query.filter(or_(*search_conditions))

            # Aplicar filtros adicionales
            query = cls.apply_additional_filters(query, **kwargs)

            return query.count()

        except Exception as e:
            print(f"Error al contar registros: {e}")
            return 0