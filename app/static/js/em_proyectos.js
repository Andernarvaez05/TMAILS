// static/js/em_proyectos.js
// Función para mejorar el modal existente de proyectos
function mejorarModalProyecto(modal) {
    // Agregar clases CSS dinámicamente
    const style = document.createElement('style');
    style.textContent = `
        .modal-detalle-proyecto .modal-dialog {
            max-width: 700px;
        }
        .modal-detalle-proyecto .modal-content {
            border-radius: 15px;
            border: none;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }
        .modal-detalle-proyecto .modal-header {
            background: #0d6efd !important;
            background-color: #0d6efd !important;
            color: white !important;
            border-bottom: none;
            padding: 1.5rem 2rem;
        }
        .modal-detalle-proyecto .modal-header .modal-title {
            font-weight: 700;
            font-size: 1.5rem;
        }
        .modal-detalle-proyecto .modal-header .btn-close {
            filter: brightness(0) invert(1);
            opacity: 0.8;
        }
        .modal-detalle-proyecto .modal-body {
            padding: 2rem;
            background: #f8f9fa;
        }
        .modal-detalle-proyecto .info-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 1.5rem;
            margin-bottom: 1.5rem;
        }
        .modal-detalle-proyecto .info-card {
            background: white;
            border-radius: 10px;
            padding: 1.5rem;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            border: 1px solid #e9ecef;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .modal-detalle-proyecto .info-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 8px 15px rgba(0,0,0,0.1);
        }
        .modal-detalle-proyecto .info-card-header {
            display: flex;
            align-items: center;
            margin-bottom: 1rem;
            padding-bottom: 0.75rem;
            border-bottom: 2px solid #f0f0f0;
        }
        .modal-detalle-proyecto .info-card-header i {
            font-size: 1.5rem;
            margin-right: 0.75rem;
        }
        .modal-detalle-proyecto .info-card-header h6 {
            margin: 0;
            font-weight: 600;
            color: #495057;
        }
        .modal-detalle-proyecto .info-item {
            display: flex;
            align-items: flex-start;
            margin-bottom: 0.75rem;
            padding-bottom: 0.75rem;
            border-bottom: 1px solid #f8f9fa;
        }
        .modal-detalle-proyecto .info-item:last-child {
            margin-bottom: 0;
            padding-bottom: 0;
            border-bottom: none;
        }
        .modal-detalle-proyecto .info-label {
            flex: 0 0 140px;
            color: #6c757d;
            font-size: 0.875rem;
            font-weight: 500;
        }
        .modal-detalle-proyecto .info-value {
            flex: 1;
            color: #212529;
            font-weight: 500;
        }
        .modal-detalle-proyecto .badge-custom {
            background: #0d6efd;
            color: white;
            padding: 0.5rem 1rem;
            border-radius: 20px;
            font-weight: 600;
        }
        .modal-detalle-proyecto .modal-footer {
            background: white;
            border-top: 1px solid #e9ecef;
            padding: 1rem 2rem;
        }
        .modal-detalle-proyecto .modal-footer .btn {
            padding: 0.5rem 1.5rem;
            border-radius: 8px;
            font-weight: 500;
        }
        .modal-detalle-proyecto .proyecto-header {
            display: flex;
            align-items: center;
            margin-bottom: 1.5rem;
            padding: 1rem;
            background: white;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        .modal-detalle-proyecto .proyecto-icon {
            width: 60px;
            height: 60px;
            background: #0d6efd;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-right: 1rem;
            color: white;
            font-size: 1.5rem;
        }
        .modal-detalle-proyecto .proyecto-info h5 {
            margin: 0;
            font-weight: 700;
            color: #212529;
        }
        .modal-detalle-proyecto .proyecto-info p {
            margin: 0.25rem 0 0;
            color: #6c757d;
            font-size: 0.875rem;
        }
        .modal-detalle-proyecto .estado-badge {
            background: #0d6efd;
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.875rem;
            font-weight: 500;
        }
        .modal-detalle-proyecto .nivel-badge {
            background: #0d6efd;
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.875rem;
            font-weight: 500;
        }
        .modal-detalle-proyecto .url-link {
            color: #0d6efd;
            text-decoration: none;
            word-break: break-all;
        }
        .modal-detalle-proyecto .url-link:hover {
            text-decoration: underline;
        }
        .modal-detalle-proyecto .date-badge {
            background: #0d6efd;
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.875rem;
            font-weight: 500;
        }
        .modal-detalle-proyecto .duracion-badge {
            background: #0d6efd;
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.875rem;
            font-weight: 500;
        }
    `;
    document.head.appendChild(style);

    // Agregar clase al modal
    modal.classList.add('modal-detalle-proyecto');

    // Mejorar la estructura del modal
    const modalContent = modal.querySelector('.modal-content');
    const modalBody = modal.querySelector('.modal-body');
    const table = modalBody.querySelector('table');

    if (table) {
        // Reemplazar el contenido del modal body
        modalBody.innerHTML = `
            <!-- Encabezado del proyecto -->
            <div class="proyecto-header">
                <div class="proyecto-icon">
                    <i class="bi bi-briefcase"></i>
                </div>
                <div class="proyecto-info">
                    <h5 id="proyecto-descripcion">Proyecto</h5>
                    <p id="proyecto-desc">Detalles completos del proyecto/campaña</p>
                </div>
            </div>

            <!-- Grid de información -->
            <div class="info-grid">
                <!-- Información Básica del Proyecto -->
                <div class="info-card">
                    <div class="info-card-header">
                        <i class="bi bi-info-circle text-primary"></i>
                        <h6>Información Básica</h6>
                    </div>
                    <div class="info-item">
                        <div class="info-label">ID Proyecto:</div>
                        <div class="info-value"><span class="badge-custom" id="det-id-badge"></span></div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Descripción:</div>
                        <div class="info-value" id="det-descripcion"></div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">URL:</div>
                        <div class="info-value" id="det-url-container"></div>
                    </div>
                </div>

                <!-- Información de Estado y Nivel -->
                <div class="info-card">
                    <div class="info-card-header">
                        <i class="bi bi-diagram-3 text-primary"></i>
                        <h6>Estado y Nivel</h6>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Estado:</div>
                        <div class="info-value" id="det-estado-container"></div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Nivel:</div>
                        <div class="info-value" id="det-nivel-container"></div>
                    </div>
                </div>

                <!-- Información de Fechas -->
                <div class="info-card">
                    <div class="info-card-header">
                        <i class="bi bi-calendar text-primary"></i>
                        <h6>Fechas del Proyecto</h6>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Fecha Inicio:</div>
                        <div class="info-value" id="det-fecha-inicio-container"></div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Fecha Fin:</div>
                        <div class="info-value" id="det-fecha-fin-container"></div>
                    </div>
                    <div class="info-item">
                        <div class="info-label">Duración:</div>
                        <div class="info-value" id="det-duracion-container"></div>
                    </div>
                </div>
            </div>

            <!-- Botón de acción -->
            <div class="d-grid mt-3">
                <a href="#" id="btn-editar-modal" class="btn btn-primary btn-lg">
                    <i class="bi bi-pencil-square me-2"></i>Editar este Proyecto
                </a>
            </div>
        `;

        // Agregar el footer si no existe
        if (!modal.querySelector('.modal-footer')) {
            const modalFooter = document.createElement('div');
            modalFooter.className = 'modal-footer';
            modalFooter.innerHTML = `
                <button type="button" class="btn btn-outline-secondary" data-bs-dismiss="modal">
                    <i class="bi bi-x-circle me-2"></i>Cerrar
                </button>
                <button type="button" class="btn btn-primary" id="btn-copiar-info">
                    <i class="bi bi-clipboard me-2"></i>Copiar Información
                </button>
            `;
            modalContent.appendChild(modalFooter);
        }
    }
}

