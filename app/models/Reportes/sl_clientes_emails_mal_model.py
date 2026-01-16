from app import db

class ClienteEmailMal(db.Model):
    __tablename__ = 'sl_clientes_emails_mal'
    __table_args__ = {'extend_existing': True, 'info': {'is_view': True}} 

    identificacion = db.Column(db.String(20), primary_key=True) 
    nombre = db.Column(db.String(200))
    apellido = db.Column(db.String(150))
    telefono = db.Column(db.String(15))
    correo1 = db.Column(db.String(100))
    correo2 = db.Column(db.String(100))
    direccion = db.Column(db.String(1000))
    ciudad = db.Column(db.String(50))
    fecha_formulario = db.Column(db.DateTime)
    fecha_actualizacion = db.Column(db.DateTime)
    tipo_cliente = db.Column(db.String(2)) 
    proyecto_id = db.Column(db.String)  

    def to_dict(self):
        def format_date(date):
            return date.isoformat() if date else None
            
        return {
            'identificacion': self.identificacion,
            'nombre': self.nombre,
            'apellido': self.apellido,
            'telefono': self.telefono,
            'correo1': self.correo1,
            'correo2': self.correo2,
            'direccion': self.direccion,
            'ciudad': self.ciudad,
            'fecha_formulario': format_date(self.fecha_formulario),
            'fecha_actualizacion': format_date(self.fecha_actualizacion),
            'tipo_cliente': self.tipo_cliente,
            'proyecto_id': self.proyecto_id
        }

    def __repr__(self):
        return f"<ClienteEmailMal identificacion={self.identificacion}, nombre={self.nombre} {self.apellido}>"