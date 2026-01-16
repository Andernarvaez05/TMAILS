# em_proyecto_model.py (actualizado)
from app import db

class Proyecto(db.Model):
    __tablename__ = 'em_proyecto'
    __table_args__ = {'extend_existing': True}

    proyecto_id = db.Column(db.Integer, primary_key=True, nullable=False)
    estado_id = db.Column(db.Integer, db.ForeignKey('em_estado.estado_id'), nullable=False)
    nivel_id = db.Column(db.Integer, db.ForeignKey('em_niveles.nivel_id'), nullable=False)
    fecha_inicio = db.Column(db.DateTime)
    fecha_fin = db.Column(db.DateTime)
    descripcion = db.Column(db.String(255))
    url = db.Column(db.String(250))

    estado = db.relationship('Estado', backref='proyectos', lazy=True)
    nivel = db.relationship('Niveles', backref='proyectos', lazy=True)

    def to_dict(self):
        return {
            'proyecto_id': self.proyecto_id,
            'estado_id': self.estado_id,
            'estado_descripcion': self.estado.descripcion if self.estado else None,
            'nivel_id': self.nivel_id,
            'nivel_nombre': self.nivel.nivel_nombre if self.nivel else None,
            'fecha_inicio': self.fecha_inicio.strftime('%Y-%m-%d') if self.fecha_inicio else None,
            'fecha_fin': self.fecha_fin.strftime('%Y-%m-%d') if self.fecha_fin else None,
            'descripcion': self.descripcion,
            'url': self.url
        }

    def __repr__(self):
        return f"<Proyecto proyecto_id={self.proyecto_id}, descripcion={self.descripcion}>"