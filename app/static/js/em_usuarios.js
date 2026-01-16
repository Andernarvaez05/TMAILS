// Función para mejorar el modal existente
function mejorarModalUsuario(modal) {
    // Verificar si ya tiene la clase para evitar duplicados
    if (modal.classList.contains('modal-detalle-usuario-mejorado')) {
        return;
    }
    
    // Agregar clases CSS dinámicamente
    const styleId = 'modal-detalle-usuario-styles';
    if (!document.getElementById(styleId)) {
        const style = document.createElement('style');
        style.id = styleId;
        style.textContent = `
            .modal-detalle-usuario-mejorado .modal-dialog {
                max-width: 700px;
            }
            .modal-detalle-usuario-mejorado .modal-content {
                border-radius: 15px;
                border: none;
                box-shadow: 0 10px 40px rgba(0,0,0,0.2);
                overflow: hidden;
            }
            .modal-detalle-usuario-mejorado .modal-header {
                background: linear-gradient(135deg, #0d6efd 0%, #0b5ed7 100%);
                color: white;
                border-bottom: none;
                padding: 1.5rem 2rem;
            }
            .modal-detalle-usuario-mejorado .modal-header .modal-title {
                font-weight: 700;
                font-size: 1.5rem;
            }
            .modal-detalle-usuario-mejorado .modal-header .btn-close {
                filter: brightness(0) invert(1);
                opacity: 0.8;
                background: transparent;
                border: none;
                font-size: 1.5rem;
            }
            .modal-detalle-usuario-mejorado .modal-body {
                padding: 2rem;
                background: #f8f9fa;
            }
            .modal-detalle-usuario-mejorado .info-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 1.5rem;
                margin-bottom: 1.5rem;
            }
            .modal-detalle-usuario-mejorado .info-card {
                background: white;
                border-radius: 10px;
                padding: 1.5rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
                border: 1px solid #e9ecef;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            .modal-detalle-usuario-mejorado .info-card:hover {
                transform: translateY(-3px);
                box-shadow: 0 8px 15px rgba(0,0,0,0.1);
            }
            .modal-detalle-usuario-mejorado .info-card-header {
                display: flex;
                align-items: center;
                margin-bottom: 1rem;
                padding-bottom: 0.75rem;
                border-bottom: 2px solid #f0f0f0;
            }
            .modal-detalle-usuario-mejorado .info-card-header i {
                font-size: 1.5rem;
                margin-right: 0.75rem;
            }
            .modal-detalle-usuario-mejorado .info-card-header h6 {
                margin: 0;
                font-weight: 600;
                color: #495057;
            }
            .modal-detalle-usuario-mejorado .info-item {
                display: flex;
                align-items: flex-start;
                margin-bottom: 0.75rem;
                padding-bottom: 0.75rem;
                border-bottom: 1px solid #f8f9fa;
            }
            .modal-detalle-usuario-mejorado .info-item:last-child {
                margin-bottom: 0;
                padding-bottom: 0;
                border-bottom: none;
            }
            .modal-detalle-usuario-mejorado .info-label {
                flex: 0 0 150px;
                color: #6c757d;
                font-size: 0.875rem;
                font-weight: 500;
            }
            .modal-detalle-usuario-mejorado .info-value {
                flex: 1;
                color: #212529;
                font-weight: 500;
                word-break: break-word;
            }
            .modal-detalle-usuario-mejorado .badge-custom {
                background: #0d6efd;
                color: white;
                padding: 0.5rem 1rem;
                border-radius: 20px;
                font-weight: 600;
                display: inline-block;
            }
            .modal-detalle-usuario-mejorado .modal-footer {
                background: white;
                border-top: 1px solid #e9ecef;
                padding: 1rem 2rem;
            }
            .modal-detalle-usuario-mejorado .modal-footer .btn {
                padding: 0.5rem 1.5rem;
                border-radius: 8px;
                font-weight: 500;
            }
            .modal-detalle-usuario-mejorado .usuario-header {
                display: flex;
                align-items: center;
                margin-bottom: 1.5rem;
                padding: 1rem;
                background: white;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            }
            .modal-detalle-usuario-mejorado .usuario-avatar {
                width: 80px;
                height: 80px;
                background: linear-gradient(135deg, #0d6efd 0%, #0b5ed7 100%);
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                margin-right: 1.5rem;
                color: white;
                font-size: 2rem;
                font-weight: bold;
            }
            .modal-detalle-usuario-mejorado .usuario-info h5 {
                margin: 0;
                font-weight: 700;
                color: #212529;
            }
            .modal-detalle-usuario-mejorado .usuario-info p {
                margin: 0.25rem 0 0;
                color: #6c757d;
                font-size: 0.875rem;
            }
            .modal-detalle-usuario-mejorado .nivel-badge {
                padding: 0.25rem 0.75rem;
                border-radius: 20px;
                font-size: 0.875rem;
                font-weight: 600;
                display: inline-block;
            }
            .modal-detalle-usuario-mejorado .admin-badge {
                background: linear-gradient(135deg, #dc3545 0%, #c82333 100%);
                color: white;
            }
            .modal-detalle-usuario-mejorado .user-badge {
                background: linear-gradient(135deg, #0d6efd 0%, #0b5ed7 100%);
                color: white;
            }
            .modal-detalle-usuario-mejorado .anon-badge {
                background: linear-gradient(135deg, #6c757d 0%, #545b62 100%);
                color: white;
            }
            .modal-detalle-usuario-mejorado .level-badge {
                background: linear-gradient(135deg, #0dcaf0 0%, #0ba8d9 100%);
                color: white;
            }
        `;
        document.head.appendChild(style);
    }

    // Agregar clase al modal
    modal.classList.add('modal-detalle-usuario-mejorado');
}

