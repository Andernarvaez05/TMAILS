# app/services/GestionServices/EmailServices.py
from app import db
from app.models.Gestion.em_email_model import Email
from app.models.Gestion.em_proyecto_model import Proyecto
from sqlalchemy.exc import IntegrityError
from app.services.Pagination.base_pagination_service import BasePaginationService

class EmailService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return Email

    @classmethod
    def get_search_fields(cls):
        return [Email.concepto, Email.cuerpo]

    @classmethod
    def get_default_order(cls):
        return Email.id_emails.desc()

    @staticmethod
    def get_all():
        try:
            return Email.query.order_by(Email.id_emails.desc()).all()
        except Exception as e:
            print(f"Error al obtener emails: {e}")
            return []

    @staticmethod
    def get_by_id(email_id):
        try:
            if not email_id:
                return None
            return Email.query.get(int(email_id))
        except Exception as e:
            print(f"Error al obtener email por ID: {e}")
            return None

    @staticmethod
    def get_proyectos():
        """Obtiene todos los proyectos disponibles"""
        try:
            return Proyecto.query.order_by(Proyecto.proyecto_id.desc()).all()
        except Exception as e:
            print(f"Error al obtener proyectos: {e}")
            return []

    @staticmethod
    def validate_data(data, is_update=False, current_id=None):
        errors = []

        # Validar concepto
        concepto = data.get('concepto', '').strip()
        if not concepto:
            errors.append("El concepto es obligatorio.")
        elif len(concepto) > 80:
            errors.append("El concepto no puede tener más de 80 caracteres.")

        # Validar cuerpo
        cuerpo = data.get('cuerpo', '').strip()
        if not cuerpo:
            errors.append("El cuerpo del email es obligatorio.")
        elif len(cuerpo) > 4000:
            errors.append("El cuerpo del email no puede tener más de 4000 caracteres.")

        # Validar proyecto_id (opcional)
        proyecto_id = data.get('proyecto_id', '').strip()
        if proyecto_id:
            try:
                proyecto_id_int = int(proyecto_id)
                proyecto = Proyecto.query.get(proyecto_id_int)
                if not proyecto:
                    errors.append("El proyecto seleccionado no existe.")
            except (ValueError, TypeError):
                errors.append("El proyecto debe ser un número válido.")

        return errors

    @staticmethod
    def prepare_data(data, is_update=False):
        prepared = {
            'concepto': data.get('concepto', '').strip(),
            'cuerpo': data.get('cuerpo', '').strip(),
        }
        
        # Convertir proyecto_id (opcional)
        proyecto_id = data.get('proyecto_id', '').strip()
        
        if proyecto_id:
            try:
                prepared['proyecto_id'] = int(proyecto_id)
            except (ValueError, TypeError):
                prepared['proyecto_id'] = None
        else:
            prepared['proyecto_id'] = None
        
        return prepared

    @staticmethod
    def create(data):
        try:
            # Validar datos
            errors = EmailService.validate_data(data)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = EmailService.prepare_data(data)
            
            # Crear nueva instancia
            nuevo_email = Email(**clean_data)
            
            # Guardar en base de datos
            db.session.add(nuevo_email)
            db.session.commit()
            
            return nuevo_email, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al crear email: {e}")
            return None, [f"Error interno al crear el email: {str(e)}"]

    @staticmethod
    def update(email_id, data):
        try:
            if not email_id:
                return None, ["ID no proporcionado."]

            # Buscar el registro existente
            email = Email.query.get(int(email_id))
            if not email:
                return None, [f"No se encontró el email con ID {email_id}."]

            # Validar datos
            errors = EmailService.validate_data(data, is_update=True, current_id=email_id)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = EmailService.prepare_data(data, is_update=True)
            
            # Actualizar campos
            for key, value in clean_data.items():
                setattr(email, key, value)

            # Guardar cambios
            db.session.commit()
            return email, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al actualizar: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al actualizar email: {e}")
            return None, [f"Error interno al actualizar el email: {str(e)}"]

    @staticmethod
    def delete(email_id):
        try:
            if not email_id:
                return False, ["ID no proporcionado."]

            # Buscar el registro
            email = Email.query.get(int(email_id))
            if not email:
                return False, [f"No se encontró el email con ID {email_id}."]

            # Eliminar
            db.session.delete(email)
            db.session.commit()
            return True, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al eliminar: {e}")
            return False, ["No se puede eliminar: el email está siendo utilizado por otros datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al eliminar email: {e}")
            return False, [f"Error interno al eliminar el email: {str(e)}"]