// Función para calcular la duración entre dos fechas
function calcularDuracion(fechaInicio, fechaFin) {
    if (!fechaInicio || !fechaFin || fechaInicio === '' || fechaFin === '') {
        return 'No disponible';
    }

    try {
        const inicio = new Date(fechaInicio);
        const fin = new Date(fechaFin);
        
        if (isNaN(inicio.getTime()) || isNaN(fin.getTime())) {
            return 'No disponible';
        }

        // Calcular diferencia en días
        const diffTime = Math.abs(fin - inicio);
        const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

        if (diffDays === 1) {
            return '1 día';
        } else if (diffDays < 30) {
            return `${diffDays} días`;
        } else if (diffDays < 365) {
            const meses = Math.floor(diffDays / 30);
            return `${meses} mes${meses !== 1 ? 'es' : ''}`;
        } else {
            const años = Math.floor(diffDays / 365);
            const mesesRestantes = Math.floor((diffDays % 365) / 30);
            let resultado = `${años} año${años !== 1 ? 's' : ''}`;
            if (mesesRestantes > 0) {
                resultado += `, ${mesesRestantes} mes${mesesRestantes !== 1 ? 'es' : ''}`;
            }
            return resultado;
        }
    } catch (error) {
        console.error('Error calculando duración:', error);
        return 'No disponible';
    }
}

