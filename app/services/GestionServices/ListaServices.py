from app import db
from app.models.Gestion.em_lista_model import Lista
from app.models.Gestion.em_proyecto_model import Proyecto
from app.models.Administracion.em_estado_envio_model import EstadoEnvio
from app.services.GestionServices.email_service import enviar_correo_individual, enviar_correos_masivos
from sqlalchemy.exc import IntegrityError
from sqlalchemy import asc, desc
from app.services.Pagination.base_pagination_service import BasePaginationService
from datetime import datetime
import csv
import io
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import logging

# Configurar el logger para este módulo específico
logger = logging.getLogger(__name__)

class ListaService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return Lista

    @classmethod
    def get_search_fields(cls):
        return [
            Lista.correo_destinatario,
            Lista.nombre_destinatario,
            Lista.email_envio,
            Lista.respuesta,
            Lista.identificacion,
            Lista.ip_envio,
            Lista.ip,
            Lista.os,
            Lista.browser,
            Lista.correo_cc
        ]

    @classmethod
    def get_default_order(cls):
        return Lista.lista_id.desc()

    @staticmethod
    def get_all(order_by='lista_id', order_dir='desc'):
        """Obtiene todos los registros con ordenamiento"""
        try:
            query = Lista.query
            order_column = getattr(Lista, order_by, None)
            if order_column is not None:
                if order_dir.lower() == 'desc':
                    query = query.order_by(desc(order_column))
                else:
                    query = query.order_by(asc(order_column))
            else:
                query = query.order_by(Lista.lista_id.desc())
            return query.all()
        except Exception as e:
            print(f"Error al obtener todas las listas: {e}")
            return []

    @staticmethod
    def get_by_id(lista_id):
        try:
            if not lista_id:
                return None
            return Lista.query.get(int(lista_id))
        except Exception as e:
            print(f"Error al obtener lista por ID: {e}")
            return None

    @staticmethod
    def get_proyectos():
        """Obtiene todos los proyectos disponibles"""
        try:
            return Proyecto.query.order_by(Proyecto.proyecto_id.asc()).all()
        except Exception as e:
            print(f"Error al obtener proyectos: {e}")
            return []

    @staticmethod
    def get_estados_envio():
        """Obtiene todos los estados de envío disponibles"""
        try:
            return EstadoEnvio.query.order_by(EstadoEnvio.estado_envio_id.asc()).all()
        except Exception as e:
            print(f"Error al obtener estados de envío: {e}")
            return []

    @staticmethod
    def get_respuestas_distintas():
        """Obtiene respuestas distintas de la tabla"""
        try:
            respuestas = db.session.query(Lista.respuesta).distinct().filter(Lista.respuesta.isnot(None)).all()
            return [r[0] for r in respuestas if r[0]]
        except Exception as e:
            print(f"Error al obtener respuestas: {e}")
            return []

    @staticmethod
    def get_filtered_query(filters=None, order_by='lista_id', order_dir='desc'):
        """Obtiene query con filtros y ordenamiento aplicados"""
        query = Lista.query
        
        if filters:
            # Filtro por proyecto_id
            if 'proyecto_id' in filters and filters['proyecto_id']:
                query = query.filter(Lista.proyecto_id == int(filters['proyecto_id']))
            
            # Filtro por estado_envio_id
            if 'estado_envio_id' in filters and filters['estado_envio_id']:
                query = query.filter(Lista.estado_envio_id == int(filters['estado_envio_id']))
            
            # Filtro por respuesta
            if 'respuesta' in filters and filters['respuesta']:
                query = query.filter(Lista.respuesta == filters['respuesta'])
            
            # Filtro por rango de fechas
            if 'fecha_desde' in filters and filters['fecha_desde']:
                fecha_desde = datetime.strptime(filters['fecha_desde'], '%Y-%m-%d')
                query = query.filter(Lista.fecha_envio >= fecha_desde)
            
            if 'fecha_hasta' in filters and filters['fecha_hasta']:
                fecha_hasta = datetime.strptime(filters['fecha_hasta'], '%Y-%m-%d')
                fecha_hasta = fecha_hasta.replace(hour=23, minute=59, second=59)
                query = query.filter(Lista.fecha_envio <= fecha_hasta)
        
        # Aplicar ordenamiento
        order_column = getattr(Lista, order_by, None)
        if order_column is not None:
            if order_dir.lower() == 'desc':
                query = query.order_by(desc(order_column))
            else:
                query = query.order_by(asc(order_column))
        else:
            query = query.order_by(Lista.lista_id.desc())
        
        return query

    @staticmethod
    def get_paginated_with_filters(page=1, per_page=20, search_query='', filters=None, order_by='lista_id', order_dir='desc'):
        """Obtiene datos paginados con filtros y ordenamiento"""
        try:
            query = ListaService.get_filtered_query(filters, order_by, order_dir)
            
            # Aplicar búsqueda si existe
            if search_query:
                search_conditions = []
                for field in ListaService.get_search_fields():
                    search_conditions.append(field.ilike(f'%{search_query}%'))
                query = query.filter(db.or_(*search_conditions))
            
            return query.paginate(page=page, per_page=per_page, error_out=False)
        except Exception as e:
            print(f"Error al obtener datos paginados con filtros: {e}")
            return None

    @staticmethod
    def validate_data(data, is_update=False, current_id=None):
        errors = []

        # Validar correo_destinatario
        correo_destinatario = data.get('correo_destinatario', '').strip()
        if not correo_destinatario:
            errors.append("El correo destinatario es obligatorio.")
        elif len(correo_destinatario) > 200:
            errors.append("El correo destinatario no puede tener más de 200 caracteres.")
        
        # Validar proyecto_id
        proyecto_id = data.get('proyecto_id', '').strip()
        if proyecto_id:
            try:
                proyecto_id_int = int(proyecto_id)
                proyecto = Proyecto.query.get(proyecto_id_int)
                if not proyecto:
                    errors.append("El proyecto seleccionado no existe.")
            except (ValueError, TypeError):
                errors.append("El proyecto debe ser un número válido.")

        # Validar estado_envio_id
        estado_envio_id = data.get('estado_envio_id', '').strip()
        if estado_envio_id:
            try:
                estado_envio_id_int = int(estado_envio_id)
                estado_envio = EstadoEnvio.query.get(estado_envio_id_int)
                if not estado_envio:
                    errors.append("El estado de envío seleccionado no existe.")
            except (ValueError, TypeError):
                errors.append("El estado de envío debe ser un número válido.")

        return errors

    @staticmethod
    def prepare_data(data, is_update=False):
        prepared = {}
        
        # Campos de texto - TODOS los campos
        text_fields = [
            'ip_envio', 'email_envio', 'correo_destinatario',
            'nombre_destinatario', 'url_formulario', 'identificacion',
            'ip', 'os', 'browser', 'respuesta', 'correo_cc'
        ]
        
        for field in text_fields:
            if field in data:
                prepared[field] = data.get(field, '').strip()
        
        # Campos numéricos
        if 'proyecto_id' in data and data['proyecto_id']:
            prepared['proyecto_id'] = int(data['proyecto_id'])
        
        if 'estado_envio_id' in data and data['estado_envio_id']:
            prepared['estado_envio_id'] = int(data['estado_envio_id'])
        
        # Campos de fecha - TODOS los campos de fecha
        date_fields = ['fecha_envio', 'fecha_apertura', 'fecha_aceptacion', 'fecha_anterior']
        for field in date_fields:
            if field in data and data[field]:
                try:
                    # Intentar diferentes formatos de fecha
                    for fmt in ('%Y-%m-%dT%H:%M', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d'):
                        try:
                            prepared[field] = datetime.strptime(data[field], fmt)
                            break
                        except ValueError:
                            continue
                except Exception:
                    prepared[field] = None
        
        return prepared

    @staticmethod
    def create(data):
        try:
            # Validar datos
            errors = ListaService.validate_data(data)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = ListaService.prepare_data(data)
            
            # Crear nueva instancia
            nueva_lista = Lista(**clean_data)
            
            # Guardar en base de datos
            db.session.add(nueva_lista)
            db.session.commit()
            
            return nueva_lista, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al crear lista: {e}")
            return None, [f"Error interno al crear la lista: {str(e)}"]

    @staticmethod
    def update(lista_id, data):
        try:
            if not lista_id:
                return None, ["ID no proporcionado."]

            # Buscar el registro existente
            lista = Lista.query.get(int(lista_id))
            if not lista:
                return None, [f"No se encontró la lista con ID {lista_id}."]

            # Validar datos
            errors = ListaService.validate_data(data, is_update=True, current_id=lista_id)
            if errors:
                return None, errors

            # Preparar datos limpios
            clean_data = ListaService.prepare_data(data, is_update=True)
            
            # Actualizar campos
            for key, value in clean_data.items():
                setattr(lista, key, value)

            # Guardar cambios
            db.session.commit()
            return lista, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al actualizar: {e}")
            return None, ["Error de integridad en los datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al actualizar lista: {e}")
            return None, [f"Error interno al actualizar la lista: {str(e)}"]

    @staticmethod
    def delete(lista_id):
        try:
            if not lista_id:
                return False, ["ID no proporcionado."]

            # Buscar el registro
            lista = Lista.query.get(int(lista_id))
            if not lista:
                return False, [f"No se encontró la lista con ID {lista_id}."]

            # Eliminar
            db.session.delete(lista)
            db.session.commit()
            return True, []

        except IntegrityError as e:
            db.session.rollback()
            print(f"Error de integridad al eliminar: {e}")
            return False, ["No se puede eliminar: la lista está siendo utilizada por otros datos."]
        except Exception as e:
            db.session.rollback()
            print(f"Error al eliminar lista: {e}")
            return False, [f"Error interno al eliminar la lista: {str(e)}"]
        
    # ===== MANEJAR INSERCIONES MASIVAS =====
    @staticmethod
    def insertar_desde_clientes_emails(proyecto_id, registros_ids=None, seleccionar_generales=False, 
                                   seleccionar_masivos=False, actualizacion_automatica=False):
        from app.models.Gestion.seleccionar_registros_model import ClienteEmail
        from sqlalchemy import text
        
        try:
            # Validar que se proporcionó un proyecto
            if not proyecto_id:
                return False, ["Debe seleccionar un proyecto"]

            proyecto_id_int = int(proyecto_id)

            # Verificar que el proyecto existe
            proyecto = Proyecto.query.get(proyecto_id_int)
            if not proyecto:
                return False, ["El proyecto seleccionado no existe"]

            registros_insertados = 0

            # CASO 1: Actualización automática (todos los registros)
            if actualizacion_automatica:
                query_clientes = ClienteEmail.query

            # CASO 2: Registros generales (tipo_cliente = 'NO')
            elif seleccionar_generales:
                query_clientes = ClienteEmail.query.filter(ClienteEmail.tipo_cliente == 'NO')

            # CASO 3: Registros masivos (tipo_cliente = 'SI')
            elif seleccionar_masivos:
                query_clientes = ClienteEmail.query.filter(ClienteEmail.tipo_cliente == 'SI')

            # CASO 4: Solo los registros seleccionados (caso base)
            else:
                if not registros_ids or len(registros_ids) == 0:
                    return False, ["No hay registros seleccionados"]
                query_clientes = ClienteEmail.query.filter(ClienteEmail.identificacion.in_(registros_ids))

            # Obtener todos los clientes según el filtro aplicado
            clientes = query_clientes.all()

            if not clientes:
                return False, ["No se encontraron registros para insertar"]

            # Obtener identificaciones que ya existen en em_lista para este proyecto
            identificaciones_existentes = db.session.query(Lista.identificacion).filter(
                Lista.proyecto_id == proyecto_id_int,
                Lista.identificacion.isnot(None)
            ).all()
            identificaciones_existentes_set = {id[0] for id in identificaciones_existentes if id[0]}

            # Insertar cada cliente que no exista ya
            for cliente in clientes:
                # Verificar que la identificación no exista ya para este proyecto
                if cliente.identificacion in identificaciones_existentes_set:
                    continue
                
                # Construir correo destinatario (concatenar correo1 y correo2)
                correo_destinatario = ""
                if cliente.correo1 and cliente.correo2:
                    correo_destinatario = f"{cliente.correo1} ; {cliente.correo2}"
                elif cliente.correo1:
                    correo_destinatario = cliente.correo1
                elif cliente.correo2:
                    correo_destinatario = cliente.correo2

                # Construir nombre destinatario (concatenar nombre y apellido)
                nombre_destinatario = ""
                if cliente.nombre and cliente.apellido:
                    nombre_destinatario = f"{cliente.nombre}  {cliente.apellido}"
                elif cliente.nombre:
                    nombre_destinatario = cliente.nombre
                elif cliente.apellido:
                    nombre_destinatario = cliente.apellido

                # Crear nuevo registro en em_lista
                nueva_lista = Lista(
                    proyecto_id=proyecto_id_int,
                    estado_envio_id=1,  # Estado fijo = 1
                    fecha_envio=None,
                    ip_envio=None,
                    email_envio=None,
                    correo_destinatario=correo_destinatario,
                    nombre_destinatario=nombre_destinatario,
                    fecha_apertura=None,
                    url_formulario=None,
                    fecha_aceptacion=None,
                    identificacion=cliente.identificacion,
                    ip=None,
                    os=None,
                    browser=None,
                    respuesta=None,
                    fecha_anterior=None,
                    correo_cc=None
                )

                db.session.add(nueva_lista)
                registros_insertados += 1

            # Confirmar transacción
            db.session.commit()

            return True, [f"Se insertaron {registros_insertados} registro(s) exitosamente"]

        except Exception as e:
            db.session.rollback()
            print(f"Error al insertar registros: {e}")
            import traceback
            traceback.print_exc()
            return False, [f"Error al insertar registros: {str(e)}"]
    

    # ===== MÉTODOS DE EXPORTACIÓN =====
    
    @staticmethod
    def export_to_csv(registros):
        """Exporta a CSV con TODOS los campos de em_lista"""
        try:
            output = io.StringIO()
            writer = csv.writer(output)
            
            # Encabezados con TODOS los campos
            headers = [
                'lista_id',
                'proyecto_id',
                'proyecto_descripcion',
                'estado_envio_id',
                'estado_envio_descripcion',
                'fecha_envio',
                'ip_envio',
                'email_envio',
                'correo_destinatario',
                'nombre_destinatario',
                'fecha_apertura',
                'url_formulario',
                'fecha_aceptacion',
                'identificacion',
                'ip',
                'os',
                'browser',
                'respuesta',
                'fecha_anterior',
                'correo_cc'
            ]
            writer.writerow(headers)
            
            # Datos con TODOS los campos
            for lista in registros:
                writer.writerow([
                    lista.lista_id,
                    lista.proyecto_id or '',
                    lista.proyecto.descripcion if lista.proyecto else '',
                    lista.estado_envio_id or '',
                    lista.estado_envio.descripcion if lista.estado_envio else '',
                    lista.fecha_envio.strftime('%Y-%m-%d %H:%M:%S') if lista.fecha_envio else '',
                    lista.ip_envio or '',
                    lista.email_envio or '',
                    lista.correo_destinatario or '',
                    lista.nombre_destinatario or '',
                    lista.fecha_apertura.strftime('%Y-%m-%d %H:%M:%S') if lista.fecha_apertura else '',
                    lista.url_formulario or '',
                    lista.fecha_aceptacion.strftime('%Y-%m-%d %H:%M:%S') if lista.fecha_aceptacion else '',
                    lista.identificacion or '',
                    lista.ip or '',
                    lista.os or '',
                    lista.browser or '',
                    lista.respuesta or '',
                    lista.fecha_anterior.strftime('%Y-%m-%d %H:%M:%S') if lista.fecha_anterior else '',
                    lista.correo_cc or ''
                ])
            
            return output.getvalue()
            
        except Exception as e:
            print(f"Error al exportar CSV: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    @staticmethod
    def export_to_excel(registros):
        """Exporta los registros a formato Excel"""
        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "Listas de Envíos"

            headers = [
                "ID", "Proyecto ID", "Proyecto", "Estado Envío ID", "Estado Envío",
                "Fecha Envío", "IP Envío", "Email Envío", "Correo Destinatario",
                "Nombre Destinatario", "Fecha Apertura", "URL Formulario",
                "Fecha Aceptación", "Identificación", "IP", "Sistema Operativo",
                "Navegador", "Respuesta", "Fecha Anterior", "Correo CC"
            ]
            
            # Estilos para encabezados
            header_fill = PatternFill(start_color='0066CC', end_color='0066CC', fill_type='solid')
            header_font = Font(name='Arial', size=10, bold=True, color='FFFFFF')
            header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
            border = Border(
                left=Side(style='thin', color='000000'),
                right=Side(style='thin', color='000000'),
                top=Side(style='thin', color='000000'),
                bottom=Side(style='thin', color='000000')
            )
            
            # Escribir encabezados
            for col_num, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col_num)
                cell.value = header
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = header_alignment
                cell.border = border
            
            # Anchos de columna
            column_widths = {
                'A': 8, 'B': 12, 'C': 25, 'D': 15, 'E': 20,
                'F': 18, 'G': 15, 'H': 30, 'I': 30, 'J': 25,
                'K': 18, 'L': 30, 'M': 18, 'N': 15, 'O': 15,
                'P': 20, 'Q': 20, 'R': 20, 'S': 18, 'T': 30
            }
            for col, width in column_widths.items():
                ws.column_dimensions[col].width = width
            
            ws.row_dimensions[1].height = 40
            
            # Estilos para datos
            data_alignment = Alignment(horizontal='left', vertical='center', wrap_text=False)
            data_alignment_center = Alignment(horizontal='center', vertical='center')
            
            # Escribir datos
            for idx, lista in enumerate(registros, start=2):
                row_data = [
                    lista.lista_id,
                    lista.proyecto_id if lista.proyecto_id else "",
                    lista.proyecto.descripcion if lista.proyecto else "",
                    lista.estado_envio_id if lista.estado_envio_id else "",
                    lista.estado_envio.descripcion if lista.estado_envio else "",
                    lista.fecha_envio.strftime("%d/%m/%Y %H:%M") if lista.fecha_envio else "",
                    lista.ip_envio if lista.ip_envio else "",
                    lista.email_envio if lista.email_envio else "",
                    lista.correo_destinatario if lista.correo_destinatario else "",
                    lista.nombre_destinatario if lista.nombre_destinatario else "",
                    lista.fecha_apertura.strftime("%d/%m/%Y %H:%M") if lista.fecha_apertura else "",
                    lista.url_formulario if lista.url_formulario else "",
                    lista.fecha_aceptacion.strftime("%d/%m/%Y %H:%M") if lista.fecha_aceptacion else "",
                    lista.identificacion if lista.identificacion else "",
                    lista.ip if lista.ip else "",
                    lista.os if lista.os else "",
                    lista.browser if lista.browser else "",
                    lista.respuesta if lista.respuesta else "",
                    lista.fecha_anterior.strftime("%d/%m/%Y %H:%M") if lista.fecha_anterior else "",
                    lista.correo_cc if lista.correo_cc else "",
                ]
                
                for col_num, value in enumerate(row_data, 1):
                    cell = ws.cell(row=idx, column=col_num)
                    cell.value = value
                    cell.border = border
                    # Centrar algunas columnas específicas
                    if col_num in [1, 2, 4, 6, 11, 13]:
                        cell.alignment = data_alignment_center
                    else:
                        cell.alignment = data_alignment
                    cell.font = Font(name='Arial', size=9)
            
            output = io.BytesIO()
            wb.save(output)
            output.seek(0)
            return output.getvalue()
        except Exception as e:
            print(f"Error al exportar a Excel: {e}")
            import traceback
            traceback.print_exc()
            return None

    @staticmethod
    def export_to_pdf(registros):
        """Exporta los registros a formato PDF con más campos"""
        try:
            output = io.BytesIO()
            doc = SimpleDocTemplate(output, pagesize=landscape(letter))
            elements = []
            
            # Estilos
            styles = getSampleStyleSheet()
            title_style = styles['Heading1']
            
            # Título
            title = Paragraph("Listado Completo de Envíos", title_style)
            elements.append(title)
            elements.append(Spacer(1, 0.2*inch))
            
            # Datos para la tabla - incluir más campos
            data = [['ID', 'Proyecto', 'Estado', 'Fecha Envío', 'Destinatario', 'Email', 'Respuesta', 'IP', 'OS']]
            
            for lista in registros:
                data.append([
                    str(lista.lista_id),
                    lista.proyecto.descripcion[:15] if lista.proyecto else '-',
                    lista.estado_envio.descripcion[:10] if lista.estado_envio else '-',
                    lista.fecha_envio.strftime('%d/%m/%Y') if lista.fecha_envio else '-',
                    lista.correo_destinatario[:20] if lista.correo_destinatario else '-',
                    lista.email_envio[:15] if lista.email_envio else '-',
                    lista.respuesta[:15] if lista.respuesta else '-',
                    lista.ip[:15] if lista.ip else '-',
                    lista.os[:10] if lista.os else '-'
                ])
            
            # Crear tabla
            table = Table(data, colWidths=[40, 80, 60, 60, 100, 80, 80, 70, 60])
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4a6fa5')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 8),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 7),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))
            
            elements.append(table)
            doc.build(elements)
            
            output.seek(0)
            return output.getvalue()
        except Exception as e:
            print(f"Error al exportar a PDF: {e}")
            import traceback
            traceback.print_exc()
            return None

    @staticmethod
    def enviar_correo_simple(lista_id, correo_cc=None):
        """
        Envía correo a un destinatario específico de la lista.
        También actualiza el correo_cc en la base de datos si se proporciona.

        Args:
            lista_id: ID del registro de lista
            correo_cc: Correos CC opcionales (se guardará en BD)

        Returns:
            tuple: (bool éxito, list errores/mensajes, objeto lista actualizado)
        """
        try:
            # Obtener el registro de lista
            lista = Lista.query.get(int(lista_id))
            if not lista:
                return False, ["No se encontró el registro"], None

            # Actualizar correo_cc si se proporcionó
            if correo_cc is not None:
                lista.correo_cc = correo_cc.strip() if correo_cc else None
                db.session.commit()

            # Obtener proyecto y email asociados
            from app.models.Gestion.em_proyecto_model import Proyecto
            from app.models.Gestion.em_email_model import Email

            proyecto = None
            email = None

            if lista.proyecto_id:
                proyecto = Proyecto.query.get(lista.proyecto_id)
                if proyecto:
                    # Buscar el email asociado al proyecto
                    email = Email.query.filter_by(proyecto_id=proyecto.proyecto_id).first()

            if not email:
                return False, ["No se encontró configuración de email para este proyecto"], lista

            # Enviar el correo
            exito, mensaje = enviar_correo_individual(lista, proyecto, email, lista.correo_cc)

            if exito:
                # Actualizar campos de envío en la BD
                lista.fecha_envio = datetime.now()
                lista.email_envio = email.concepto if email else None
                # Aquí podrías capturar la IP si lo necesitas
                # lista.ip_envio = request.remote_addr
                db.session.commit()

                return True, ["Correo enviado exitosamente"], lista
            else:
                return False, [mensaje], lista

        except Exception as e:
            db.session.rollback()
            logger.error(f"Error en enviar_correo_simple: {e}")
            import traceback
            traceback.print_exc()
            return False, [f"Error al enviar correo: {str(e)}"], None

    @staticmethod
    def enviar_correos_masivos_filtrados(filters=None):
        """
        Envía correos masivos a registros filtrados.

        Args:
            filters: Diccionario con filtros (mismo formato que get_filtered_query)

        Returns:
            dict: Resultado del envío con contadores y errores
        """
        try:
            from app.models.Gestion.em_proyecto_model import Proyecto
            from app.models.Gestion.em_email_model import Email

            # Obtener registros filtrados
            query = ListaService.get_filtered_query(filters)
            listas = query.all()

            if not listas:
                return {
                    'exito': False,
                    'mensaje': 'No hay registros para enviar',
                    'exitosos': 0,
                    'fallidos': 0,
                    'total': 0,
                    'errores': []
                }

            # Agrupar por proyecto para optimizar
            listas_por_proyecto = {}
            for lista in listas:
                if lista.proyecto_id:
                    if lista.proyecto_id not in listas_por_proyecto:
                        listas_por_proyecto[lista.proyecto_id] = []
                    listas_por_proyecto[lista.proyecto_id].append(lista)

            exitosos_total = 0
            fallidos_total = 0
            errores_total = []

            # Enviar por proyecto
            for proyecto_id, listas_proyecto in listas_por_proyecto.items():
                proyecto = Proyecto.query.get(proyecto_id)
                email = Email.query.filter_by(proyecto_id=proyecto_id).first()

                if not email:
                    for lista in listas_proyecto:
                        fallidos_total += 1
                        errores_total.append(f"Lista ID {lista.lista_id}: Sin configuración de email")
                    continue
                
                resultado = enviar_correos_masivos(listas_proyecto, proyecto, email)
                exitosos_total += resultado['exitosos']
                fallidos_total += resultado['fallidos']
                errores_total.extend(resultado['errores'])

                # Actualizar registros exitosos en BD
                for lista in listas_proyecto:
                    try:
                        lista.fecha_envio = datetime.now()
                        lista.email_envio = email.concepto
                        db.session.commit()
                    except Exception as e:
                        logger.error(f"Error actualizando lista {lista.lista_id}: {e}")

            return {
                'exito': True,
                'mensaje': f'Envío completado: {exitosos_total} exitosos, {fallidos_total} fallidos',
                'exitosos': exitosos_total,
                'fallidos': fallidos_total,
                'total': len(listas),
                'errores': errores_total[:10]  # Limitar errores mostrados
            }

        except Exception as e:
            logger.error(f"Error en enviar_correos_masivos_filtrados: {e}")
            import traceback
            traceback.print_exc()
            return {
                'exito': False,
                'mensaje': f'Error en envío masivo: {str(e)}',
                'exitosos': 0,
                'fallidos': 0,
                'total': 0,
                'errores': [str(e)]
            }