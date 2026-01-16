// static/js/em_emails.js

// Función para mejorar el modal de detalle de emails
function mejorarModalEmail(modal) {
    // Agregar estilos CSS dinámicamente
    const style = document.createElement('style');
    style.textContent = `
        .modal-detalle-email .modal-dialog {
            max-width: 800px;
        }
        .modal-detalle-email .modal-content {
            border-radius: 15px;
            border: none;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }
        .modal-detalle-email .modal-header {
            background: #0d6efd;
            color: white;
            border-bottom: none;
            padding: 1.5rem 2rem;
        }
        .modal-detalle-email .modal-header .modal-title {
            font-weight: 700;
            font-size: 1.5rem;
        }
        .modal-detalle-email .modal-header .btn-close {
            filter: brightness(0) invert(1);
            opacity: 0.8;
        }
        .modal-detalle-email .modal-body {
            padding: 2rem;
            background: #f8f9fa;
        }
        .modal-detalle-email .email-header {
            display: flex;
            align-items: center;
            margin-bottom: 1.5rem;
            padding: 1.5rem;
            background: white;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        .modal-detalle-email .email-icon {
            width: 70px;
            height: 70px;
            background: #0d6efd;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 1.5rem;
            color: white;
            font-size: 2rem;
            flex-shrink: 0;
        }
        .modal-detalle-email .email-info {
            flex: 1;
        }
        .modal-detalle-email .email-info h5 {
            margin: 0 0 0.5rem 0;
            font-weight: 700;
            color: #212529;
            font-size: 1.25rem;
        }
        .modal-detalle-email .email-info .email-meta {
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
        }
        .modal-detalle-email .email-info .email-meta-item {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            font-size: 0.875rem;
            color: #6c757d;
        }
        .modal-detalle-email .email-info .email-meta-item i {
            color: #0d6efd;
        }
        .modal-detalle-email .info-card {
            background: white;
            border-radius: 12px;
            padding: 1.5rem;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            border: 1px solid #e9ecef;
        }
        .modal-detalle-email .info-card-header {
            display: flex;
            align-items: center;
            margin-bottom: 1rem;
            padding-bottom: 0.75rem;
            border-bottom: 2px solid #f0f0f0;
        }
        .modal-detalle-email .info-card-header i {
            font-size: 1.5rem;
            margin-right: 0.75rem;
            color: #0d6efd;
        }
        .modal-detalle-email .info-card-header h6 {
            margin: 0;
            font-weight: 600;
            color: #495057;
            font-size: 1rem;
        }
        .modal-detalle-email .email-body-preview {
            background: white;
            border: 2px solid #e9ecef;
            border-radius: 8px;
            padding: 1.5rem;
            max-height: 400px;
            overflow-y: auto;
            line-height: 1.6;
            box-shadow: inset 0 2px 4px rgba(0,0,0,0.05);
        }
        .modal-detalle-email .email-body-preview::-webkit-scrollbar {
            width: 8px;
        }
        .modal-detalle-email .email-body-preview::-webkit-scrollbar-track {
            background: #f1f1f1;
            border-radius: 4px;
        }
        .modal-detalle-email .email-body-preview::-webkit-scrollbar-thumb {
            background: #0d6efd;
            border-radius: 4px;
        }
        .modal-detalle-email .email-body-preview::-webkit-scrollbar-thumb:hover {
            background: #0b5ed7;
        }
        .modal-detalle-email .badge-custom {
            background: #0d6efd;
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            font-weight: 600;
            font-size: 0.875rem;
        }
        .modal-detalle-email .proyecto-badge {
            background: #0d6efd;
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            font-weight: 600;
            font-size: 0.875rem;
        }
        .modal-detalle-email .modal-footer {
            background: white;
            border-top: 1px solid #e9ecef;
            padding: 1rem 2rem;
        }
        .modal-detalle-email .modal-footer .btn {
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            font-weight: 500;
        }
        .modal-detalle-email .action-buttons {
            display: flex;
            gap: 0.75rem;
            margin-top: 1.5rem;
        }
        .modal-detalle-email .action-buttons .btn {
            flex: 1;
            padding: 0.75rem 1rem;
            border-radius: 8px;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        .modal-detalle-email .action-buttons .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .modal-detalle-email .empty-content {
            text-align: center;
            padding: 2rem;
            color: #6c757d;
        }
        .modal-detalle-email .empty-content i {
            font-size: 3rem;
            margin-bottom: 1rem;
            opacity: 0.5;
        }
    `;
    document.head.appendChild(style);

    // Agregar clase al modal
    modal.classList.add('modal-detalle-email');
}