// Función para formatear fecha
function formatearFecha(fechaStr) {
    if (!fechaStr || fechaStr === '') {
        return '<span class="text-muted">No definida</span>';
    }
    
    try {
        const fecha = new Date(fechaStr);
        if (isNaN(fecha.getTime())) {
            return fechaStr;
        }
        
        const options = { year: 'numeric', month: 'long', day: 'numeric' };
        return fecha.toLocaleDateString('es-ES', options);
    } catch (error) {
        return fechaStr;
    }
}

// Función para actualizar el contenido del modal
function actualizarModalProyecto(proyectoId, descripcion, estado, nivel, fechaInicio, fechaFin, url) {
    // Actualizar encabezado
    const proyectoDescripcion = document.getElementById('proyecto-descripcion');
    const proyectoDesc = document.getElementById('proyecto-desc');
    
    if (proyectoDescripcion) {
        proyectoDescripcion.textContent = descripcion || 'Proyecto sin descripción';
    }
    
    if (proyectoDesc) {
        proyectoDesc.textContent = `Proyecto ID: ${proyectoId}`;
    }

    // Actualizar información básica
    const detIdBadge = document.getElementById('det-id-badge');
    const detDescripcion = document.getElementById('det-descripcion');
    const detUrlContainer = document.getElementById('det-url-container');
    
    if (detIdBadge) {
        detIdBadge.textContent = proyectoId || 'N/A';
    }
    
    if (detDescripcion) {
        detDescripcion.textContent = descripcion || 'No disponible';
    }
    
    if (detUrlContainer) {
        if (url && url.trim() !== '') {
            const urlText = url.trim();
            detUrlContainer.innerHTML = `
                <a href="${urlText}" target="_blank" rel="noopener noreferrer" class="url-link">
                    <i class="bi bi-box-arrow-up-right me-1"></i>${urlText}
                </a>
            `;
        } else {
            detUrlContainer.innerHTML = '<span class="text-muted">No definida</span>';
        }
    }

    // Actualizar estado y nivel
    const detEstadoContainer = document.getElementById('det-estado-container');
    const detNivelContainer = document.getElementById('det-nivel-container');
    
    if (detEstadoContainer) {
        if (estado && estado.trim() !== '') {
            detEstadoContainer.innerHTML = `<span class="estado-badge">${estado}</span>`;
        } else {
            detEstadoContainer.innerHTML = '<span class="text-muted">No definido</span>';
        }
    }
    
    if (detNivelContainer) {
        if (nivel && nivel.trim() !== '') {
            detNivelContainer.innerHTML = `<span class="nivel-badge">${nivel}</span>`;
        } else {
            detNivelContainer.innerHTML = '<span class="text-muted">No definido</span>';
        }
    }

    // Actualizar fechas
    const detFechaInicioContainer = document.getElementById('det-fecha-inicio-container');
    const detFechaFinContainer = document.getElementById('det-fecha-fin-container');
    const detDuracionContainer = document.getElementById('det-duracion-container');
    
    if (detFechaInicioContainer) {
        if (fechaInicio && fechaInicio.trim() !== '') {
            detFechaInicioContainer.innerHTML = `
                <span class="date-badge">${formatearFecha(fechaInicio)}</span>
            `;
        } else {
            detFechaInicioContainer.innerHTML = '<span class="text-muted">No definida</span>';
        }
    }
    
    if (detFechaFinContainer) {
        if (fechaFin && fechaFin.trim() !== '') {
            detFechaFinContainer.innerHTML = `
                <span class="date-badge">${formatearFecha(fechaFin)}</span>
            `;
        } else {
            detFechaFinContainer.innerHTML = '<span class="text-muted">No definida</span>';
        }
    }
    
    if (detDuracionContainer) {
        const duracion = calcularDuracion(fechaInicio, fechaFin);
        detDuracionContainer.innerHTML = `<span class="duracion-badge">${duracion}</span>`;
    }

    // Configurar el botón de editar
    const btnEditar = document.getElementById('btn-editar-modal');
    if (btnEditar) {
        btnEditar.href = `/Tmailscopiau/proyecto/editar/${proyectoId}`;
    }

    // Configurar botón de copiar información
    const btnCopiar = document.getElementById('btn-copiar-info');
    if (btnCopiar) {
        btnCopiar.onclick = function () {
            const info = `
PROYECTO ID: ${proyectoId}
DESCRIPCIÓN: ${descripcion || 'No disponible'}
ESTADO: ${estado || 'No definido'}
NIVEL: ${nivel || 'No definido'}
FECHA INICIO: ${fechaInicio ? formatearFecha(fechaInicio) : 'No definida'}
FECHA FIN: ${fechaFin ? formatearFecha(fechaFin) : 'No definida'}
DURACIÓN: ${calcularDuracion(fechaInicio, fechaFin)}
URL: ${url || 'No definida'}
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

    // Encontrar el modal existente y mejorarlo
    const modalElement = document.getElementById('modalDetalleProyecto');
    if (modalElement) {
        mejorarModalProyecto(modalElement);
    } else {
        // Crear modal si no existe
        const modalHTML = `
        <div class="modal fade" id="modalDetalleProyecto" tabindex="-1" aria-hidden="true">
            <div class="modal-dialog modal-dialog-centered modal-lg">
                <div class="modal-content">
                    <div class="modal-header text-white" style="background-color: #0d6efd;">
                        <h5 class="modal-title">Información Completa del Proyecto</h5>
                        <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
                    </div>
                    <div class="modal-body">
                        <table class="table table-borderless">
                            <tr>
                                <th>ID:</th>
                                <td id="det-id"></td>
                            </tr>
                            <tr>
                                <th>Descripción:</th>
                                <td id="det-descripcion"></td>
                            </tr>
                            <tr>
                                <th>Estado:</th>
                                <td id="det-estado"></td>
                            </tr>
                            <tr>
                                <th>Nivel:</th>
                                <td id="det-nivel"></td>
                            </tr>
                            <tr>
                                <th>Fecha Inicio:</th>
                                <td id="det-fecha-inicio"></td>
                            </tr>
                            <tr>
                                <th>Fecha Fin:</th>
                                <td id="det-fecha-fin"></td>
                            </tr>
                            <tr>
                                <th>URL:</th>
                                <td id="det-url"></td>
                            </tr>
                        </table>
                    </div>
                    <div class="modal-footer">
                        <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cerrar</button>
                    </div>
                </div>
            </div>
        </div>
        `;
        
        document.body.insertAdjacentHTML('beforeend', modalHTML);
        const newModalElement = document.getElementById('modalDetalleProyecto');
        mejorarModalProyecto(newModalElement);
    }

    // Funcionalidad para mostrar detalles al hacer clic en la fila
    const filas = document.querySelectorAll('.fila-proyecto');

    filas.forEach(fila => {
        fila.addEventListener('click', function (e) {
            // Si haces clic en un botón o enlace dentro de la fila, no abrir el modal
            if (e.target.closest('button') || e.target.closest('a')) {
                return;
            }

            // Extraer los datos del dataset del TR
            const proyectoId = this.dataset.id || '';
            const descripcion = this.dataset.descripcion || '';
            const estado = this.dataset.estado || '';
            const nivel = this.dataset.nivel || '';
            const fechaInicio = this.dataset.fecha_inicio || '';
            const fechaFin = this.dataset.fecha_fin || '';
            const url = this.dataset.url || '';

            // Actualizar los elementos del modal
            actualizarModalProyecto(proyectoId, descripcion, estado, nivel, fechaInicio, fechaFin, url);

            // Mostrar el modal
            const modal = new bootstrap.Modal(document.getElementById('modalDetalleProyecto'));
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
});