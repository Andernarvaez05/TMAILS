document.addEventListener('DOMContentLoaded', function() {
    const searchInput = document.getElementById('globalSearchInput');
    const searchButton = document.getElementById('globalSearchButton');
    const clearButton = document.getElementById('clearSearchButton');
    const resultsCount = document.getElementById('searchResultsCount');
    
    let currentMatches = [];
    let currentIndex = -1;
    let hiddenRows = [];
    
    function performSearch() {
        const searchTerm = searchInput.value.trim().toLowerCase();
        
        if (searchTerm === '') {
            clearSearch();
            return;
        }
        
        clearSearch(false);
        
        // Buscar solo en tablas con ID 'dataTable' o clase 'table'
        const tables = document.querySelectorAll('#dataTable, .table');
        let matchCount = 0;
        
        tables.forEach(table => {
            const tbody = table.querySelector('tbody');
            if (!tbody) return;
            
            const rows = tbody.querySelectorAll('tr');
            
            rows.forEach(row => {
                let rowHasMatch = false;
                const cells = row.querySelectorAll('td');
                
                cells.forEach((cell, cellIndex) => {
                    // Saltar las celdas que contienen botones (generalmente las últimas columnas)
                    if (cell.querySelector('a.btn, button')) return;
                    
                    const cellText = cell.textContent.trim().toLowerCase();
                    
                    if (cellText.includes(searchTerm)) {
                        rowHasMatch = true;
                        
                        // Resaltar el texto encontrado
                        const originalText = cell.textContent;
                        const regex = new RegExp(`(${escapeRegExp(searchInput.value.trim())})`, 'gi');
                        const highlightedText = originalText.replace(regex, '<span class="bg-warning text-dark search-highlight">$1</span>');
                        cell.innerHTML = highlightedText;
                        
                        matchCount++;
                        
                        // Agregar a matches para navegación
                        const highlights = cell.querySelectorAll('.search-highlight');
                        highlights.forEach(highlight => {
                            currentMatches.push({
                                element: highlight,
                                row: row
                            });
                        });
                    }
                });
                
                // Ocultar filas que no tienen coincidencias
                if (!rowHasMatch) {
                    row.style.display = 'none';
                    hiddenRows.push(row);
                } else {
                    row.style.display = '';
                }
            });
        });
        
        // Actualizar contador y mostrar botones
        if (matchCount > 0) {
            resultsCount.textContent = `${matchCount} resultado(s) encontrado(s)`;
            resultsCount.classList.remove('d-none');
            clearButton.classList.remove('d-none');
            
            if (currentMatches.length > 0) {
                navigateToMatch(0);
            }
        } else {
            resultsCount.textContent = 'No se encontraron resultados';
            resultsCount.classList.remove('d-none');
            clearButton.classList.remove('d-none');
        }
    }
    
    function escapeRegExp(string) {
        return string.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    }
    
    function clearSearch(resetInput = true) {
        // Limpiar highlights
        document.querySelectorAll('.search-highlight').forEach(highlight => {
            const parent = highlight.parentNode;
            parent.replaceChild(document.createTextNode(highlight.textContent), highlight);
            parent.normalize();
        });
        
        // Mostrar todas las filas ocultas
        hiddenRows.forEach(row => {
            row.style.display = '';
        });
        
        // Restablecer arrays
        currentMatches = [];
        hiddenRows = [];
        currentIndex = -1;
        
        // Ocultar controles
        resultsCount.classList.add('d-none');
        clearButton.classList.add('d-none');
        
        if (resetInput) {
            searchInput.value = '';
        }
    }
    
    function navigateToMatch(index) {
        if (currentMatches.length === 0) return;
        
        // Validar índice
        if (index < 0) index = currentMatches.length - 1;
        if (index >= currentMatches.length) index = 0;
        
        currentIndex = index;
        
        // Quitar highlight activo de todos los elementos
        currentMatches.forEach(match => {
            match.element.classList.remove('bg-danger', 'text-white');
            match.element.classList.add('bg-warning', 'text-dark');
        });
        
        // Resaltar el match activo
        const activeMatch = currentMatches[index];
        activeMatch.element.classList.remove('bg-warning', 'text-dark');
        activeMatch.element.classList.add('bg-danger', 'text-white');
        
        // Scroll al elemento
        activeMatch.element.scrollIntoView({ 
            behavior: 'smooth', 
            block: 'center',
            inline: 'nearest'
        });
        
        // Actualizar contador con posición actual
        resultsCount.textContent = `${index + 1} de ${currentMatches.length} resultado(s)`;
    }
    
    // Event Listeners
    searchButton.addEventListener('click', performSearch);
    clearButton.addEventListener('click', clearSearch);
    
    searchInput.addEventListener('keyup', function(e) {
        if (e.key === 'Enter') {
            if (e.shiftKey && currentMatches.length > 0) {
                navigateToMatch(currentIndex - 1);
            } else if (currentMatches.length > 0) {
                navigateToMatch(currentIndex + 1);
            } else {
                performSearch();
            }
        }
    });
    
    // Navegación con teclado
    document.addEventListener('keydown', function(e) {
        // Ctrl+F para enfocar la búsqueda
        if (e.ctrlKey && e.key === 'f') {
            e.preventDefault();
            searchInput.focus();
            searchInput.select();
        }
        
        // Navegación solo si hay resultados y el input no está enfocado
        if (currentMatches.length > 0 && document.activeElement !== searchInput) {
            if (e.key === 'F3') {
                e.preventDefault();
                if (e.shiftKey) {
                    navigateToMatch(currentIndex - 1);
                } else {
                    navigateToMatch(currentIndex + 1);
                }
            }
        }
    });
    
    // Limpiar búsqueda al cambiar de página
    window.addEventListener('beforeunload', function() {
        clearSearch();
    });
});