// Función para actualizar el contenido del modal de detalle
function actualizarModalEmail(emailId, concepto, proyecto, cuerpo) {
    // Actualizar encabezado del email
    const modalBody = document.querySelector('#modalDetalleEmail .modal-body');
    
    if (!modalBody) return;

    // Crear estructura mejorada del modal
    modalBody.innerHTML = `
        <!-- Encabezado del Email -->
        <div class="email-header">
            <div class="email-icon">
                <i class="bi bi-envelope-fill"></i>
            </div>
            <div class="email-info">
                <h5 id="email-concepto-title">${concepto || 'Sin concepto'}</h5>
                <div class="email-meta">
                    <div class="email-meta-item">
                        <i class="bi bi-hash"></i>
                        <span>ID: <strong>${emailId || 'N/A'}</strong></span>
                    </div>
                    <div class="email-meta-item">
                        <i class="bi bi-briefcase"></i>
                        <span id="email-proyecto-badge"></span>
                    </div>
                </div>
            </div>
        </div>

        <!-- Contenido del Email -->
        <div class="info-card">
            <div class="info-card-header">
                <i class="bi bi-file-text"></i>
                <h6>Contenido del Email</h6>
            </div>
            <div class="email-body-preview" id="email-cuerpo-preview">
                ${cuerpo || '<div class="empty-content"><i class="bi bi-inbox"></i><p>Sin contenido disponible</p></div>'}
            </div>
        </div>

        <!-- Botones de acción -->
        <div class="action-buttons">
            <a href="/Tmailscopiau/email/editar/${emailId}" class="btn btn-primary">
                <i class="bi bi-pencil-square me-2"></i>Editar Email
            </a>
            <button type="button" class="btn btn-success" onclick="copiarContenido()">
                <i class="bi bi-clipboard me-2"></i>Copiar Contenido
            </button>
        </div>
    `;

    // Actualizar badge del proyecto
    const proyectoBadge = document.getElementById('email-proyecto-badge');
    if (proyectoBadge) {
        if (proyecto && proyecto !== 'Sin proyecto') {
            proyectoBadge.innerHTML = `<span class="proyecto-badge">${proyecto}</span>`;
        } else {
            proyectoBadge.innerHTML = '<span class="text-muted fst-italic">Sin proyecto</span>';
        }
    }
}

// Función para copiar el contenido del email
function copiarContenido() {
    const contenido = document.getElementById('email-cuerpo-preview');
    if (!contenido) return;

    // Crear un elemento temporal para copiar el HTML
    const tempElement = document.createElement('textarea');
    tempElement.value = contenido.innerHTML;
    document.body.appendChild(tempElement);
    tempElement.select();
    
    try {
        document.execCommand('copy');
        
        // Mostrar feedback visual
        const button = event.target.closest('button');
        const originalHTML = button.innerHTML;
        button.innerHTML = '<i class="bi bi-check2 me-2"></i>¡Copiado!';
        button.classList.remove('btn-success');
        button.classList.add('btn-success', 'opacity-75');
        
        setTimeout(() => {
            button.innerHTML = originalHTML;
            button.classList.remove('opacity-75');
        }, 2000);
    } catch (err) {
        console.error('Error al copiar:', err);
    } finally {
        document.body.removeChild(tempElement);
    }
}

// Inicialización cuando el DOM está listo
document.addEventListener('DOMContentLoaded', function () {
    // Mejorar el modal de detalle si existe
    const modalElement = document.getElementById('modalDetalleEmail');
    if (modalElement) {
        mejorarModalEmail(modalElement);
    }

    // Inicializar tooltips de Bootstrap
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Auto-ocultar alertas después de 5 segundos con animación
    const alerts = document.querySelectorAll('.alert:not(.alert-warning)');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.transition = 'opacity 0.5s ease';
            alert.style.opacity = '0';
            setTimeout(() => {
                const bsAlert = new bootstrap.Alert(alert);
                bsAlert.close();
            }, 500);
        }, 5000);
    });

    // Funcionalidad para mostrar detalles al hacer clic en la fila
    const filas = document.querySelectorAll('.fila-email');

    filas.forEach(fila => {
        // Agregar efecto hover
        fila.style.transition = 'all 0.2s ease';
        
        fila.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.01)';
            this.style.boxShadow = '0 4px 8px rgba(0,0,0,0.1)';
        });
        
        fila.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
            this.style.boxShadow = 'none';
        });

        fila.addEventListener('click', function (e) {
            // Si haces clic en un botón o enlace dentro de la fila, no abrir el modal
            if (e.target.closest('button') || e.target.closest('a')) {
                return;
            }

            // Agregar efecto de clic
            this.style.transform = 'scale(0.98)';
            setTimeout(() => {
                this.style.transform = 'scale(1)';
            }, 100);

            // Extraer los datos del dataset del TR
            const emailId = this.dataset.id || '';
            const concepto = this.dataset.concepto || '';
            const proyecto = this.dataset.proyecto || '';
            const cuerpo = this.dataset.cuerpo || '';

            // Actualizar los elementos del modal
            actualizarModalEmail(emailId, concepto, proyecto, cuerpo);

            // Mostrar el modal con animación
            const modal = new bootstrap.Modal(document.getElementById('modalDetalleEmail'), {
                backdrop: true,
                keyboard: true
            });
            modal.show();
        });
    });

    // Validación en tiempo real del formulario (si existe)
    const formulario = document.querySelector('form.needs-validation');
    if (formulario) {
        formulario.addEventListener('submit', function(event) {
            if (!formulario.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            formulario.classList.add('was-validated');
        }, false);
    }

    // Agregar animación de entrada a las tarjetas
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'all 0.5s ease';
        
        setTimeout(() => {
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });
});