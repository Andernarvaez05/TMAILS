from app import db
from datetime import datetime

class Lista(db.Model):
    __tablename__ = 'em_lista'
    __table_args__ = {'extend_existing': True}

    lista_id = db.Column(db.Integer, primary_key=True, nullable=False)
    proyecto_id = db.Column(db.Integer, db.ForeignKey('em_proyecto.proyecto_id'))
    estado_envio_id = db.Column(db.Integer, db.ForeignKey('em_estado_envio.estado_envio_id'))
    fecha_envio = db.Column(db.DateTime)
    ip_envio = db.Column(db.String(20))
    email_envio = db.Column(db.String(200))
    correo_destinatario = db.Column(db.String(200))
    nombre_destinatario = db.Column(db.String(200))
    fecha_apertura = db.Column(db.DateTime)
    url_formulario = db.Column(db.String(200))
    fecha_aceptacion = db.Column(db.DateTime)
    identificacion = db.Column(db.String(13))
    ip = db.Column(db.String(30))
    os = db.Column(db.String(130))
    browser = db.Column(db.String(130))
    respuesta = db.Column(db.String(230))
    fecha_anterior = db.Column(db.DateTime)
    correo_cc = db.Column(db.String(200))

    # Relaciones
    proyecto = db.relationship('Proyecto', backref='listas', lazy=True)
    estado_envio = db.relationship('EstadoEnvio', backref='listas', lazy=True)

    def to_dict(self):
        return {
            'lista_id': self.lista_id,
            'proyecto_id': self.proyecto_id,
            'proyecto_descripcion': self.proyecto.descripcion if self.proyecto else None,
            'estado_envio_id': self.estado_envio_id,
            'estado_envio_descripcion': self.estado_envio.descripcion if self.estado_envio else None,
            'fecha_envio': self.fecha_envio.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_envio else None,
            'ip_envio': self.ip_envio,
            'email_envio': self.email_envio,
            'correo_destinatario': self.correo_destinatario,
            'nombre_destinatario': self.nombre_destinatario,
            'fecha_apertura': self.fecha_apertura.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_apertura else None,
            'url_formulario': self.url_formulario,
            'fecha_aceptacion': self.fecha_aceptacion.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_aceptacion else None,
            'identificacion': self.identificacion,
            'ip': self.ip,
            'os': self.os,
            'browser': self.browser,
            'respuesta': self.respuesta,
            'fecha_anterior': self.fecha_anterior.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_anterior else None,
            'correo_cc': self.correo_cc
        }

    def to_export_dict(self):
        """Diccionario optimizado para exportación"""
        return {
            'ID': self.lista_id,
            'Proyecto ID': self.proyecto_id,
            'Proyecto': self.proyecto.descripcion if self.proyecto else '',
            'Estado Envío': self.estado_envio.descripcion if self.estado_envio else '',
            'Fecha Envío': self.fecha_envio.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_envio else '',
            'IP Envío': self.ip_envio or '',
            'Email Envío': self.email_envio or '',
            'Destinatario': self.correo_destinatario or '',
            'Nombre Destinatario': self.nombre_destinatario or '',
            'Fecha Apertura': self.fecha_apertura.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_apertura else '',
            'URL Formulario': self.url_formulario or '',
            'Fecha Aceptación': self.fecha_aceptacion.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_aceptacion else '',
            'Identificación': self.identificacion or '',
            'IP': self.ip or '',
            'Sistema Operativo': self.os or '',
            'Navegador': self.browser or '',
            'Respuesta': self.respuesta or '',
            'Fecha Anterior': self.fecha_anterior.strftime('%Y-%m-%d %H:%M:%S') if self.fecha_anterior else '',
            'CC': self.correo_cc or ''
        }

    def __repr__(self):
        return f"<Lista lista_id={self.lista_id}, correo_destinatario={self.correo_destinatario}>"