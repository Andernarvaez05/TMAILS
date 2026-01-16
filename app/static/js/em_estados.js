// Función para actualizar el contenido del modal
function actualizarModal(estadoId, descripcion) {
    // Actualizar elementos del modal
    const detId = document.getElementById('det-id');
    const detDescripcion = document.getElementById('det-descripcion');
    
    if (detId) {
        detId.textContent = estadoId || 'N/A';
    }
    
    if (detDescripcion) {
        detDescripcion.textContent = descripcion || 'N/A';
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

    // Obtener el modal
    const modalElement = document.getElementById('modalDetalleEstado');

    // Funcionalidad para mostrar detalles al hacer clic en la fila
    const filas = document.querySelectorAll('.fila-estado');

    filas.forEach(fila => {
        fila.addEventListener('click', function (e) {
            // Si haces clic en un botón o enlace dentro de la fila, no abrir el modal
            if (e.target.closest('button') || e.target.closest('a')) {
                return;
            }

            // Extraer los datos del dataset del TR
            const estadoId = this.dataset.id || 'N/A';
            const descripcion = this.dataset.descripcion || 'N/A';

            // Actualizar los elementos del modal
            actualizarModal(estadoId, descripcion);

            // Mostrar el modal
            const modal = new bootstrap.Modal(modalElement);
            modal.show();
        });
    });
});