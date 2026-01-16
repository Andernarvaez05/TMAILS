from app import db
from app.models.Administracion.em_estado_envio_model import EstadoEnvio
from sqlalchemy.exc import IntegrityError
from app.services.Pagination.base_pagination_service import BasePaginationService

class EstadoEnvioService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return EstadoEnvio

    @classmethod
    def get_search_fields(cls):
        return [EstadoEnvio.descripcion]

    @classmethod
    def get_default_order(cls):
        return EstadoEnvio.estado_envio_id.asc()

    @staticmethod
    def get_all():
        try:
            return EstadoEnvio.query.order_by(EstadoEnvio.estado_envio_id.asc()).all()
        except Exception as e:
            print(f"Error al obtener estados de envío: {e}")
            return []

    @staticmethod
    def get_by_id(estado_envio_id):
        try:
            if not estado_envio_id:
                return None
            return EstadoEnvio.query.get(int(estado_envio_id))
        except Exception as e:
            print(f"Error al obtener estado de envío por ID: {e}")
            return None

    @staticmethod
    def validate_data(data, is_update=False, current_id=None):
        errors = []

        # Validar ID (solo en creación, en edición viene en la URL)
        if not is_update:
            estado_envio_id = data.get('estado_envio_id', '').strip()
            if not estado_envio_id:
                errors.append("El ID es obligatorio.")
            else:
                try:
                    estado_envio_id_int = int(estado_envio_id)
                    if estado_envio_id_int <= 0:
                        errors.append("El ID debe ser un número positivo.")
                    else:
                        # Verificar que el ID no exista ya
                        estado_existente = EstadoEnvio.query.get(estado_envio_id_int)
                        if estado_existente:
                            errors.append(f"Ya existe un estado de envío con el ID {estado_envio_id}.")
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
            estado_existente = EstadoEnvio.query.filter_by(descripcion=descripcion).first()
            if estado_existente and (not is_update or estado_existente.estado_envio_id != current_id):
                errors.append("Ya existe un estado de envío con esa descripción.")

        return errors

    @staticmethod
    def prepare_data(data, is_update=False):
        prepared = {
            'descripcion': data.get('descripcion', '').strip(),
        }
        
        # Solo incluir ID si no es actualización (en actualización viene en la URL)
        if not is_update:
            estado_envio_id = data.get('estado_envio_id', '').strip()
            if estado_envio_id:
                prepared['estado_envio_id'] = int(estado_envio_id)
        
        return prepared

    @staticmethod
    def create(data):
        try:
            # Validar datos
            errors = EstadoEnvioService.validate_data(data)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = EstadoEnvioService.prepare_data(data)
            
            # Crear nueva instancia con ID manual
            nuevo_estado_envio = EstadoEnvio(**clean_data)
            
            # Guardar en base de datos
            db.session.add(nuevo_estado_envio)
            db.session.commit()
            
            return nuevo_estado_envio, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad: {e}")
            if "unique constraint" in str(e).lower() or "duplicate" in str(e).lower():
                return None, ["Ya existe un estado de envío con ese ID."]
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al crear estado de envío: {e}")
            return None, [f"Error interno al crear el estado de envío: {str(e)}"]

    @staticmethod
    def update(estado_envio_id, data):
        try:
            if not estado_envio_id:
                return None, ["ID no proporcionado."]

            # Buscar el registro existente
            estado_envio = EstadoEnvio.query.get(int(estado_envio_id))
            if not estado_envio:
                return None, [f"No se encontró el estado de envío con ID {estado_envio_id}."]

            # Validar datos
            errors = EstadoEnvioService.validate_data(data, is_update=True, current_id=estado_envio_id)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = EstadoEnvioService.prepare_data(data, is_update=True)
            
            # Actualizar campos (no actualizamos el ID en edición)
            for key, value in clean_data.items():
                setattr(estado_envio, key, value)

            # Guardar cambios
            db.session.commit()
            return estado_envio, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al actualizar: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al actualizar estado de envío: {e}")
            return None, [f"Error interno al actualizar el estado de envío: {str(e)}"]

    @staticmethod
    def delete(estado_envio_id):
        try:
            if not estado_envio_id:
                return False, ["ID no proporcionado."]

            # Buscar el registro
            estado_envio = EstadoEnvio.query.get(int(estado_envio_id))
            if not estado_envio:
                return False, [f"No se encontró el estado de envío con ID {estado_envio_id}."]

            # Eliminar
            db.session.delete(estado_envio)
            db.session.commit()
            return True, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al eliminar: {e}")
            return False, ["No se puede eliminar: el estado de envío está siendo utilizado por otros datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al eliminar estado de envío: {e}")
            return False, [f"Error interno al eliminar el estado de envío: {str(e)}"]