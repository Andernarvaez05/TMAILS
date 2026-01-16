from app import db
from app.models.Reportes.sl_clientes_emails_mal_model import ClienteEmailMal
from services.Pagination.base_pagination_service import BasePaginationService
from sqlalchemy import or_, cast, String, asc, desc
import io
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

class ClienteEmailMalService(BasePaginationService):

    @classmethod
    def get_model_class(cls):
        return ClienteEmailMal

    @classmethod
    def get_search_fields(cls):
        return [
            ClienteEmailMal.identificacion,
            ClienteEmailMal.nombre,
            ClienteEmailMal.apellido,
            ClienteEmailMal.telefono,
            ClienteEmailMal.correo1,
            ClienteEmailMal.correo2,
            ClienteEmailMal.direccion,
            ClienteEmailMal.ciudad,
            ClienteEmailMal.tipo_cliente,
            ClienteEmailMal.proyecto_id
        ]

    @classmethod
    def get_default_order(cls):
        return ClienteEmailMal.identificacion.asc()
    
    @classmethod
    def get_paginated(cls, page=1, per_page=10, search_query=None, order_by='identificacion', order_dir='asc'):
        """Obtiene registros paginados con búsqueda y ordenamiento"""
        try:
            query = cls.get_model_class().query
            
            if search_query:
                search_fields = cls.get_search_fields()
                # Usar ilike directamente sin CAST
                conditions = [field.ilike(f"%{search_query}%") for field in search_fields]
                query = query.filter(or_(*conditions))
            
            order_column = getattr(cls.get_model_class(), order_by, None)
            if order_column is not None:
                if order_dir.lower() == 'desc':
                    query = query.order_by(desc(order_column))
                else:
                    query = query.order_by(asc(order_column))
            else:
                query = query.order_by(cls.get_default_order())
            
            pagination = query.paginate(page=page, per_page=per_page, error_out=False)
            return pagination
        except Exception as e:
            print(f"Error en paginación: {e}")
            import traceback
            traceback.print_exc()
            return None    

    @staticmethod
    def get_all(order_by='identificacion', order_dir='asc'):
        """Obtiene todos los registros con ordenamiento"""
        try:
            query = ClienteEmailMal.query
            order_column = getattr(ClienteEmailMal, order_by, None)
            if order_column is not None:
                if order_dir.lower() == 'desc':
                    query = query.order_by(desc(order_column))
                else:
                    query = query.order_by(asc(order_column))
            else:
                query = query.order_by(ClienteEmailMal.identificacion.asc())
            return query.all()
        except Exception as e:
            print(f"Error al obtener todos los registros: {e}")
            return []

    @staticmethod
    def export_to_excel(registros):
        """Exporta los registros a formato Excel"""
        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "Clientes Emails Mal"

            headers = ["Identificación", "Nombre", "Apellido", "Teléfono", "Correo 1", "Correo 2", "Dirección", "Ciudad", "Fecha Formulario", "Fecha Actualización", "Tipo Cliente", "Proyecto ID"]
            
            header_fill = PatternFill(start_color='FFA500', end_color='FFA500', fill_type='solid')
            header_font = Font(name='Arial', size=10, bold=True, color='000000')
            header_alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
            border = Border(left=Side(style='thin', color='000000'), right=Side(style='thin', color='000000'), top=Side(style='thin', color='000000'), bottom=Side(style='thin', color='000000'))
            
            for col_num, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col_num)
                cell.value = header
                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = header_alignment
                cell.border = border
            
            column_widths = {'A': 18, 'B': 35, 'C': 35, 'D': 15, 'E': 40, 'F': 40, 'G': 50, 'H': 20, 'I': 20, 'J': 20, 'K': 15, 'L': 20}
            for col, width in column_widths.items():
                ws.column_dimensions[col].width = width
            
            ws.row_dimensions[1].height = 40
            
            data_alignment = Alignment(horizontal='left', vertical='center', wrap_text=False)
            data_alignment_center = Alignment(horizontal='center', vertical='center')
            
            for idx, r in enumerate(registros, start=2):
                row_data = [
                    r.identificacion if r.identificacion else "",
                    r.nombre if r.nombre else "",
                    r.apellido if r.apellido else "",
                    r.telefono if r.telefono else "",
                    r.correo1 if r.correo1 else "",
                    r.correo2 if r.correo2 else "",
                    r.direccion if r.direccion else "",
                    r.ciudad if r.ciudad else "",
                    r.fecha_formulario.strftime("%d/%m/%Y %H:%M") if r.fecha_formulario else "",
                    r.fecha_actualizacion.strftime("%d/%m/%Y %H:%M") if r.fecha_actualizacion else "",
                    r.tipo_cliente if r.tipo_cliente else "",
                    r.proyecto_id if r.proyecto_id else "",
                ]
                
                for col_num, value in enumerate(row_data, 1):
                    cell = ws.cell(row=idx, column=col_num)
                    cell.value = value
                    cell.border = border
                    if col_num in [1, 4, 9, 10, 11]:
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
    def export_to_csv(registros):
        """Exporta a CSV"""
        try:
            output = io.StringIO()
            writer = csv.writer(output)
            headers = ["IDENTIFICACION", "NOMBRE", "APELLIDO", "TELEFONO", "CORREO1", "CORREO2", "DIRECCION", "CIUDAD", "FECHA_FORMULARIO", "FECHA_ACTUALIZACION", "TIPO_CLIENTE", "PROYECTO_ID"]
            writer.writerow(headers)
            
            for r in registros:
                writer.writerow([
                    r.identificacion, r.nombre, r.apellido, r.telefono, r.correo1, r.correo2, r.direccion, r.ciudad,
                    r.fecha_formulario.strftime("%d/%m/%Y %H:%M") if r.fecha_formulario else "",
                    r.fecha_actualizacion.strftime("%d/%m/%Y %H:%M") if r.fecha_actualizacion else "",
                    r.tipo_cliente, r.proyecto_id
                ])
            return output.getvalue()
        except Exception as e:
            print(f"Error al exportar a CSV: {e}")
            return None