// Función para actualizar el contenido del modal con todos los campos
function actualizarModalUsuario(
    usuarioId,
    nombres,
    apellidos,
    username,
    email,
    nivelId
) {
    // Generar iniciales para el avatar
    const iniciales = (nombres ? nombres[0] : 'U') + (apellidos ? apellidos[0] : '');
    
    // Actualizar elementos del encabezado
    const modalTitle = document.querySelector('#modalDetalleUsuario .modal-title');
    const usuarioNameElement = document.getElementById('usuario-name-modal');
    const usuarioInitialsElement = document.getElementById('usuario-initials');
    
    if (modalTitle) modalTitle.textContent = `Usuario ID: ${usuarioId}`;
    if (usuarioNameElement) usuarioNameElement.textContent = `${nombres} ${apellidos}` || 'Usuario sin nombre';
    if (usuarioInitialsElement) usuarioInitialsElement.textContent = iniciales;

    // Determinar el texto y clase del nivel
    let nivelTexto = 'N/A';
    let nivelClase = '';
    
    if (nivelId == -1) {
        nivelTexto = 'Administrador';
        nivelClase = 'admin-badge';
    } else if (nivelId == 0) {
        nivelTexto = 'Usuario';
        nivelClase = 'user-badge';
    } else if (nivelId == -2) {
        nivelTexto = 'Anónimo';
        nivelClase = 'anon-badge';
    } else {
        nivelTexto = `Nivel ${nivelId}`;
        nivelClase = 'level-badge';
    }

    // Mapeo de elementos a actualizar
    const elements = {
        'det-id-badge': usuarioId,
        'det-nombres': nombres || 'No especificado',
        'det-apellidos': apellidos || 'No especificado',
        'det-username': username || 'No especificado',
        'det-email': email || 'No especificado',
        'det-nivel': nivelTexto
    };

    // Actualizar cada elemento
    Object.keys(elements).forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            if (id === 'det-id-badge') {
                element.innerHTML = `<span class="badge-custom">${elements[id]}</span>`;
            } else if (id === 'det-nivel') {
                element.innerHTML = `<span class="nivel-badge ${nivelClase}">${elements[id]}</span>`;
            } else if (id === 'det-email' && elements[id] !== 'No especificado') {
                element.innerHTML = `<a href="mailto:${elements[id]}" class="text-decoration-none">${elements[id]}</a>`;
            } else {
                element.textContent = elements[id];
            }
        }
    });

    // Configurar el botón de editar
    const btnEditar = document.getElementById('btn-editar-modal');
    if (btnEditar) {
        btnEditar.href = `/Tmailscopiau/usuario/editar/${usuarioId}`;
    }

    // Configurar botón de copiar información
    const btnCopiar = document.getElementById('btn-copiar-info');
    if (btnCopiar) {
        btnCopiar.onclick = function () {
            const info = `
Información de Usuario - ID: ${usuarioId}
========================================
NOMBRES: ${nombres}
APELLIDOS: ${apellidos}
USERNAME: ${username}
EMAIL: ${email}
NIVEL: ${nivelTexto}
            `.trim();

            navigator.clipboard.writeText(info).then(() => {
                const originalText = btnCopiar.innerHTML;
                btnCopiar.innerHTML = '<i class="bi bi-check2 me-2"></i>Copiado!';
                btnCopiar.classList.remove('btn-primary');
                btnCopiar.classList.add('btn-success');

                setTimeout(() => {
                    btnCopiar.innerHTML = originalText;
                    btnCopiar.classList.remove('btn-success');
                    btnCopiar.classList.add('btn-primary');
                }, 2000);
            });
        };
    }
}

