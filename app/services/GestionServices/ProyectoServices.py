from app import db
from app.models.Gestion.em_proyecto_model import Proyecto
from app.models.Administracion.em_estado_model import Estado
from app.models.Login.LoginModel import Niveles
from sqlalchemy.exc import IntegrityError
from app.services.Pagination.base_pagination_service import BasePaginationService
from datetime import datetime

class ProyectoService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return Proyecto

    @classmethod
    def get_search_fields(cls):
        return [Proyecto.descripcion, Proyecto.url]

    @classmethod
    def get_default_order(cls):
        return Proyecto.proyecto_id.desc()

    @staticmethod
    def get_all():
        try:
            return Proyecto.query.order_by(Proyecto.proyecto_id.desc()).all()
        except Exception as e:
            print(f"Error al obtener proyectos: {e}")
            return []

    @staticmethod
    def get_by_id(proyecto_id):
        try:
            if not proyecto_id:
                return None
            return Proyecto.query.get(int(proyecto_id))
        except Exception as e:
            print(f"Error al obtener proyecto por ID: {e}")
            return None

    @staticmethod
    def get_estados():
        """Obtiene todos los estados disponibles"""
        try:
            return Estado.query.order_by(Estado.estado_id.asc()).all()
        except Exception as e:
            print(f"Error al obtener estados: {e}")
            return []

    @staticmethod
    def get_niveles():
        """Obtiene todos los niveles disponibles"""
        try:
            return Niveles.query.order_by(Niveles.nivel_id.asc()).all()
        except Exception as e:
            print(f"Error al obtener niveles: {e}")
            return []

    @staticmethod
    def validate_data(data, is_update=False, current_id=None):
        errors = []

        # Validar descripción
        descripcion = data.get('descripcion', '').strip()
        if not descripcion:
            errors.append("La descripción es obligatoria.")
        elif len(descripcion) > 255:
            errors.append("La descripción no puede tener más de 255 caracteres.")

        # Validar estado_id
        estado_id = data.get('estado_id', '').strip()
        if not estado_id:
            errors.append("El estado es obligatorio.")
        else:
            try:
                estado_id_int = int(estado_id)
                estado = Estado.query.get(estado_id_int)
                if not estado:
                    errors.append("El estado seleccionado no existe.")
            except (ValueError, TypeError):
                errors.append("El estado debe ser un número válido.")

        # Validar nivel_id
        nivel_id = data.get('nivel_id', '').strip()
        if not nivel_id:
            errors.append("El nivel es obligatorio.")
        else:
            try:
                nivel_id_int = int(nivel_id)
                nivel = Niveles.query.get(nivel_id_int)
                if not nivel:
                    errors.append("El nivel seleccionado no existe.")
            except (ValueError, TypeError):
                errors.append("El nivel debe ser un número válido.")

        # Validar URL
        url = data.get('url', '').strip()
        if url and len(url) > 250:
            errors.append("La URL no puede tener más de 250 caracteres.")

        # Validar fechas
        fecha_inicio_str = data.get('fecha_inicio', '').strip()
        fecha_fin_str = data.get('fecha_fin', '').strip()

        fecha_inicio = None
        fecha_fin = None

        if fecha_inicio_str:
            try:
                fecha_inicio = datetime.strptime(fecha_inicio_str, '%Y-%m-%d')
            except ValueError:
                errors.append("La fecha de inicio debe tener el formato YYYY-MM-DD.")

        if fecha_fin_str:
            try:
                fecha_fin = datetime.strptime(fecha_fin_str, '%Y-%m-%d')
            except ValueError:
                errors.append("La fecha de fin debe tener el formato YYYY-MM-DD.")

        # Validar que fecha_fin no sea anterior a fecha_inicio
        if fecha_inicio and fecha_fin and fecha_fin < fecha_inicio:
            errors.append("La fecha de fin no puede ser anterior a la fecha de inicio.")

        return errors

    @staticmethod
    def prepare_data(data, is_update=False):
        prepared = {
            'descripcion': data.get('descripcion', '').strip(),
            'url': data.get('url', '').strip(),
        }
        
        # Convertir IDs
        estado_id = data.get('estado_id', '').strip()
        nivel_id = data.get('nivel_id', '').strip()
        
        if estado_id:
            prepared['estado_id'] = int(estado_id)
        
        if nivel_id:
            prepared['nivel_id'] = int(nivel_id)

        # Convertir fechas
        fecha_inicio_str = data.get('fecha_inicio', '').strip()
        fecha_fin_str = data.get('fecha_fin', '').strip()

        if fecha_inicio_str:
            prepared['fecha_inicio'] = datetime.strptime(fecha_inicio_str, '%Y-%m-%d')
        else:
            prepared['fecha_inicio'] = None

        if fecha_fin_str:
            prepared['fecha_fin'] = datetime.strptime(fecha_fin_str, '%Y-%m-%d')
        else:
            prepared['fecha_fin'] = None
        
        return prepared

    @staticmethod
    def create(data):
        try:
            # Validar datos
            errors = ProyectoService.validate_data(data)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = ProyectoService.prepare_data(data)
            
            # Crear nueva instancia
            nuevo_proyecto = Proyecto(**clean_data)
            
            # Guardar en base de datos
            db.session.add(nuevo_proyecto)
            db.session.commit()
            
            return nuevo_proyecto, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al crear proyecto: {e}")
            return None, [f"Error interno al crear el proyecto: {str(e)}"]

    @staticmethod
    def update(proyecto_id, data):
        try:
            if not proyecto_id:
                return None, ["ID no proporcionado."]

            # Buscar el registro existente
            proyecto = Proyecto.query.get(int(proyecto_id))
            if not proyecto:
                return None, [f"No se encontró el proyecto con ID {proyecto_id}."]

            # Validar datos
            errors = ProyectoService.validate_data(data, is_update=True, current_id=proyecto_id)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = ProyectoService.prepare_data(data, is_update=True)
            
            # Actualizar campos
            for key, value in clean_data.items():
                setattr(proyecto, key, value)

            # Guardar cambios
            db.session.commit()
            return proyecto, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al actualizar: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al actualizar proyecto: {e}")
            return None, [f"Error interno al actualizar el proyecto: {str(e)}"]

    @staticmethod
    def delete(proyecto_id):
        try:
            if not proyecto_id:
                return False, ["ID no proporcionado."]

            # Buscar el registro
            proyecto = Proyecto.query.get(int(proyecto_id))
            if not proyecto:
                return False, [f"No se encontró el proyecto con ID {proyecto_id}."]

            # Eliminar
            db.session.delete(proyecto)
            db.session.commit()
            return True, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al eliminar: {e}")
            return False, ["No se puede eliminar: el proyecto está siendo utilizado por otros datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al eliminar proyecto: {e}")
            return False, [f"Error interno al eliminar el proyecto: {str(e)}"]