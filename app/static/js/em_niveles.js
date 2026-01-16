// Función para mejorar el modal existente
function mejorarModalNivel(modal) {
    // Verificar si ya tiene la clase para evitar duplicados
    if (modal.classList.contains('modal-detalle-nivel-mejorado')) {
        return;
    }
    
    // Agregar clases CSS dinámicamente
    const styleId = 'modal-detalle-nivel-styles';
    if (!document.getElementById(styleId)) {
        const style = document.createElement('style');
        style.id = styleId;
        style.textContent = `
            .modal-detalle-nivel-mejorado .modal-dialog {
                max-width: 600px;
            }
            .modal-detalle-nivel-mejorado .modal-content {
                border-radius: 15px;
                border: none;
                box-shadow: 0 10px 40px rgba(0,0,0,0.2);
                overflow: hidden;
            }
            .modal-detalle-nivel-mejorado .modal-header {
                background: linear-gradient(135deg, #0dcaf0 0%, #0ba8d9 100%);
                color: white;
                border-bottom: none;
                padding: 1.5rem 2rem;
            }
            .modal-detalle-nivel-mejorado .modal-header .modal-title {
                font-weight: 700;
                font-size: 1.5rem;
            }
            .modal-detalle-nivel-mejorado .modal-header .btn-close {
                filter: brightness(0) invert(1);
                opacity: 0.8;
                background: transparent;
                border: none;
                font-size: 1.5rem;
            }
            .modal-detalle-nivel-mejorado .modal-body {
                padding: 2rem;
                background: #f8f9fa;
            }
            .modal-detalle-nivel-mejorado .info-card {
                background: white;
                border-radius: 10px;
                padding: 1.5rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
                border: 1px solid #e9ecef;
                transition: transform 0.2s, box-shadow 0.2s;
                margin-bottom: 1rem;
            }
            .modal-detalle-nivel-mejorado .info-card:hover {
                transform: translateY(-3px);
                box-shadow: 0 8px 15px rgba(0,0,0,0.1);
            }
            .modal-detalle-nivel-mejorado .info-card-header {
                display: flex;
                align-items: center;
                margin-bottom: 1rem;
                padding-bottom: 0.75rem;
                border-bottom: 2px solid #f0f0f0;
            }
            .modal-detalle-nivel-mejorado .info-card-header i {
                font-size: 1.5rem;
                margin-right: 0.75rem;
            }
            .modal-detalle-nivel-mejorado .info-card-header h6 {
                margin: 0;
                font-weight: 600;
                color: #495057;
            }
            .modal-detalle-nivel-mejorado .info-item {
                display: flex;
                align-items: flex-start;
                margin-bottom: 0.75rem;
                padding-bottom: 0.75rem;
                border-bottom: 1px solid #f8f9fa;
            }
            .modal-detalle-nivel-mejorado .info-item:last-child {
                margin-bottom: 0;
                padding-bottom: 0;
                border-bottom: none;
            }
            .modal-detalle-nivel-mejorado .info-label {
                flex: 0 0 120px;
                color: #6c757d;
                font-size: 0.875rem;
                font-weight: 500;
            }
            .modal-detalle-nivel-mejorado .info-value {
                flex: 1;
                color: #212529;
                font-weight: 500;
                word-break: break-word;
            }
            .modal-detalle-nivel-mejorado .badge-custom {
                background: #0dcaf0;
                color: white;
                padding: 0.5rem 1rem;
                border-radius: 20px;
                font-weight: 600;
                display: inline-block;
            }
            .modal-detalle-nivel-mejorado .modal-footer {
                background: white;
                border-top: 1px solid #e9ecef;
                padding: 1rem 2rem;
            }
            .modal-detalle-nivel-mejorado .modal-footer .btn {
                padding: 0.5rem 1.5rem;
                border-radius: 8px;
                font-weight: 500;
            }
            .modal-detalle-nivel-mejorado .nivel-header {
                display: flex;
                align-items: center;
                margin-bottom: 1.5rem;
                padding: 1rem;
                background: white;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            }
            .modal-detalle-nivel-mejorado .nivel-avatar {
                width: 80px;
                height: 80px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                margin-right: 1.5rem;
                color: white;
                font-size: 2rem;
                font-weight: bold;
            }
            .modal-detalle-nivel-mejorado .nivel-avatar.admin-bg {
                background: linear-gradient(135deg, #dc3545 0%, #c82333 100%);
            }
            .modal-detalle-nivel-mejorado .nivel-avatar.user-bg {
                background: linear-gradient(135deg, #0d6efd 0%, #0b5ed7 100%);
            }
            .modal-detalle-nivel-mejorado .nivel-avatar.anon-bg {
                background: linear-gradient(135deg, #6c757d 0%, #545b62 100%);
            }
            .modal-detalle-nivel-mejorado .nivel-avatar.custom-bg {
                background: linear-gradient(135deg, #0dcaf0 0%, #0ba8d9 100%);
            }
            .modal-detalle-nivel-mejorado .nivel-info h5 {
                margin: 0;
                font-weight: 700;
                color: #212529;
            }
            .modal-detalle-nivel-mejorado .nivel-info p {
                margin: 0.25rem 0 0;
                color: #6c757d;
                font-size: 0.875rem;
            }
            .modal-detalle-nivel-mejorado .tipo-badge {
                padding: 0.25rem 0.75rem;
                border-radius: 20px;
                font-size: 0.875rem;
                font-weight: 600;
                display: inline-block;
            }
            .modal-detalle-nivel-mejorado .admin-badge {
                background: linear-gradient(135deg, #dc3545 0%, #c82333 100%);
                color: white;
            }
            .modal-detalle-nivel-mejorado .user-badge {
                background: linear-gradient(135deg, #0d6efd 0%, #0b5ed7 100%);
                color: white;
            }
            .modal-detalle-nivel-mejorado .anon-badge {
                background: linear-gradient(135deg, #6c757d 0%, #545b62 100%);
                color: white;
            }
            .modal-detalle-nivel-mejorado .custom-badge {
                background: linear-gradient(135deg, #0dcaf0 0%, #0ba8d9 100%);
                color: white;
            }
        `;
        document.head.appendChild(style);
    }

    // Agregar clase al modal
    modal.classList.add('modal-detalle-nivel-mejorado');
}

