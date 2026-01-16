from app import db

class EstadoEnvio(db.Model):
    __tablename__ = 'em_estado_envio'
    __table_args__ = {'extend_existing': True}

    estado_envio_id = db.Column(db.Integer, primary_key=True, nullable=False)
    descripcion = db.Column(db.String(250))

    def to_dict(self):
        return {
            'estado_envio_id': self.estado_envio_id,
            'descripcion': self.descripcion
        }

    def __repr__(self):
        return f"<EstadoEnvio estado_envio_id={self.estado_envio_id}, descripcion={self.descripcion}>"