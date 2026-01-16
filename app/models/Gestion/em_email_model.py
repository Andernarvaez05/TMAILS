from app import db

class Email(db.Model):
    __tablename__ = 'em_email'
    __table_args__ = {'extend_existing': True}

    id_emails = db.Column(db.Integer, primary_key=True, nullable=False)
    proyecto_id = db.Column(db.Integer, db.ForeignKey('em_proyecto.proyecto_id'))
    concepto = db.Column(db.String(80))
    cuerpo = db.Column(db.String(4000))

    # Relación con Proyecto
    proyecto = db.relationship('Proyecto', backref='emails', lazy=True)

    def to_dict(self):
        return {
            'id_emails': self.id_emails,
            'proyecto_id': self.proyecto_id,
            'proyecto_descripcion': self.proyecto.descripcion if self.proyecto else None,
            'concepto': self.concepto,
            'cuerpo': self.cuerpo
        }

    def __repr__(self):
        return f"<Email id_emails={self.id_emails}, concepto={self.concepto}>"