from app import db

class Usuario(db.Model):
    __tablename__ = 'em_usuario'
    __table_args__ = {'extend_existing': True}

    usuario_id = db.Column(db.Integer, primary_key=True, nullable=False)
    nivel_id = db.Column(db.Integer, db.ForeignKey('em_niveles.nivel_id', name='fk_usuario_nivel'))
    email = db.Column(db.String(80))
    nombres = db.Column(db.String(180))
    apellidos = db.Column(db.String(180))
    telefono = db.Column(db.String(80))
    username = db.Column(db.String(80))
    password = db.Column(db.String(80))

    nivel = db.relationship('Niveles', backref='usuarios', lazy='select')

    def to_dict(self):
        return {
            'usuario_id': self.usuario_id,
            'nivel_id': self.nivel_id,
            'email': self.email,
            'nombres': self.nombres,
            'apellidos': self.apellidos,
            'telefono': self.telefono,
            'username': self.username,
            'password': self.password,
            # Añadir manejo de caso cuando nivel es None
            'nivel_nombre': self.nivel.nivel_nombre if self.nivel else None
        }

    def __repr__(self):
        return f"<Usuario usuario_id={self.usuario_id}, username={self.username}>"