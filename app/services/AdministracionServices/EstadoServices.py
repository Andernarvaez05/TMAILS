from app import db
from app.models.Administracion.em_estado_model import Estado
from sqlalchemy.exc import IntegrityError
from app.services.Pagination.base_pagination_service import BasePaginationService

class EstadoService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return Estado

    @classmethod
    def get_search_fields(cls):
        return [Estado.descripcion]

    @classmethod
    def get_default_order(cls):
        return Estado.estado_id.asc()

    @staticmethod
    def get_all():
        try:
            return Estado.query.order_by(Estado.estado_id.asc()).all()
        except Exception as e:
            print(f"Error al obtener estados: {e}")
            return []

    @staticmethod
    def get_by_id(estado_id):
        try:
            if not estado_id:
                return None
            return Estado.query.get(int(estado_id))
        except Exception as e:
            print(f"Error al obtener estado por ID: {e}")
            return None

    @staticmethod
    def validate_data(data, is_update=False, current_id=None):
        errors = []

        # Validar ID (solo en creación, en edición viene en la URL)
        if not is_update:
            estado_id = data.get('estado_id', '').strip()
            if not estado_id:
                errors.append("El ID es obligatorio.")
            else:
                try:
                    estado_id_int = int(estado_id)
                    if estado_id_int <= 0:
                        errors.append("El ID debe ser un número positivo.")
                    else:
                        # Verificar que el ID no exista ya
                        estado_existente = Estado.query.get(estado_id_int)
                        if estado_existente:
                            errors.append(f"Ya existe un estado con el ID {estado_id}.")
                except (ValueError, TypeError):
                    errors.append("El ID debe ser un número válido.")

        # Validar descripción
        descripcion = data.get('descripcion', '').strip()
        if not descripcion:
            errors.append("La descripción es obligatoria.")
        elif len(descripcion) > 250:
            errors.append("La descripción no puede tener más de 250 caracteres.")

        # Verificar que no exista otro estado con la misma descripción (excepto el actual)
        if descripcion and descripcion.strip():
            estado_existente = Estado.query.filter_by(descripcion=descripcion).first()
            if estado_existente and (not is_update or estado_existente.estado_id != current_id):
                errors.append("Ya existe un estado con esa descripción.")

        return errors

    @staticmethod
    def prepare_data(data, is_update=False):
        prepared = {
            'descripcion': data.get('descripcion', '').strip(),
        }
        
        # Solo incluir ID si no es actualización (en actualización viene en la URL)
        if not is_update:
            estado_id = data.get('estado_id', '').strip()
            if estado_id:
                prepared['estado_id'] = int(estado_id)
        
        return prepared

    @staticmethod
    def create(data):
        try:
            # Validar datos
            errors = EstadoService.validate_data(data)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = EstadoService.prepare_data(data)
            
            # Crear nueva instancia con ID manual
            nuevo_estado = Estado(**clean_data)
            
            # Guardar en base de datos
            db.session.add(nuevo_estado)
            db.session.commit()
            
            return nuevo_estado, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad: {e}")
            if "unique constraint" in str(e).lower() or "duplicate" in str(e).lower():
                return None, ["Ya existe un estado con ese ID."]
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al crear estado: {e}")
            return None, [f"Error interno al crear el estado: {str(e)}"]

    @staticmethod
    def update(estado_id, data):
        try:
            if not estado_id:
                return None, ["ID no proporcionado."]

            # Buscar el registro existente
            estado = Estado.query.get(int(estado_id))
            if not estado:
                return None, [f"No se encontró el estado con ID {estado_id}."]

            # Validar datos
            errors = EstadoService.validate_data(data, is_update=True, current_id=estado_id)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = EstadoService.prepare_data(data, is_update=True)
            
            # Actualizar campos (no actualizamos el ID en edición)
            for key, value in clean_data.items():
                setattr(estado, key, value)

            # Guardar cambios
            db.session.commit()
            return estado, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al actualizar: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al actualizar estado: {e}")
            return None, [f"Error interno al actualizar el estado: {str(e)}"]

    @staticmethod
    def delete(estado_id):
        try:
            if not estado_id:
                return False, ["ID no proporcionado."]

            # Buscar el registro
            estado = Estado.query.get(int(estado_id))
            if not estado:
                return False, [f"No se encontró el estado con ID {estado_id}."]

            # Eliminar
            db.session.delete(estado)
            db.session.commit()
            return True, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al eliminar: {e}")
            return False, ["No se puede eliminar: el estado está siendo utilizado por otros datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al eliminar estado: {e}")
            return False, [f"Error interno al eliminar el estado: {str(e)}"]