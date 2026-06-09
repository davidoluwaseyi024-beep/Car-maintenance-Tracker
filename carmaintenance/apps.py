"""
App configuration for carmaintenance application.
"""

from django.apps import AppConfig


class CarMaintenanceConfig(AppConfig):
    """Configuration class for carmaintenance app."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'carmaintenance'
    verbose_name = 'Car Maintenance'

    def ready(self):
        """App initialization."""
        pass