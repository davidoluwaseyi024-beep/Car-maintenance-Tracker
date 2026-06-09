/* ========================================
   Car Maintenance App - Main JavaScript
   ======================================== */

// Document Ready
document.addEventListener('DOMContentLoaded', function() {
    initializeValidation();
    initializeDatePickers();
    initializeDeleteConfirmation();
    initializeNumberFormatting();
});

/* ========================================
   Form Validation
   ======================================== */

function initializeValidation() {
    // Bootstrap form validation
    const forms = document.querySelectorAll('.needs-validation');

    Array.from(forms).forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });
}

/* ========================================
   Date Picker Initialization
   ======================================== */

function initializeDatePickers() {
    const dateInputs = document.querySelectorAll('input[type="date"]');

    dateInputs.forEach(input => {
        if (input.value) {
            input.className += ' is-filled';
        }

        input.addEventListener('change', function() {
            if (this.value) {
                this.classList.add('is-filled');
            } else {
                this.classList.remove('is-filled');
            }
        });
    });
}

/* ========================================
   Delete Confirmation
   ======================================== */

function initializeDeleteConfirmation() {
    const deleteButtons = document.querySelectorAll('a[href*="/delete/"]');

    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });
}

/* ========================================
   Number Formatting
   ======================================== */

function initializeNumberFormatting() {
    const numberInputs = document.querySelectorAll('input[type="number"]');

    numberInputs.forEach(input => {
        input.addEventListener('change', function() {
            if (input.name.includes('cost') || input.name.includes('price')) {
                this.value = parseFloat(this.value).toFixed(2);
            }
        });
    });
}

/* ========================================
   Format Currency Display
   ======================================== */

function formatCurrency(value) {
    return new Intl.NumberFormat('en-NG', {
        style: 'currency',
        currency: 'NGN'
    }).format(value);
}

/* ========================================
   Format Date Display
   ======================================== */

function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

/* ========================================
   Show/Hide Spinner
   ======================================== */

function showSpinner() {
    const spinner = document.getElementById('spinner');
    if (spinner) {
        spinner.style.display = 'block';
    }
}

function hideSpinner() {
    const spinner = document.getElementById('spinner');
    if (spinner) {
        spinner.style.display = 'none';
    }
}

/* ========================================
   Show Toast Notification
   ======================================== */

function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} alert-dismissible fade show`;
    toast.role = 'alert';
    toast.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;

    const container = document.querySelector('main.main-content');
    if (container) {
        container.insertBefore(toast, container.firstChild);

        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            toast.remove();
        }, 5000);
    }
}

/* ========================================
   Filter Table by Column
   ======================================== */

function filterTable(searchValue, columnIndex = 0) {
    const table = document.querySelector('.table');
    if (!table) return;

    const rows = table.querySelectorAll('tbody tr');
    const searchLower = searchValue.toLowerCase();

    rows.forEach(row => {
        const cell = row.cells[columnIndex];
        if (cell && cell.textContent.toLowerCase().includes(searchLower)) {
            row.style.display = '';
        } else {
            row.style.display = 'none';
        }
    });
}

/* ========================================
   Sort Table by Column
   ======================================== */

function sortTable(columnIndex) {
    const table = document.querySelector('.table');
    if (!table) return;

    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));

    rows.sort((a, b) => {
        const aValue = a.cells[columnIndex].textContent.trim();
        const bValue = b.cells[columnIndex].textContent.trim();

        // Try to sort as numbers
        const aNum = parseFloat(aValue);
        const bNum = parseFloat(bValue);

        if (!isNaN(aNum) && !isNaN(bNum)) {
            return aNum - bNum;
        }

        // Sort as strings
        return aValue.localeCompare(bValue);
    });

    rows.forEach(row => tbody.appendChild(row));
}

/* ========================================
   Export Table to CSV
   ======================================== */

function exportTableToCSV(filename = 'export.csv') {
    const table = document.querySelector('.table');
    if (!table) return;

    let csv = [];

    // Get headers
    const headers = Array.from(table.querySelectorAll('thead th'))
        .map(th => th.textContent.trim());
    csv.push(headers.join(','));

    // Get rows
    const rows = table.querySelectorAll('tbody tr');
    rows.forEach(row => {
        const rowData = Array.from(row.cells)
            .map(cell => {
                let value = cell.textContent.trim();
                // Escape quotes and wrap in quotes if contains comma
                if (value.includes(',')) {
                    value = `"${value.replace(/"/g, '""')}"`;
                }
                return value;
            });
        csv.push(rowData.join(','));
    });

    // Create blob and download
    const csvContent = 'data:text/csv;charset=utf-8,' + encodeURIComponent(csv.join('\n'));
    const link = document.createElement('a');
    link.setAttribute('href', csvContent);
    link.setAttribute('download', filename);
    link.click();
}

/* ========================================
   Print Page
   ======================================== */

function printPage() {
    window.print();
}

/* ========================================
   Keyboard Shortcuts
   ======================================== */

document.addEventListener('keydown', function(e) {
    // Ctrl+S or Cmd+S - Submit form
    if ((e.ctrlKey || e.metaKey) && e.key === 's') {
        e.preventDefault();
        const form = document.querySelector('form');
        if (form) {
            form.submit();
        }
    }

    // Escape - Close alerts
    if (e.key === 'Escape') {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            alert.style.display = 'none';
        });
    }
});

/* ========================================
   Smooth Scrolling
   ======================================== */

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

/* ========================================
   Auto-save Form Drafts (Optional)
   ======================================== */

function enableFormAutoSave(formId, storageKey) {
    const form = document.getElementById(formId);
    if (!form) return;

    // Load saved data
    const savedData = localStorage.getItem(storageKey);
    if (savedData) {
        const data = JSON.parse(savedData);
        Object.keys(data).forEach(key => {
            const field = form.elements[key];
            if (field) {
                field.value = data[key];
            }
        });
    }

    // Save on input
    form.addEventListener('input', function() {
        const formData = new FormData(form);
        const data = {};
        formData.forEach((value, key) => {
            data[key] = value;
        });
        localStorage.setItem(storageKey, JSON.stringify(data));
    });

    // Clear on submit
    form.addEventListener('submit', function() {
        localStorage.removeItem(storageKey);
    });
}

/* ========================================
   Utility Functions
   ======================================== */

// Debounce function for search
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Get element by ID
function getElement(id) {
    return document.getElementById(id);
}

// Add class to element
function addClass(element, className) {
    element.classList.add(className);
}

// Remove class from element
function removeClass(element, className) {
    element.classList.remove(className);
}

// Toggle class
function toggleClass(element, className) {
    element.classList.toggle(className);
}

// Check if element has class
function hasClass(element, className) {
    return element.classList.contains(className);
}

// Console log with prefix
function log(message) {
    console.log('[Car Maintenance App]', message);
}

// Console error with prefix
function logError(message) {
    console.error('[Car Maintenance App Error]', message);
}

// Export functions for use in console
window.CarMaintenanceApp = {
    filterTable,
    sortTable,
    exportTableToCSV,
    printPage,
    showToast,
    formatCurrency,
    formatDate,
    debounce,
    log,
    logError
};

log('App initialized successfully!');