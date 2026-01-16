// Función para mejorar el modal existente
function mejorarModal(modal) {
    // Verificar si ya tiene la clase para evitar duplicados
    if (modal.classList.contains('modal-detalle-lista-mejorado')) {
        return;
    }

    // Agregar clases CSS dinámicamente
    const styleId = 'modal-detalle-lista-styles';
    if (!document.getElementById(styleId)) {
        const style = document.createElement('style');
        style.id = styleId;
        style.textContent = `
            .modal-detalle-lista-mejorado .modal-dialog {
                max-width: 800px;
            }
            .modal-detalle-lista-mejorado .modal-content {
                border-radius: 15px;
                border: none;
                box-shadow: 0 10px 40px rgba(0,0,0,0.2);
                overflow: hidden;
            }
            .modal-detalle-lista-mejorado .modal-header {
                background: #0d6efd;
                color: white;
                border-bottom: none;
                padding: 1.5rem 2rem;
            }
            .modal-detalle-lista-mejorado .modal-header .modal-title {
                font-weight: 700;
                font-size: 1.5rem;
            }
            .modal-detalle-lista-mejorado .modal-header .btn-close {
                filter: brightness(0) invert(1);
                opacity: 0.8;
                background: transparent;
                border: none;
                font-size: 1.5rem;
            }
            .modal-detalle-lista-mejorado .modal-body {
                padding: 2rem;
                background: #f8f9fa;
            }
            .modal-detalle-lista-mejorado .info-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 1.5rem;
                margin-bottom: 1.5rem;
            }
            .modal-detalle-lista-mejorado .info-card {
                background: white;
                border-radius: 10px;
                padding: 1.5rem;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
                border: 1px solid #e9ecef;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            .modal-detalle-lista-mejorado .info-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 8px 15px rgba(0,0,0,0.1);
            }
            .modal-detalle-lista-mejorado .info-card-header {
                display: flex;
                align-items: center;
                margin-bottom: 1rem;
                padding-bottom: 0.75rem;
                border-bottom: 2px solid #f0f0f0;
            }
            .modal-detalle-lista-mejorado .info-card-header i {
                font-size: 1.5rem;
                margin-right: 0.75rem;
            }
            .modal-detalle-lista-mejorado .info-card-header h6 {
                margin: 0;
                font-weight: 600;
                color: #495057;
            }
            .modal-detalle-lista-mejorado .info-item {
                display: flex;
                align-items: flex-start;
                margin-bottom: 0.75rem;
                padding-bottom: 0.75rem;
                border-bottom: 1px solid #f8f9fa;
            }
            .modal-detalle-lista-mejorado .info-item:last-child {
                margin-bottom: 0;
                padding-bottom: 0;
                border-bottom: none;
            }
            .modal-detalle-lista-mejorado .info-label {
                flex: 0 0 180px;
                color: #6c757d;
                font-size: 0.875rem;
                font-weight: 500;
            }
            .modal-detalle-lista-mejorado .info-value {
                flex: 1;
                color: #212529;
                font-weight: 500;
                word-break: break-word;
            }
            .modal-detalle-lista-mejorado .badge-custom {
                background: #0d6efd;
                color: white;
                padding: 0.5rem 1rem;
                border-radius: 20px;
                font-weight: 600;
                display: inline-block;
            }
            .modal-detalle-lista-mejorado .modal-footer {
                background: white;
                border-top: 1px solid #e9ecef;
                padding: 1rem 2rem;
            }
            .modal-detalle-lista-mejorado .modal-footer .btn {
                padding: 0.5rem 1.5rem;
                border-radius: 8px;
                font-weight: 500;
            }
            .modal-detalle-lista-mejorado .lista-header {
                display: flex;
                align-items: center;
                margin-bottom: 1.5rem;
                padding: 1rem;
                background: white;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            }
            .modal-detalle-lista-mejorado .lista-icon {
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
            .modal-detalle-lista-mejorado .lista-info h5 {
                margin: 0;
                font-weight: 700;
                color: #212529;
            }
            .modal-detalle-lista-mejorado .lista-info p {
                margin: 0.25rem 0 0;
                color: #6c757d;
                font-size: 0.875rem;
            }
            .modal-detalle-lista-mejorado .status-badge {
                display: inline-block;
                padding: 0.25rem 0.75rem;
                border-radius: 4px;
                font-size: 0.875rem;
                font-weight: 500;
            }
            .modal-detalle-lista-mejorado .date-value {
                font-family: monospace;
                background: #f8f9fa;
                padding: 0.25rem 0.5rem;
                border-radius: 4px;
                font-size: 0.875rem;
            }
        `;
        document.head.appendChild(style);
    }

    // Agregar clase al modal
    modal.classList.add('modal-detalle-lista-mejorado');
}

