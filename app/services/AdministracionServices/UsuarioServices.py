from app import db
from app.models.Administracion.em_usuario_model import Usuario
from app.models.Login.LoginModel import Niveles, Permisos
from sqlalchemy.exc import IntegrityError
from app.services.Pagination.base_pagination_service import BasePaginationService
from app.services.Login.AuthService import AuthService
import re
import os
import importlib
import inspect

class UsuarioService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return Usuario

    @classmethod
    def get_search_fields(cls):
        return [Usuario.username, Usuario.email, Usuario.nombres, Usuario.apellidos]

    @classmethod
    def get_default_order(cls):
        return Usuario.usuario_id.asc()

    @staticmethod
    def get_all():
        try:
            return Usuario.query.order_by(Usuario.usuario_id.asc()).all()
        except Exception as e:
            print(f"Error al obtener usuarios: {e}")
            return []

    @staticmethod
    def get_by_id(usuario_id):
        try:
            if not usuario_id:
                return None
            return Usuario.query.get(int(usuario_id))
        except Exception as e:
            print(f"Error al obtener usuario por ID: {e}")
            return None
        
    @staticmethod
    def get_all_niveles():
        """Obtener todos los niveles de acceso"""
        try:
            return Niveles.query.all()
        except Exception as e:
            print(f"Error obteniendo niveles: {e}")
            return []

    @staticmethod
    def get_by_username(username):
        try:
            if not username:
                return None
            return Usuario.query.filter_by(username=username).first()
        except Exception as e:
            print(f"Error al obtener usuario por username: {e}")
            return None
        
    @staticmethod
    def validate_password(password):
        """
        Validar que la contraseña cumpla con los requisitos:
        - Máximo 8 caracteres
        - Al menos una mayúscula
        - Al menos una minúscula
        - Al menos un número
        - Al menos un carácter especial
        """
        errores = []

        # Verificar longitud máxima
        if len(password) > 8:
            errores.append("La contraseña no puede tener más de 8 caracteres")

        # Verificar al menos una mayúscula
        if not re.search(r'[A-Z]', password):
            errores.append("La contraseña debe contener al menos una letra mayúscula")

        # Verificar al menos una minúscula
        if not re.search(r'[a-z]', password):
            errores.append("La contraseña debe contener al menos una letra minúscula")

        # Verificar al menos un número
        if not re.search(r'[0-9]', password):
            errores.append("La contraseña debe contener al menos un número")

        # Verificar al menos un carácter especial
        if not re.search(r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?]', password):
            errores.append(
                "La contraseña debe contener al menos un carácter especial (!@#$%^&*()_+-=[]{}|;':\",./<>?)"
            )

        return errores

    @staticmethod
    def validate_data(data, is_update=False, current_id=None):
        errors = []

        # Validar nivel_id
        nivel_id = data.get('nivel_id')
        if not nivel_id or (isinstance(nivel_id, str) and nivel_id.strip() == ''):
            errors.append("Debe seleccionar un nivel.")
        else:
            try:
                nivel_id = int(nivel_id)
                # Verificar que el nivel existe
                from app.models.Login.LoginModel import Niveles
                nivel_existe = Niveles.query.get(nivel_id)
                if not nivel_existe:
                    errors.append("El nivel seleccionado no existe.")
            except (ValueError, TypeError):
                errors.append("El ID de nivel debe ser un número válido.")

        # Validar email
        email = data.get('email', '').strip()
        if email:
            if len(email) > 80:
                errors.append("El email no puede tener más de 80 caracteres.")
            # Validar formato de email
            email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_regex, email):
                errors.append("El formato del email no es válido.")
            # Verificar que el email no esté duplicado
            usuario_existente = Usuario.query.filter_by(email=email).first()
            if usuario_existente and (not is_update or usuario_existente.usuario_id != current_id):
                errors.append("El email ya está registrado.")

        # Validar nombres
        nombres = data.get('nombres', '').strip()
        if not nombres:
            errors.append("Los nombres son obligatorios.")
        elif len(nombres) > 180:
            errors.append("Los nombres no pueden tener más de 180 caracteres.")

        # Validar apellidos
        apellidos = data.get('apellidos', '').strip()
        if not apellidos:
            errors.append("Los apellidos son obligatorios.")
        elif len(apellidos) > 180:
            errors.append("Los apellidos no pueden tener más de 180 caracteres.")

        # Validar teléfono
        telefono = data.get('telefono', '').strip()
        if telefono and len(telefono) > 80:
            errors.append("El teléfono no puede tener más de 80 caracteres.")

        # Validar username
        username = data.get('username', '').strip()
        if not username:
            errors.append("El nombre de usuario es obligatorio.")
        elif len(username) > 80:
            errors.append("El nombre de usuario no puede tener más de 80 caracteres.")
        else:
            # Verificar que el username no esté duplicado
            usuario_existente = Usuario.query.filter_by(username=username).first()
            if usuario_existente and (not is_update or usuario_existente.usuario_id != current_id):
                errors.append("El nombre de usuario ya está en uso.")

        # Validar password (solo en creación o si se proporciona en actualización)
        password = data.get('password', '').strip()
        if password:  # Solo validar si se proporciona contraseña
            errores_password = UsuarioService.validate_password(password)
            errors.extend(errores_password)
        elif not is_update:  # Si es creación, la contraseña es obligatoria
            errors.append("La contraseña es requerida")

        return errors

    @staticmethod
    def prepare_data(data, is_update=False):
        prepared = {
            'nivel_id': int(data.get('nivel_id')) if data.get('nivel_id') else None,
            'email': data.get('email', '').strip(),
            'nombres': data.get('nombres', '').strip(),
            'apellidos': data.get('apellidos', '').strip(),
            'telefono': data.get('telefono', '').strip(),
            'username': data.get('username', '').strip(),
        }
        
        password=AuthService.hash_password(data['password'])
        
        if password:

            prepared['password'] = password  
        elif not is_update:
 
            prepared['password'] = ''
        
        return prepared

    @staticmethod
    def create(data):
        try:
            # Validar datos
            errors = UsuarioService.validate_data(data)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = UsuarioService.prepare_data(data)
            
            # Crear nueva instancia
            nuevo_usuario = Usuario(**clean_data)
            
            # Guardar en base de datos
            db.session.add(nuevo_usuario)
            db.session.commit()
            
            return nuevo_usuario, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad: {e}")
            if "foreign key" in str(e).lower():
                return None, ["El nivel seleccionado no existe."]
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al crear usuario: {e}")
            return None, [f"Error interno al crear el usuario: {str(e)}"]

    @staticmethod
    def update(usuario_id, data):
        try:
            if not usuario_id:
                return None, ["ID no proporcionado."]

            # Buscar el registro existente
            usuario = Usuario.query.get(int(usuario_id))
            if not usuario:
                return None, [f"No se encontró el usuario con ID {usuario_id}."]

            # Validar datos
            errors = UsuarioService.validate_data(data, is_update=True, current_id=usuario_id)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = UsuarioService.prepare_data(data, is_update=True)
            
            # Actualizar campos (excepto password si está vacío)
            for key, value in clean_data.items():
                if key == 'password' and not value:
                    continue  # No actualizar password si está vacío
                setattr(usuario, key, value)

            # Guardar cambios
            db.session.commit()
            return usuario, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al actualizar: {e}")
            if "foreign key" in str(e).lower():
                return None, ["El nivel seleccionado no existe."]
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al actualizar usuario: {e}")
            return None, [f"Error interno al actualizar el usuario: {str(e)}"]

    @staticmethod
    def delete(usuario_id):
        try:
            if not usuario_id:
                return False, ["ID no proporcionado."]

            # Buscar el registro
            usuario = Usuario.query.get(int(usuario_id))
            if not usuario:
                return False, [f"No se encontró el usuario con ID {usuario_id}."]

            # Eliminar
            db.session.delete(usuario)
            db.session.commit()
            return True, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al eliminar: {e}")
            return False, ["No se puede eliminar: el usuario está siendo utilizado por otros datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al eliminar usuario: {e}")
            return False, [f"Error interno al eliminar el usuario: {str(e)}"]
        
    @staticmethod
    def create_nivel(data):
        """Crear nuevo nivel de acceso"""
        try:
            nuevo_nivel = Niveles(
                nivel_nombre=data['nivel_nombre'].strip(),
            )

            db.session.add(nuevo_nivel)
            db.session.commit()

            return nuevo_nivel, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad creando nivel: {e}")
            return None, ["Error de integridad. El ID del nivel ya existe."]
        except Exception as e:
            db.session.rollback()
            print(f"Error creando nivel: {e}")
            return None, ["Error interno del servidor al crear el nivel."]
        
    @staticmethod
    def get_tablas_sistema():
        """Obtener lista de tablas del sistema automáticamente desde los modelos"""
        try:
            from flask import current_app

            # Tablas que solo el admin puede ver (excluir del sistema de permisos)
            tablas_admin_only = ['em_niveles', 'em_permisos', 'em_usuario']
            tablas_sistema = set()

            # Función para cargar modelos dinámicamente
            def load_models_from_directory(directory_path, module_prefix):
                """Carga todos los modelos de un directorio específico"""
                print(f"Buscando modelos en: {directory_path}")  # Debug

                if not os.path.exists(directory_path):
                    print(f"El directorio no existe: {directory_path}")  # Debug
                    return

                archivos_encontrados = os.listdir(directory_path)
                print(f"Archivos en {directory_path}: {archivos_encontrados}")  # Debug

                for filename in archivos_encontrados:
                    if filename.endswith('.py') and not filename.startswith('__'):
                        module_name = filename[:-3]  # Quitar .py

                        # Solo procesar archivos que terminan en Model.py o model.py
                        if not module_name.lower().endswith('model'):
                            continue
                        
                        try:
                            # Importar el módulo dinámicamente
                            module_path = f"{module_prefix}.{module_name}"
                            print(f"Intentando importar: {module_path}")  # Debug
                            module = importlib.import_module(module_path)

                            # Buscar clases que hereden de db.Model
                            for name, obj in inspect.getmembers(module, inspect.isclass):
                                if (hasattr(obj, '__tablename__') and
                                    issubclass(obj, db.Model) and
                                    obj != db.Model):

                                    table_name = obj.__tablename__
                                    print(f"Tabla encontrada: {table_name} en {module_name}")  # Debug

                                    if table_name not in tablas_admin_only:
                                        tablas_sistema.add(table_name)

                        except Exception as e:
                            print(f"Error cargando modelo {module_name}: {e}")
                            import traceback
                            traceback.print_exc()  # Mostrar traceback completo

            # Construir ruta base desde la aplicación Flask
            base_path = os.path.join(current_app.root_path, 'models')
            print(f"Ruta base de modelos: {base_path}")  # Debug

            # Verificar que la carpeta models existe
            if not os.path.exists(base_path):
                print(f"ERROR: No existe la carpeta de modelos en {base_path}")
                return []

            # Cargar modelos de cada área
            areas = ['Administracion', 'Gestion', 'Reportes', 'Login']

            for area in areas:
                area_path = os.path.join(base_path, area)
                module_prefix = f"app.models.{area}"
                load_models_from_directory(area_path, module_prefix)

            resultado = sorted(list(tablas_sistema))
            print(f"Total de tablas encontradas: {len(resultado)}")  # Debug
            print(f"Tablas: {resultado}")  # Debug

            return resultado

        except Exception as e:
            print(f"Error obteniendo tablas del sistema automáticamente: {e}")
            import traceback
            traceback.print_exc()  # Mostrar traceback completo
            return []

    @staticmethod
    def get_permisos_nivel(nivel_id):
        """Obtener permisos actuales para un nivel"""
        try:
            permisos = Permisos.query.filter_by(nivel_id=nivel_id).all()
            permisos_dict = {}
            for permiso in permisos:
                permisos_dict[permiso.nombre_tabla] = permiso.permisos
            return permisos_dict
        except Exception as e:
            print(f"Error obteniendo permisos: {e}")
            return {}

    @staticmethod
    def update_permisos(nivel_id, permisos_data):
        """Actualizar permisos de un nivel"""
        try:
            # Eliminar permisos existentes para este nivel
            Permisos.query.filter_by(nivel_id=nivel_id).delete()

            # Agregar nuevos permisos
            for tabla, nivel_permiso in permisos_data.items():
                if tabla.startswith('permiso_'):
                    nombre_tabla = tabla.replace('permiso_', '')
                    nuevo_permiso = Permisos(
                        nivel_id=nivel_id,
                        nombre_tabla=nombre_tabla,
                        permisos=int(nivel_permiso),
                    )
                    db.session.add(nuevo_permiso)

            db.session.commit()
            return True, []

        except Exception as e:
            db.session.rollback()
            print(f"Error actualizando permisos: {e}")
            return False, ["Error interno del servidor al actualizar permisos."]