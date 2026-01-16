from flask import Flask, render_template, request, redirect, url_for, session, g
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, verify_jwt_in_request, get_jwt_identity
from datetime import timedelta

db = SQLAlchemy()

def create_app():

    app = Flask(__name__)
    app.config.from_object('app.config.Config')
    
    #Configuracion JWT
    app.secret_key = r'casdasdas'
    app.config['JWT_SECRET_KEY'] = (
        'sT9#HzMqR8f@E!2yWsB7^uG$Zk4CpXvD'  # Cambiar en producción
    )
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)
    app.config['JWT_REFRESH_TOKEN_EXPIRES'] = timedelta(days=30)
    app.config['JWT_TOKEN_LOCATION'] = ['cookies']
    app.config['JWT_ACCESS_COOKIE_NAME'] = 'access_token'
    app.config['JWT_REFRESH_COOKIE_NAME'] = 'refresh_token'
    app.config['JWT_COOKIE_SECURE'] = False  # True en producción con HTTPS
    app.config['JWT_COOKIE_CSRF_PROTECT'] = False  # True en producción
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    app.config['REMEMBER_COOKIE_HTTPONLY'] = True  
    
    # Inicializar JWT
    jwt = JWTManager(app)
    
    db.init_app(app)
    
    #Login
    from app.models.Administracion.em_usuario_model import Usuario
    
    # ================ CONFIGURACIÓN JWT CALLBACKS ================
    @jwt.user_identity_loader
    def user_identity_lookup(user):
        return user

    @jwt.user_lookup_loader
    def user_lookup_callback(_jwt_header, jwt_data):
        identity = jwt_data["sub"]
        return Usuario.query.filter_by(usuario_id=identity).one_or_none()
    
    # ================ MIDDLEWARE DE AUTENTICACIÓN ================
    @app.before_request
    def load_logged_in_user():
        """Cargar el usuario antes de cada request"""
        try:
            # Verificar si hay un JWT válido en las cookies
            verify_jwt_in_request(optional=True, locations=["cookies"])

            # Si hay un JWT válido, cargar el usuario
            user_id = get_jwt_identity()
            if user_id:
                g.current_user = Usuario.query.filter_by(
                    usuario_id=int(user_id)
                ).first()
                if g.current_user:
                    g.current_user_level = g.current_user.nivel_id
                else:
                    g.current_user = None
                    g.current_user_level = None
            else:
                g.current_user = None
                g.current_user_level = None
        except:
            g.current_user = None
            g.current_user_level = None
            
    #### AUTENTICACION ####
    from app.controllers.Login.AuthController import auth_bp
    app.register_blueprint(auth_bp)

    from app.controllers.AdministracionControllers.UsuarioController import usuario_bp
    app.register_blueprint(usuario_bp)

    from app.controllers.AdministracionControllers.EstadoController import estado_bp
    app.register_blueprint(estado_bp)
    
    from app.controllers.AdministracionControllers.EstadoEnvioController import estado_envio_bp
    app.register_blueprint(estado_envio_bp)
    
    from app.controllers.GestionControllers.ProyectoController import proyecto_bp
    app.register_blueprint(proyecto_bp)
    
    from app.controllers.GestionControllers.EmailController import email_bp
    
    app.register_blueprint(email_bp)

# En tu archivo principal o __init__.py
    from app.controllers.GestionControllers.ListaController import lista_bp

    app.register_blueprint(lista_bp)
    
    from app.controllers.ReporteControllers.ClienteEmailMalController import cliente_email_mal_bp
    app.register_blueprint(cliente_email_mal_bp)

    from app.controllers.GestionControllers.SeleccionarRegistrosController import seleccionar_registros_bp
    app.register_blueprint(seleccionar_registros_bp)
    
    # Registrar middleware de auditoría
    @app.before_request
    def before_request_audit():
        from app.middleware.auth_middleware import audit_middleware
        audit_middleware()
    
    @app.route('/')
    def index():
        return redirect(url_for('auth.login_page'))
    
    @app.route('/principal')
    def principal():
        """Dashboard principal - ahora protegido con JWT"""
        if not g.current_user:
            return redirect(url_for('auth.login_page'))
        return render_template('dashboard.html', usuario=g.current_user.username)
    
    return app