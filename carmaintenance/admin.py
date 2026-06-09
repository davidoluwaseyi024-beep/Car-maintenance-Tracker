"""
Django admin configuration for car maintenance app.
"""

from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Sum
from .models import Car, Maintenance


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    """Admin interface for Car model."""

    list_display = (
        'license_plate', 'make_model', 'year', 'owner_name',
        'fuel_type', 'current_mileage', 'is_active_display', 'created_at'
    )
    list_filter = (
        'fuel_type', 'is_active', 'year', 'created_at'
    )
    search_fields = (
        'license_plate', 'make', 'model', 'owner_name', 'vin'
    )
    readonly_fields = (
        'created_at', 'updated_at', 'total_maintenance_cost',
        'maintenance_count'
    )

    fieldsets = (
        ('Vehicle Information', {
            'fields': (
                'make', 'model', 'year', 'vin', 'color',
                'license_plate'
            )
        }),
        ('Owner Information', {
            'fields': (
                'owner_name', 'purchase_date'
            )
        }),
        ('Current Status', {
            'fields': (
                'current_mileage', 'fuel_type', 'is_active'
            )
        }),
        ('Additional Information', {
            'fields': ('description',)
        }),
        ('Statistics', {
            'fields': (
                'total_maintenance_cost', 'maintenance_count'
            ),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    ordering = ['-created_at']

    def make_model(self, obj):
        """Display make and model together."""
        return f"{obj.make} {obj.model}"
    make_model.short_description = 'Make & Model'

    def is_active_display(self, obj):
        """Display active status with color."""
        if obj.is_active:
            return format_html(
                '<span style="color: green;">✓ Active</span>'
            )
        return format_html(
            '<span style="color: red;">✗ Inactive</span>'
        )
    is_active_display.short_description = 'Status'

    def total_maintenance_cost(self, obj):
        """Calculate total maintenance cost."""
        total = obj.maintenance_set.aggregate(Sum('cost'))['cost__sum'] or 0
        return f"₦ {total:,.2f}"
    total_maintenance_cost.short_description = 'Total Maintenance Cost'

    def maintenance_count(self, obj):
        """Count maintenance records."""
        return obj.maintenance_set.count()
    maintenance_count.short_description = 'Maintenance Records'


@admin.register(Maintenance)
class MaintenanceAdmin(admin.ModelAdmin):
    """Admin interface for Maintenance model."""

    list_display = (
        'car', 'maintenance_type', 'date_performed', 'cost',
        'mileage', 'completed_status', 'next_due_date'
    )
    list_filter = (
        'maintenance_type', 'completed', 'date_performed',
        'created_at'
    )
    search_fields = (
        'car__license_plate', 'car__make', 'car__model',
        'description', 'service_provider'
    )
    readonly_fields = (
        'created_at', 'updated_at', 'is_due_status',
        'days_until_due'
    )

    fieldsets = (
        ('Vehicle & Type', {
            'fields': ('car', 'maintenance_type')
        }),
        ('Maintenance Details', {
            'fields': (
                'description', 'date_performed', 'cost',
                'mileage', 'service_provider'
            )
        }),
        ('Schedule', {
            'fields': (
                'next_due_date', 'next_due_mileage',
                'is_due_status', 'days_until_due'
            )
        }),
        ('Status', {
            'fields': ('completed', 'notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    ordering = ['-date_performed']

    def completed_status(self, obj):
        """Display completion status with color."""
        if obj.completed:
            return format_html(
                '<span style="color: green;">✓ Completed</span>'
            )
        return format_html(
            '<span style="color: orange;">⧗ Pending</span>'
        )
    completed_status.short_description = 'Status'

    def is_due_status(self, obj):
        """Check if maintenance is due."""
        if obj.is_due():
            return format_html(
                '<span style="color: red;">⚠ DUE</span>'
            )
        return format_html(
            '<span style="color: green;">OK</span>'
        )
    is_due_status.short_description = 'Due Status'

    def days_until_due(self, obj):
        """Display days until due."""
        days = obj.days_until_due()
        if days is None:
            return "—"
        if days < 0:
            return format_html(
                f'<span style="color: red;">{abs(days)} days overdue</span>'
            )
        return f"{days} days"
    days_until_due.short_description = 'Days Until Due'


# Customize admin site
admin.site.site_header = "Car Maintenance Administration"
admin.site.site_title = "Car Maintenance Admin"
admin.site.index_title = "Welcome to Car Maintenance Admin"