// Función para eliminar usuario
function eliminarUsuario(usuarioId) {
    if (confirm('¿Está seguro de que desea eliminar este usuario?\n\nEsta acción no se puede deshacer.')) {
        const form = document.createElement('form');
        form.method = 'POST';
        form.action = `/Tmailscopiau/usuario/eliminar/${usuarioId}`;
        document.body.appendChild(form);
        form.submit();
    }
}

// Inicialización cuando el DOM está listo
document.addEventListener('DOMContentLoaded', function () {
    console.log('em_usuarios.js cargado correctamente');
    
    // Inicializar tooltips de Bootstrap
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Auto-ocultar alertas después de 5 segundos
    const alerts = document.querySelectorAll('.alert:not(.alert-warning)');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Verificar si el modal ya existe
    let modalElement = document.getElementById('modalDetalleUsuario');
    
    // Crear el modal si no existe
    if (!modalElement) {
        console.log('Creando modal dinámicamente');
        const modalHTML = `
            <div class="modal fade" id="modalDetalleUsuario" tabindex="-1" aria-hidden="true">
                <div class="modal-dialog modal-lg">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title">Usuario ID: </h5>
                            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                        </div>
                        <div class="modal-body">
                            <div class="usuario-header">
                                <div class="usuario-avatar" id="usuario-initials">
                                    U
                                </div>
                                <div class="usuario-info">
                                    <h5 id="usuario-name-modal">Usuario</h5>
                                    <p>Detalles completos del usuario del sistema</p>
                                </div>
                            </div>

                            <div class="info-grid">
                                <!-- Información Básica -->
                                <div class="info-card">
                                    <div class="info-card-header">
                                        <i class="bi bi-person text-primary"></i>
                                        <h6>Información Básica</h6>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">ID Usuario:</div>
                                        <div class="info-value" id="det-id-badge"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Nombres:</div>
                                        <div class="info-value" id="det-nombres"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Apellidos:</div>
                                        <div class="info-value" id="det-apellidos"></div>
                                    </div>
                                </div>

                                <!-- Información de Acceso -->
                                <div class="info-card">
                                    <div class="info-card-header">
                                        <i class="bi bi-key text-success"></i>
                                        <h6>Información de Acceso</h6>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Username:</div>
                                        <div class="info-value" id="det-username"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Email:</div>
                                        <div class="info-value" id="det-email"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Nivel:</div>
                                        <div class="info-value" id="det-nivel"></div>
                                    </div>
                                </div>
                            </div>

                            <!-- Botón de acción -->
                            <div class="d-grid mt-3">
                                <a href="#" id="btn-editar-modal" class="btn btn-primary btn-lg">
                                    <i class="bi bi-pencil-square me-2"></i>Editar este Usuario
                                </a>
                            </div>
                        </div>
                        <div class="modal-footer">
                            <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">
                                <i class="bi bi-x-circle me-2"></i>Cerrar
                            </button>
                            <button type="button" class="btn btn-primary" id="btn-copiar-info">
                                <i class="bi bi-clipboard me-2"></i>Copiar Información
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        `;

        document.body.insertAdjacentHTML('beforeend', modalHTML);
        modalElement = document.getElementById('modalDetalleUsuario');
        
        // Mejorar el modal recién creado
        if (modalElement) {
            mejorarModalUsuario(modalElement);
        }
    } else {
        console.log('Modal ya existe, mejorándolo');
        mejorarModalUsuario(modalElement);
    }

    // Funcionalidad para mostrar detalles al hacer clic en la fila
    const filas = document.querySelectorAll('.fila-usuario');
    console.log(`Encontradas ${filas.length} filas con clase fila-usuario`);

    filas.forEach(fila => {
        fila.addEventListener('click', function (e) {
            console.log('Clic en fila de usuario');
            
            // Si haces clic en un botón o enlace dentro de la fila, no abrir el modal
            if (e.target.closest('button') || e.target.closest('a')) {
                console.log('Clic en botón/enlace, ignorando');
                return;
            }

            // Extraer los datos del dataset del TR
            const usuarioId = this.dataset.id || 'N/A';
            const nombres = this.dataset.nombres || 'No especificado';
            const apellidos = this.dataset.apellidos || 'No especificado';
            const username = this.dataset.username || 'No especificado';
            const email = this.dataset.email || 'No especificado';
            const nivelId = this.dataset.nivel_id || '0';

            console.log('Datos extraídos:', {
                usuarioId, nombres, apellidos, username, nivelId
            });

            // Actualizar el modal con todos los datos
            actualizarModalUsuario(
                usuarioId,
                nombres,
                apellidos,
                username,
                email,
                nivelId
            );

            // Mostrar el modal
            const modal = new bootstrap.Modal(modalElement);
            modal.show();
            
            console.log('Modal mostrado');
        });
    });
    
    console.log('Event listeners configurados');
});