// Función para actualizar el contenido del modal con todos los campos
function actualizarModalNivel(nivelId, nivelNombre) {
    // Determinar el tipo y clase del nivel
    let tipoTexto = '';
    let tipoClase = '';
    let avatarClase = '';
    let iconoAvatar = '🛡️';
    
    if (nivelId == -1) {
        tipoTexto = 'Administrador';
        tipoClase = 'admin-badge';
        avatarClase = 'admin-bg';
        iconoAvatar = '⭐';
    } else if (nivelId == 0) {
        tipoTexto = 'Usuario';
        tipoClase = 'user-badge';
        avatarClase = 'user-bg';
        iconoAvatar = '👤';
    } else if (nivelId == -2) {
        tipoTexto = 'Anónimo';
        tipoClase = 'anon-badge';
        avatarClase = 'anon-bg';
        iconoAvatar = '🚫';
    } else {
        tipoTexto = 'Personalizado';
        tipoClase = 'custom-badge';
        avatarClase = 'custom-bg';
        iconoAvatar = '🛡️';
    }

    // Actualizar elementos del encabezado
    const modalTitle = document.querySelector('#modalDetalleNivel .modal-title');
    const nivelNameElement = document.getElementById('nivel-name-modal');
    const nivelIconElement = document.getElementById('nivel-icon');
    const nivelAvatarElement = document.querySelector('#modalDetalleNivel .nivel-avatar');
    
    if (modalTitle) modalTitle.textContent = `Nivel ID: ${nivelId}`;
    if (nivelNameElement) nivelNameElement.textContent = nivelNombre || 'Nivel sin nombre';
    if (nivelIconElement) nivelIconElement.textContent = iconoAvatar;
    
    // Actualizar clase del avatar
    if (nivelAvatarElement) {
        nivelAvatarElement.className = `nivel-avatar ${avatarClase}`;
    }

    // Mapeo de elementos a actualizar
    const elements = {
        'det-nivel-id-badge': nivelId,
        'det-nivel-nombre': nivelNombre || 'No especificado',
        'det-nivel-tipo': tipoTexto
    };

    // Actualizar cada elemento
    Object.keys(elements).forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            if (id === 'det-nivel-id-badge') {
                element.innerHTML = `<span class="badge-custom">${elements[id]}</span>`;
            } else if (id === 'det-nivel-tipo') {
                element.innerHTML = `<span class="tipo-badge ${tipoClase}">${elements[id]}</span>`;
            } else {
                element.textContent = elements[id];
            }
        }
    });

    // Configurar el botón de copiar información
    const btnCopiar = document.getElementById('btn-copiar-info-nivel');
    if (btnCopiar) {
        btnCopiar.onclick = function () {
            const info = `
Información de Nivel - ID: ${nivelId}
========================================
NOMBRE: ${nivelNombre}
TIPO: ${tipoTexto}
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

// Inicialización cuando el DOM está listo
document.addEventListener('DOMContentLoaded', function () {
    console.log('em_niveles.js cargado correctamente');
    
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
    let modalElement = document.getElementById('modalDetalleNivel');
    
    // Crear el modal si no existe
    if (!modalElement) {
        console.log('Creando modal dinámicamente');
        const modalHTML = `
            <div class="modal fade" id="modalDetalleNivel" tabindex="-1" aria-hidden="true">
                <div class="modal-dialog modal-lg">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title">Nivel ID: </h5>
                            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                        </div>
                        <div class="modal-body">
                            <div class="nivel-header">
                                <div class="nivel-avatar custom-bg" id="nivel-icon">
                                    🛡️
                                </div>
                                <div class="nivel-info">
                                    <h5 id="nivel-name-modal">Nivel</h5>
                                    <p>Detalles completos del nivel de acceso</p>
                                </div>
                            </div>

                            <!-- Información del Nivel -->
                            <div class="info-card">
                                <div class="info-card-header">
                                    <i class="bi bi-shield text-info"></i>
                                    <h6>Información del Nivel</h6>
                                </div>
                                <div class="info-item">
                                    <div class="info-label">ID Nivel:</div>
                                    <div class="info-value" id="det-nivel-id-badge"></div>
                                </div>
                                <div class="info-item">
                                    <div class="info-label">Nombre:</div>
                                    <div class="info-value" id="det-nivel-nombre"></div>
                                </div>
                                <div class="info-item">
                                    <div class="info-label">Tipo:</div>
                                    <div class="info-value" id="det-nivel-tipo"></div>
                                </div>
                            </div>
                        </div>
                        <div class="modal-footer">
                            <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">
                                <i class="bi bi-x-circle me-2"></i>Cerrar
                            </button>
                            <button type="button" class="btn btn-primary" id="btn-copiar-info-nivel">
                                <i class="bi bi-clipboard me-2"></i>Copiar Información
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        `;

        document.body.insertAdjacentHTML('beforeend', modalHTML);
        modalElement = document.getElementById('modalDetalleNivel');
        
        // Mejorar el modal recién creado
        if (modalElement) {
            mejorarModalNivel(modalElement);
        }
    } else {
        console.log('Modal ya existe, mejorándolo');
        mejorarModalNivel(modalElement);
    }

    // Funcionalidad para mostrar detalles al hacer clic en la fila
    const filas = document.querySelectorAll('.fila-nivel');
    console.log(`Encontradas ${filas.length} filas con clase fila-nivel`);

    filas.forEach(fila => {
        fila.addEventListener('click', function (e) {
            console.log('Clic en fila de nivel');
            
            // Si haces clic en un botón o enlace dentro de la fila, no abrir el modal
            if (e.target.closest('button') || e.target.closest('a')) {
                console.log('Clic en botón/enlace, ignorando');
                return;
            }

            // Extraer los datos del dataset del TR
            const nivelId = this.dataset.id || 'N/A';
            const nivelNombre = this.dataset.nombre || 'No especificado';

            console.log('Datos extraídos:', {
                nivelId, nivelNombre
            });

            // Actualizar el modal con todos los datos
            actualizarModalNivel(nivelId, nivelNombre);

            // Mostrar el modal
            const modal = new bootstrap.Modal(modalElement);
            modal.show();
            
            console.log('Modal mostrado');
        });
    });
    
    console.log('Event listeners configurados');
});