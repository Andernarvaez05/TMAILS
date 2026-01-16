document.addEventListener('DOMContentLoaded', function () {
    // Remover cualquier atributo que cause tooltips en los encabezados
    document.querySelectorAll('thead th').forEach(th => {
        th.removeAttribute('title');
        th.removeAttribute('data-bs-toggle');
        th.removeAttribute('data-bs-placement');
        th.removeAttribute('data-original-title');
    });

    const checkAll = document.getElementById('checkAll');
    const rowCheckboxes = document.querySelectorAll('.row-checkbox');
    const selectionCounter = document.getElementById('selectionCounter');
    const selectedCount = document.getElementById('selectedCount');
    const btnClearSelection = document.getElementById('btnClearSelection');
    const btnEnviarRegistros = document.getElementById('btnEnviarRegistros');
    const modalElement = document.getElementById('modalSeleccionarProyecto');
    const modalSeleccionarProyecto = modalElement ? new bootstrap.Modal(modalElement) : null;
    const modalSelectedCount = document.getElementById('modalSelectedCount');
    const btnConfirmarAsignacion = document.getElementById('btnConfirmarAsignacion');
    const selectProyecto = document.getElementById('selectProyecto');

    // Función para obtener registros seleccionados
    function getSelectedRegistros() {
        const checkedBoxes = document.querySelectorAll('.row-checkbox:checked');
        return Array.from(checkedBoxes).map(cb => cb.value);
    }

    // Función para actualizar el contador y estado de la selección
    function updateSelectionState() {
        const checkedBoxes = document.querySelectorAll('.row-checkbox:checked');
        const count = checkedBoxes.length;

        if (selectedCount) selectedCount.textContent = count;
        if (modalSelectedCount) modalSelectedCount.textContent = count;

        if (selectionCounter) {
            selectionCounter.style.display = count > 0 ? 'block' : 'none';
        }

        // Actualizar estado del checkbox "Seleccionar todos"
        if (checkAll) {
            checkAll.checked = count > 0 && count === rowCheckboxes.length;
            checkAll.indeterminate = count > 0 && count < rowCheckboxes.length;
        }

        // Actualizar filas seleccionadas visualmente
        rowCheckboxes.forEach(checkbox => {
            const row = checkbox.closest('tr');
            if (checkbox.checked) {
                row.classList.add('selected');
            } else {
                row.classList.remove('selected');
            }
        });
    }

    // Seleccionar/deseleccionar todos
    if (checkAll) {
        checkAll.addEventListener('change', function () {
            rowCheckboxes.forEach(checkbox => {
                checkbox.checked = this.checked;
            });
            updateSelectionState();
        });
    }

    // Manejar checkboxes individuales
    rowCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', updateSelectionState);
    });

    // Limpiar selección
    if (btnClearSelection) {
        btnClearSelection.addEventListener('click', function () {
            rowCheckboxes.forEach(checkbox => {
                checkbox.checked = false;
            });
            if (checkAll) checkAll.checked = false;
            updateSelectionState();
        });
    }

    // Botón Enviar - Mostrar modal
    if (btnEnviarRegistros) {
        btnEnviarRegistros.addEventListener('click', function () {
            const selectedRegistros = getSelectedRegistros();

            if (selectedRegistros.length === 0) {
                // Mostrar alerta si no hay registros seleccionados
                Swal.fire({
                    icon: 'warning',
                    title: 'Atención',
                    text: 'No hay registros seleccionados',
                    confirmButtonText: 'Entendido',
                    confirmButtonColor: '#0d6efd'
                });
                return;
            }

            // Actualizar contador en el modal
            if (modalSelectedCount) {
                modalSelectedCount.textContent = selectedRegistros.length;
            }

            // Resetear el select
            if (selectProyecto) {
                selectProyecto.value = '';
            }

            // Mostrar modal
            if (modalSeleccionarProyecto) {
                modalSeleccionarProyecto.show();
            }
        });
    }

    // Confirmar asignación
    if (btnConfirmarAsignacion) {
        btnConfirmarAsignacion.addEventListener('click', async function () {
            const selectedRegistros = getSelectedRegistros();
            const proyectoId = selectProyecto ? selectProyecto.value : null;

            if (!proyectoId) {
                Swal.fire({
                    icon: 'warning',
                    title: 'Atención',
                    text: 'Debe seleccionar un proyecto',
                    confirmButtonText: 'Entendido',
                    confirmButtonColor: '#0d6efd'
                });
                return;
            }

            // Validar si se seleccionó actualización automática
            const actualizacionAutomatica = document.getElementById('checkActualizacionAutomatica')?.checked || false;

            if (actualizacionAutomatica) {
                // Mostrar confirmación con SweetAlert2
                const confirmResult = await Swal.fire({
                    title: '¿Está seguro?',
                    html: `<div class="text-start">
                            <p class="mb-2">Está a punto de insertar <strong>TODOS</strong> los registros de la tabla sl_clientes_emails a la lista de envíos.</p>
                            <p class="mb-2">Esta acción puede insertar una gran cantidad de registros.</p>
                            <p class="mb-0"><strong>¿Desea continuar?</strong></p>
                          </div>`,
                    icon: 'warning',
                    showCancelButton: true,
                    confirmButtonColor: '#198754',
                    cancelButtonColor: '#6c757d',
                    confirmButtonText: 'Sí, continuar',
                    cancelButtonText: 'Cancelar',
                    customClass: {
                        popup: 'swal-wide'
                    }
                });

                if (!confirmResult.isConfirmed) {
                    return; // Usuario canceló, no hacer nada
                }
            }

            // Obtener la URL desde el atributo data
            const url = btnConfirmarAsignacion.getAttribute('data-url');
            if (!url) {
                console.error('URL no configurada en el botón');
                return;
            }

            try {
                const response = await fetch(url, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        registros_ids: selectedRegistros,
                        proyecto_id: proyectoId,
                        seleccionar_generales: document.getElementById('checkSeleccionarGenerales')?.checked || false,
                        seleccionar_masivos: document.getElementById('checkSeleccionarMasivos')?.checked || false,
                        actualizacion_automatica: document.getElementById('checkActualizacionAutomatica')?.checked || false
                    })
                });

                const data = await response.json();

                if (data.success) {
                    if (modalSeleccionarProyecto) {
                        modalSeleccionarProyecto.hide();
                    }

                    Swal.fire({
                        icon: 'success',
                        title: 'Éxito',
                        text: data.message,
                        confirmButtonText: 'Aceptar',
                        confirmButtonColor: '#198754'
                    }).then(() => {
                        // Limpiar selección
                        rowCheckboxes.forEach(checkbox => {
                            checkbox.checked = false;
                        });
                        if (checkAll) checkAll.checked = false;
                        updateSelectionState();
                    });
                } else {
                    Swal.fire({
                        icon: 'error',
                        title: 'Error',
                        text: data.message,
                        confirmButtonText: 'Aceptar',
                        confirmButtonColor: '#dc3545'
                    });
                }
            } catch (error) {
                console.error('Error:', error);
                Swal.fire({
                    icon: 'error',
                    title: 'Error',
                    text: 'Ocurrió un error al asignar el proyecto',
                    confirmButtonText: 'Aceptar',
                    confirmButtonColor: '#dc3545'
                });
            }
        });
    }

    // Ordenamiento de columnas
    const sortableHeaders = document.querySelectorAll('.sortable');

    // Obtener parámetros de ordenamiento desde los atributos data
    const sortData = document.getElementById('sortData');
    const currentSortBy = sortData ? sortData.getAttribute('data-sort-by') : '';
    const currentSortOrder = sortData ? sortData.getAttribute('data-sort-order') : '';

    // Marcar la columna actualmente ordenada
    sortableHeaders.forEach(header => {
        const column = header.dataset.column;
        if (column === currentSortBy) {
            header.classList.add('sort-' + currentSortOrder);
        }
    });

    sortableHeaders.forEach(header => {
        header.addEventListener('click', function () {
            const column = this.dataset.column;
            let newOrder = 'asc';

            // Si ya está ordenado por esta columna, alternar el orden
            if (column === currentSortBy) {
                newOrder = currentSortOrder === 'asc' ? 'desc' : 'asc';
            }

            // Construir la URL con los parámetros actuales
            const url = new URL(window.location.href);
            url.searchParams.set('sort_by', column);
            url.searchParams.set('sort_order', newOrder);

            window.location.href = url.toString();
        });
    });

    // Inicializar estado de selección al cargar (ocultar si no hay selección)
    updateSelectionState();
});