// Función para actualizar el contenido del modal con todos los campos
function actualizarModalLista(
    listaId,
    proyectoDesc,
    estadoEnvioDesc,
    fechaEnvio,
    ipEnvio,
    emailEnvio,
    correoDestinatario,
    nombreDestinatario,
    fechaApertura,
    urlFormulario,
    fechaAceptacion,
    identificacion,
    ip,
    os,
    browser,
    respuesta,
    fechaAnterior,
    correoCc
) {
    // Nombre para mostrar
    const nombreMostrar = nombreDestinatario || correoDestinatario || 'Registro sin nombre';

    // Actualizar elementos del encabezado - CORREGIDO para mostrar el ID
    const modalTitle = document.querySelector('#modalDetalleLista .modal-title');
    const listaDescElement = document.getElementById('lista-desc-modal');

    if (modalTitle) modalTitle.textContent = `Registro ID: ${listaId}`;
    if (listaDescElement) listaDescElement.textContent = nombreMostrar;

    // También actualizar el h5 dentro de lista-info
    const listaInfoTitle = document.querySelector('#modalDetalleLista .lista-info h5');
    if (listaInfoTitle) listaInfoTitle.textContent = `Registro ID: ${listaId}`;

    // Mapeo de elementos a actualizar
    const elements = {
        'det-id-badge': listaId,
        'det-proyecto': proyectoDesc || 'No especificado',
        'det-estado-envio': estadoEnvioDesc || 'No especificado',
        'det-fecha-envio': fechaEnvio || 'No especificado',
        'det-ip-envio': ipEnvio || 'No especificado',
        'det-email-envio': emailEnvio || 'No especificado',
        'det-correo-destinatario': correoDestinatario || 'No especificado',
        'det-nombre-destinatario': nombreDestinatario || 'No especificado',
        'det-fecha-apertura': fechaApertura || 'No especificado',
        'det-url-formulario': urlFormulario || 'No especificado',
        'det-fecha-aceptacion': fechaAceptacion || 'No especificado',
        'det-identificacion': identificacion || 'No especificado',
        'det-ip': ip || 'No especificado',
        'det-os': os || 'No especificado',
        'det-browser': browser || 'No especificado',
        'det-respuesta': respuesta || 'No especificado',
        'det-fecha-anterior': fechaAnterior || 'No especificado',
        'det-correo-cc': correoCc || 'No especificado'
    };

    // Actualizar cada elemento
    Object.keys(elements).forEach(id => {
        const element = document.getElementById(id);
        if (element) {
            if (id.includes('fecha') && elements[id] !== 'No especificado') {
                element.innerHTML = `<span class="date-value">${elements[id]}</span>`;
            } else if ((id === 'det-proyecto' || id === 'det-estado-envio') && elements[id] !== 'No especificado') {
                element.innerHTML = `<span class="badge-custom">${elements[id]}</span>`;
            } else if (id === 'det-respuesta' && elements[id] !== 'No especificado') {
                element.innerHTML = `<span class="status-badge" style="background: #d4edda; color: #155724;">${elements[id]}</span>`;
            } else if (id === 'det-id-badge') {
                element.innerHTML = `<span class="badge-custom">${elements[id]}</span>`;
            } else {
                element.textContent = elements[id];
            }
        }
    });

    // Configurar el botón de editar
    const btnEditar = document.getElementById('btn-editar-modal');
    if (btnEditar) {
        btnEditar.href = `/Tmailscopiau/lista/editar/${listaId}`;
    }

    // Configurar botón de copiar información
    const btnCopiar = document.getElementById('btn-copiar-info');
    if (btnCopiar) {
        btnCopiar.onclick = function () {
            const info = `
Registro de Envío - ID: ${listaId}
==============================
PROYECTO: ${proyectoDesc}
ESTADO ENVÍO: ${estadoEnvioDesc}
FECHA ENVÍO: ${fechaEnvio}
IP ENVÍO: ${ipEnvio}
EMAIL ENVÍO: ${emailEnvio}
DESTINATARIO: ${correoDestinatario}
NOMBRE DESTINATARIO: ${nombreDestinatario}
FECHA APERTURA: ${fechaApertura}
URL FORMULARIO: ${urlFormulario}
FECHA ACEPTACIÓN: ${fechaAceptacion}
IDENTIFICACIÓN: ${identificacion}
IP: ${ip}
SISTEMA OPERATIVO: ${os}
NAVEGADOR: ${browser}
RESPUESTA: ${respuesta}
FECHA ANTERIOR: ${fechaAnterior}
CORREO CC: ${correoCc}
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

// ============================================
// FUNCIONES PARA EL MODAL DE ENVÍO MASIVO
// ============================================

// Función para inicializar el modal de envío masivo
function inicializarModalEnvioMasivo() {
    const modal = document.getElementById('envioMasivoModal');

    // Si no existe el modal, salir
    if (!modal) return;

    const contadorElement = document.getElementById('contador-registros');
    const contadorElement2 = document.getElementById('contador-registros-2');
    const btnIniciarEnvio = document.getElementById('btn-iniciar-envio');
    const btnEnvioText = document.getElementById('btn-envio-text');
    const btnLimpiarFiltros = document.getElementById('btn-limpiar-filtros');
    const filtros = document.querySelectorAll('.filtro-masivo');

    // Función para actualizar el contador
    async function actualizarContador() {
        try {
            // Obtener valores de los filtros
            const proyectoId = document.getElementById('filtro-proyecto').value;
            const estadoEnvioId = document.getElementById('filtro-estado').value;
            const respuesta = document.getElementById('filtro-respuesta').value;
            const fechaDesde = document.getElementById('filtro-fecha-desde').value;
            const fechaHasta = document.getElementById('filtro-fecha-hasta').value;

            // Construir URL con parámetros
            const params = new URLSearchParams();
            if (proyectoId) params.append('proyecto_id', proyectoId);
            if (estadoEnvioId) params.append('estado_envio_id', estadoEnvioId);
            if (respuesta) params.append('respuesta', respuesta);
            if (fechaDesde) params.append('fecha_desde', fechaDesde);
            if (fechaHasta) params.append('fecha_hasta', fechaHasta);

            // Obtener la URL desde el atributo data del modal
            const countUrl = modal.dataset.countUrl;

            if (!countUrl) {
                console.error('URL para contar registros no definida en data-count-url');
                return;
            }

            // Realizar petición
            const response = await fetch(`${countUrl}?${params.toString()}`);
            const data = await response.json();

            if (data.success) {
                // Actualizar ambos contadores
                contadorElement.textContent = data.count;
                contadorElement2.textContent = data.count;

                // Cambiar color según la cantidad
                if (data.count === 0) {
                    contadorElement.className = 'badge bg-secondary fs-5';
                    btnIniciarEnvio.disabled = true;
                } else if (data.count < 10) {
                    contadorElement.className = 'badge bg-success fs-5';
                    btnIniciarEnvio.disabled = false;
                } else if (data.count < 50) {
                    contadorElement.className = 'badge bg-primary fs-5';
                    btnIniciarEnvio.disabled = false;
                } else {
                    contadorElement.className = 'badge bg-warning fs-5';
                    btnIniciarEnvio.disabled = false;
                }

                // Animación del contador
                contadorElement.style.transform = 'scale(1.2)';
                setTimeout(() => {
                    contadorElement.style.transform = 'scale(1)';
                }, 200);
            }
        } catch (error) {
            console.error('Error al actualizar contador:', error);
            contadorElement.textContent = 'Error';
            contadorElement.className = 'badge bg-danger fs-5';
        }
    }

    // Actualizar contador cuando cambie cualquier filtro
    filtros.forEach(filtro => {
        filtro.addEventListener('change', actualizarContador);
    });

    // Limpiar filtros
    if (btnLimpiarFiltros) {
        btnLimpiarFiltros.addEventListener('click', function () {
            filtros.forEach(filtro => {
                filtro.value = '';
            });
            actualizarContador();
        });
    }

    // Actualizar contador al abrir el modal
    modal.addEventListener('shown.bs.modal', function () {
        actualizarContador();
    });

    // Manejar envío masivo
    if (btnIniciarEnvio) {
        btnIniciarEnvio.addEventListener('click', async function () {
            const form = document.getElementById('form-envio-masivo');

            // Validar formulario
            if (!form.checkValidity()) {
                form.reportValidity();
                return;
            }

            // Confirmar acción
            const count = contadorElement.textContent;
            if (!confirm(`¿Está seguro de enviar correos a ${count} destinatarios? Esta acción puede tardar varios minutos.`)) {
                return;
            }

            // Deshabilitar botón y mostrar loading
            btnIniciarEnvio.disabled = true;
            btnEnvioText.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Enviando...';

            try {
                // Obtener valores de filtros
                const formData = new FormData(form);

                // Realizar petición al servidor
                const response = await fetch('/Tmailscopiau/lista/enviar_masivo', {
                    method: 'POST',
                    body: formData
                });

                if (response.ok) {
                    // Redirigir a la lista (Flask manejará el mensaje de éxito/error)
                    window.location.href = '/Tmailscopiau/lista/';
                } else {
                    alert('Ocurrió un error durante el envío. Por favor intente nuevamente.');
                    btnIniciarEnvio.disabled = false;
                    btnEnvioText.textContent = 'Iniciar Envío Masivo';
                }
            } catch (error) {
                console.error('Error en envío masivo:', error);
                alert('Ocurrió un error durante el envío. Por favor intente nuevamente.');
                btnIniciarEnvio.disabled = false;
                btnEnvioText.textContent = 'Iniciar Envío Masivo';
            }
        });
    }

    // Transición suave para el contador
    if (contadorElement) {
        contadorElement.style.transition = 'all 0.3s ease';
    }
}

// ============================================
// FUNCIONES PARA ORDENACIÓN DE COLUMNAS
// ============================================

function inicializarOrdenacionColumnas() {
    const sortableHeaders = document.querySelectorAll('.sortable');

    sortableHeaders.forEach(header => {
        header.addEventListener('click', function () {
            const column = this.dataset.column;
            const urlParams = new URLSearchParams(window.location.search);
            const currentOrderBy = urlParams.get('order_by');
            const currentOrderDir = urlParams.get('order_dir');

            let newOrderDir = 'asc';
            if (column === currentOrderBy) {
                newOrderDir = currentOrderDir === 'asc' ? 'desc' : 'asc';
            }

            const url = new URL(window.location.href);
            url.searchParams.set('order_by', column);
            url.searchParams.set('order_dir', newOrderDir);

            window.location.href = url.toString();
        });
    });
}

// ============================================
// FUNCIONES PARA AUTO-OCULTAR ALERTAS
// ============================================

function inicializarAutoCierreAlertas() {
    const alerts = document.querySelectorAll('.alert:not(.alert-warning):not(.alert-info)');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
}

// ============================================
// INICIALIZACIÓN DEL MODAL DE DETALLES
// ============================================

function inicializarModalDetallesLista() {
    // Verificar si el modal ya existe
    let modalElement = document.getElementById('modalDetalleLista');

    // Crear el modal si no existe
    if (!modalElement) {
        console.log('Creando modal dinámicamente');
        const modalHTML = `
            <div class="modal fade" id="modalDetalleLista" tabindex="-1" aria-hidden="true">
                <div class="modal-dialog modal-lg">
                    <div class="modal-content">
                        <div class="modal-header">
                            <h5 class="modal-title">Registro ID: </h5>
                            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                        </div>
                        <div class="modal-body">
                            <div class="lista-header">
                                <div class="lista-icon">
                                    <i class="bi bi-envelope"></i>
                                </div>
                                <div class="lista-info">
                                    <h5>Registro de Envío</h5>
                                    <p id="lista-desc-modal">Detalles completos del registro</p>
                                </div>
                            </div>

                            <div class="info-grid">
                                <!-- Información General -->
                                <div class="info-card">
                                    <div class="info-card-header">
                                        <i class="bi bi-info-circle text-primary"></i>
                                        <h6>Información General</h6>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Proyecto:</div>
                                        <div class="info-value" id="det-proyecto"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Estado Envío:</div>
                                        <div class="info-value" id="det-estado-envio"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Fecha Envío:</div>
                                        <div class="info-value" id="det-fecha-envio"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Respuesta:</div>
                                        <div class="info-value" id="det-respuesta"></div>
                                    </div>
                                </div>

                                <!-- Información de Envío -->
                                <div class="info-card">
                                    <div class="info-card-header">
                                        <i class="bi bi-send text-success"></i>
                                        <h6>Datos de Envío</h6>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">IP Envío:</div>
                                        <div class="info-value" id="det-ip-envio"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Email Envío:</div>
                                        <div class="info-value" id="det-email-envio"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Correo CC:</div>
                                        <div class="info-value" id="det-correo-cc"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">URL Formulario:</div>
                                        <div class="info-value" id="det-url-formulario"></div>
                                    </div>
                                </div>

                                <!-- Información Destinatario -->
                                <div class="info-card">
                                    <div class="info-card-header">
                                        <i class="bi bi-person text-warning"></i>
                                        <h6>Destinatario</h6>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Correo:</div>
                                        <div class="info-value" id="det-correo-destinatario"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Nombre:</div>
                                        <div class="info-value" id="det-nombre-destinatario"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Identificación:</div>
                                        <div class="info-value" id="det-identificacion"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Fecha Apertura:</div>
                                        <div class="info-value" id="det-fecha-apertura"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Fecha Aceptación:</div>
                                        <div class="info-value" id="det-fecha-aceptacion"></div>
                                    </div>
                                </div>

                                <!-- Información Técnica -->
                                <div class="info-card">
                                    <div class="info-card-header">
                                        <i class="bi bi-pc text-info"></i>
                                        <h6>Información Técnica</h6>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">IP:</div>
                                        <div class="info-value" id="det-ip"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Sistema Operativo:</div>
                                        <div class="info-value" id="det-os"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Navegador:</div>
                                        <div class="info-value" id="det-browser"></div>
                                    </div>
                                    <div class="info-item">
                                        <div class="info-label">Fecha Anterior:</div>
                                        <div class="info-value" id="det-fecha-anterior"></div>
                                    </div>
                                </div>
                            </div>

                            <!-- Botón de acción -->
                            <div class="d-grid mt-3">
                                <a href="#" id="btn-editar-modal" class="btn btn-primary btn-lg">
                                    <i class="bi bi-pencil-square me-2"></i>Editar este Registro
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
        modalElement = document.getElementById('modalDetalleLista');

        // Mejorar el modal recién creado
        if (modalElement) {
            mejorarModal(modalElement);
        }
    } else {
        console.log('Modal ya existe, mejorándolo');
        mejorarModal(modalElement);
    }

    // Funcionalidad para mostrar detalles al hacer clic en la fila
    const filas = document.querySelectorAll('.fila-lista');
    console.log(`Encontradas ${filas.length} filas con clase fila-lista`);

    filas.forEach(fila => {
        fila.addEventListener('click', function (e) {
            console.log('Clic en fila');

            // Si haces clic en un botón o enlace dentro de la fila, no abrir el modal
            if (e.target.closest('button') || e.target.closest('a')) {
                console.log('Clic en botón/enlace, ignorando');
                return;
            }

            // Extraer los datos del dataset del TR
            const listaId = this.dataset.id || 'N/A';
            const proyectoDesc = this.dataset.proyecto || 'No especificado';
            const estadoEnvioDesc = this.dataset.estado || 'No especificado';
            const fechaEnvio = this.dataset.fecha_envio || 'No especificado';
            const correoDestinatario = this.dataset.correo || 'No especificado';
            const nombreDestinatario = this.dataset.nombre || 'No especificado';
            const respuesta = this.dataset.respuesta || 'No especificado';

            // Obtener otros datos del dataset
            const otrosDatos = {
                ip_envio: this.dataset.ip_envio || 'No especificado',
                email_envio: this.dataset.email_envio || 'No especificado',
                fecha_apertura: this.dataset.fecha_apertura || 'No especificado',
                url_formulario: this.dataset.url_formulario || 'No especificado',
                fecha_aceptacion: this.dataset.fecha_aceptacion || 'No especificado',
                identificacion: this.dataset.identificacion || 'No especificado',
                ip: this.dataset.ip || 'No especificado',
                os: this.dataset.os || 'No especificado',
                browser: this.dataset.browser || 'No especificado',
                fecha_anterior: this.dataset.fecha_anterior || 'No especificado',
                correo_cc: this.dataset.correo_cc || 'No especificado'
            };

            console.log('Datos extraídos:', {
                listaId, proyectoDesc, estadoEnvioDesc, fechaEnvio, correoDestinatario
            });

            // Actualizar el modal con todos los datos
            actualizarModalLista(
                listaId,
                proyectoDesc,
                estadoEnvioDesc,
                fechaEnvio,
                otrosDatos.ip_envio,
                otrosDatos.email_envio,
                correoDestinatario,
                nombreDestinatario,
                otrosDatos.fecha_apertura,
                otrosDatos.url_formulario,
                otrosDatos.fecha_aceptacion,
                otrosDatos.identificacion,
                otrosDatos.ip,
                otrosDatos.os,
                otrosDatos.browser,
                respuesta,
                otrosDatos.fecha_anterior,
                otrosDatos.correo_cc
            );

            // Mostrar el modal
            const modal = new bootstrap.Modal(modalElement);
            modal.show();

            console.log('Modal mostrado');
        });
    });

    console.log('Event listeners configurados');
}

// ============================================
// INICIALIZACIÓN PRINCIPAL
// ============================================

document.addEventListener('DOMContentLoaded', function () {
    console.log('em_listas.js cargado correctamente');

    // Inicializar tooltips de Bootstrap
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Inicializar funciones
    inicializarAutoCierreAlertas();
    inicializarModalDetallesLista();
    inicializarModalEnvioMasivo();
    inicializarOrdenacionColumnas();
});