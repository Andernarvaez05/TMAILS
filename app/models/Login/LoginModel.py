from app import db

class Niveles(db.Model):
    __tablename__ = 'em_niveles'
    __table_args__ = {'extend_existing': True}

    nivel_id = db.Column(db.Integer, primary_key=True, nullable=False)
    nivel_nombre = db.Column(db.String(250))

    def to_dict(self):
        return {
            'nivel_id': self.nivel_id,
            'nivel_nombre': self.nivel_nombre
        }

    def __repr__(self):
        return f"<Nivel nivel_id={self.nivel_id}>"


class Permisos(db.Model):
    __tablename__ = 'em_permisos'
    __table_args__ = {'extend_existing': True}

    nombre_tabla = db.Column(db.String(255), primary_key=True, nullable=False)
    nivel_id = db.Column(db.Integer, db.ForeignKey('em_niveles.nivel_id'), primary_key=True, nullable=False)
    permisos = db.Column(db.Integer)

    nivel = db.relationship('Niveles', backref='permisos', lazy=True)

    def to_dict(self):
        return {
            'nombre_tabla': self.nombre_tabla,
            'nivel_id': self.nivel_id,
            'nivel_nombre': self.nivel.nivel_nombre if self.nivel else None,
            'permisos': self.permisos
        }

    def __repr__(self):
        return f"<EmPermisos nombre_tabla={self.nombre_tabla}, nivel_id={self.nivel_id}, permisos={self.permisos}>"
