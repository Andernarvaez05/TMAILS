from app import db

class Estado(db.Model):
    __tablename__ = 'em_estado'
    __table_args__ = {'extend_existing': True}

    estado_id = db.Column(db.Integer, primary_key=True, nullable=False)
    descripcion = db.Column(db.String(250))

    def to_dict(self):
        return {
            'estado_id': self.estado_id,
            'descripcion': self.descripcion
        }

    def __repr__(self):
        return f"<Estado estado_id={self.estado_id}, descripcion={self.descripcion}>"