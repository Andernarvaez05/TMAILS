"""
Módulo para envío de correos electrónicos del sistema de Gestión de Emails.
Basado en el módulo de SISPREV pero adaptado para envíos masivos.
"""
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from datetime import datetime
import logging
import os

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class ConfiguracionCorreo:
    """Configuración SMTP - AJUSTA ESTOS VALORES SEGÚN TU PROVEEDOR"""
    SMTP_HOST = 'smtp.gmail.com'  # Del código PHP
    SMTP_PORT = 587  # Del código PHP
    SMTP_USERNAME = 'eat.gualinga@yavirac.edu.ec'  # Del código PHP
    SMTP_PASSWORD = 'sccj ecrw ebql yzrr'  # Del código PHP
    SMTP_USE_TLS = True
    
    FROM_EMAIL = 'eat.gualinga@yavirac.edu.ec'
    FROM_NAME = 'Sistema de Emails - TECSERVIN'
    REPLY_TO = 'eat.gualinga@yavirac.edu.ec'

def crear_conexion_smtp():
    """Crea conexión SMTP configurada"""
    try:
        servidor = smtplib.SMTP(ConfiguracionCorreo.SMTP_HOST, ConfiguracionCorreo.SMTP_PORT)
        
        if ConfiguracionCorreo.SMTP_USE_TLS:
            servidor.starttls()
        
        servidor.login(ConfiguracionCorreo.SMTP_USERNAME, ConfiguracionCorreo.SMTP_PASSWORD)
        logger.info(f"Conexión SMTP establecida con {ConfiguracionCorreo.SMTP_HOST}")
        return servidor
        
    except smtplib.SMTPException as e:
        logger.error(f"Error al conectar con SMTP: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"Error inesperado al crear conexión SMTP: {str(e)}")
        raise

def enviar_correo_individual(lista_obj, proyecto_obj, email_obj, correo_cc=None):
    """
    Envía correo individual a un destinatario de la lista.
    
    Args:
        lista_obj: Objeto Lista con datos del destinatario
        proyecto_obj: Objeto Proyecto con configuración
        email_obj: Objeto Email con contenido del mensaje
        correo_cc: String con correos CC separados por coma o punto y coma
    
    Returns:
        tuple: (bool éxito, string mensaje)
    """
    try:
        # Procesar destinatarios principales
        destinatarios_principales = []
        if lista_obj.correo_destinatario:
            # Separar por ; como en PHP
            if ';' in lista_obj.correo_destinatario:
                destinatarios_principales = [email.strip() for email in lista_obj.correo_destinatario.split(';') if email.strip()]
            else:
                destinatarios_principales = [lista_obj.correo_destinatario.strip()]
        
        if not destinatarios_principales:
            return False, "No hay destinatario principal"
        
        # Procesar correos CC
        destinatarios_cc = []
        if correo_cc:
            if ';' in correo_cc:
                destinatarios_cc = [email.strip() for email in correo_cc.split(';') if email.strip()]
            elif ',' in correo_cc:
                destinatarios_cc = [email.strip() for email in correo_cc.split(',') if email.strip()]
            else:
                destinatarios_cc = [correo_cc.strip()]
        
        # Crear mensaje
        mensaje = MIMEMultipart('alternative')
        mensaje['From'] = f"{ConfiguracionCorreo.FROM_NAME} <{ConfiguracionCorreo.FROM_EMAIL}>"
        mensaje['To'] = ', '.join(destinatarios_principales)
        if destinatarios_cc:
            mensaje['Cc'] = ', '.join(destinatarios_cc)
        mensaje['Reply-To'] = ConfiguracionCorreo.REPLY_TO
        mensaje['Subject'] = email_obj.concepto or '¡Descubre las últimas novedades!'
        
        # Personalizar el cuerpo del mensaje
        cuerpo_html = email_obj.cuerpo or ''
        
        # Reemplazar placeholders como en PHP
        if lista_obj.nombre_destinatario:
            cuerpo_html = cuerpo_html.replace("(agregar nombre de proveedor)", lista_obj.nombre_destinatario)
            cuerpo_html = cuerpo_html.replace("(agregar nombre de agente)", lista_obj.nombre_destinatario)
        
        # Personalizar URL si existe
        if proyecto_obj and proyecto_obj.url and lista_obj.nombre_destinatario:
            url_personalizada = f"{proyecto_obj.url}&email='{lista_obj.nombre_destinatario}'&"
            cuerpo_html = cuerpo_html.replace("--url--", url_personalizada)
            cuerpo_html = cuerpo_html.replace("<q>", "'")
        
        # Crear versión texto plano
        cuerpo_texto = cuerpo_html.replace('<br>', '\n').replace('<BR>', '\n')
        
        # Agregar partes del mensaje
        parte_texto = MIMEText(cuerpo_texto, 'plain', 'utf-8')
        parte_html = MIMEText(cuerpo_html, 'html', 'utf-8')
        
        mensaje.attach(parte_texto)
        mensaje.attach(parte_html)
        
        # TODO: Aquí podrías agregar imágenes incrustadas como en PHP
        # usando MIMEImage y AddEmbeddedImage
        
        # Enviar
        todos_destinatarios = destinatarios_principales + destinatarios_cc
        with crear_conexion_smtp() as servidor:
            servidor.send_message(mensaje)
        
        logger.info(f"Correo enviado exitosamente a: {', '.join(todos_destinatarios)}")
        logger.info(f"Asunto: {mensaje['Subject']}")
        return True, "Correo enviado exitosamente"
        
    except Exception as e:
        logger.error(f"Error al enviar correo: {str(e)}")
        return False, f"Error al enviar correo: {str(e)}"

def enviar_correos_masivos(listas, proyecto_obj, email_obj):
    """
    Envía correos a múltiples destinatarios.
    
    Args:
        listas: Lista de objetos Lista
        proyecto_obj: Objeto Proyecto
        email_obj: Objeto Email con contenido
    
    Returns:
        dict: {'exitosos': int, 'fallidos': int, 'errores': list}
    """
    exitosos = 0
    fallidos = 0
    errores = []
    
    for lista in listas:
        try:
            exito, mensaje = enviar_correo_individual(lista, proyecto_obj, email_obj, lista.correo_cc)
            if exito:
                exitosos += 1
            else:
                fallidos += 1
                errores.append(f"Lista ID {lista.lista_id}: {mensaje}")
        except Exception as e:
            fallidos += 1
            errores.append(f"Lista ID {lista.lista_id}: {str(e)}")
    
    return {
        'exitosos': exitosos,
        'fallidos': fallidos,
        'errores': errores
    }