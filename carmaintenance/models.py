"""
Models for car maintenance tracking application.
"""

from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator


class Car(models.Model):
    """
    Model to store vehicle information.
    """
    FUEL_CHOICES = [
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('hybrid', 'Hybrid'),
        ('electric', 'Electric'),
        ('other', 'Other'),
    ]

    make = models.CharField(
        max_length=100,
        help_text="Car manufacturer (e.g., Toyota, Honda)"
    )
    model = models.CharField(
        max_length=100,
        help_text="Car model name"
    )
    year = models.IntegerField(
        validators=[
            MinValueValidator(1900),
            MaxValueValidator(timezone.now().year + 1)
        ]
    )
    license_plate = models.CharField(
        max_length=20,
        unique=True,
        help_text="Vehicle license/registration plate"
    )
    owner_name = models.CharField(
        max_length=150,
        help_text="Name of the car owner"
    )
    purchase_date = models.DateField(
        null=True,
        blank=True,
        help_text="Date when the car was purchased"
    )
    current_mileage = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        help_text="Current mileage in kilometers"
    )
    fuel_type = models.CharField(
        max_length=20,
        choices=FUEL_CHOICES,
        default='petrol'
    )
    color = models.CharField(
        max_length=50,
        blank=True,
        help_text="Car color"
    )
    vin = models.CharField(
        max_length=17,
        unique=True,
        blank=True,
        help_text="Vehicle Identification Number"
    )
    description = models.TextField(
        blank=True,
        help_text="Additional notes about the vehicle"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Is this vehicle currently in use?"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Car'
        verbose_name_plural = 'Cars'
        indexes = [
            models.Index(fields=['license_plate']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return f"{self.year} {self.make} {self.model} ({self.license_plate})"

    def get_upcoming_maintenance(self):
        """Get all pending maintenance tasks for this car."""
        return self.maintenance_set.filter(completed=False).order_by('next_due_date')

    def get_overdue_maintenance(self):
        """Get all overdue maintenance tasks."""
        from django.utils import timezone
        return self.maintenance_set.filter(
            completed=False,
            next_due_date__lt=timezone.now()
        )


class Maintenance(models.Model):
    """
    Model to track maintenance tasks and schedules.
    """
    MAINTENANCE_TYPE_CHOICES = [
        ('oil_change', 'Oil Change'),
        ('filter_replacement', 'Filter Replacement'),
        ('tire_rotation', 'Tire Rotation'),
        ('brake_service', 'Brake Service'),
        ('battery_check', 'Battery Check'),
        ('fluid_check', 'Fluid Check'),
        ('transmission_service', 'Transmission Service'),
        ('wheel_alignment', 'Wheel Alignment'),
        ('spark_plugs', 'Spark Plugs'),
        ('ac_service', 'AC Service'),
        ('engine_checkup', 'Engine Checkup'),
        ('suspension', 'Suspension Service'),
        ('other', 'Other'),
    ]

    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='maintenance_set'
    )
    maintenance_type = models.CharField(
        max_length=50,
        choices=MAINTENANCE_TYPE_CHOICES,
        help_text="Type of maintenance"
    )
    description = models.TextField(
        blank=True,
        help_text="Detailed description of the maintenance"
    )
    date_performed = models.DateField(
        default=timezone.now,
        help_text="Date when the maintenance was performed"
    )
    cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        help_text="Cost in currency"
    )
    mileage = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
        help_text="Mileage when maintenance was performed"
    )
    service_provider = models.CharField(
        max_length=150,
        blank=True,
        help_text="Name of the service provider/mechanic"
    )
    next_due_date = models.DateField(
        null=True,
        blank=True,
        help_text="Next scheduled maintenance date"
    )
    next_due_mileage = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
        help_text="Next scheduled maintenance mileage"
    )
    completed = models.BooleanField(
        default=False,
        help_text="Is this maintenance task completed?"
    )
    notes = models.TextField(
        blank=True,
        help_text="Additional notes"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date_performed']
        verbose_name = 'Maintenance Record'
        verbose_name_plural = 'Maintenance Records'
        indexes = [
            models.Index(fields=['car', '-date_performed']),
            models.Index(fields=['completed', 'next_due_date']),
        ]

    def __str__(self):
        return f"{self.car} - {self.get_maintenance_type_display()} ({self.date_performed})"

    def is_due(self):
        """Check if maintenance is due."""
        from django.utils import timezone
        if self.next_due_date and self.next_due_date <= timezone.now().date():
            return True
        return False

    def days_until_due(self):
        """Calculate days until maintenance is due."""
        from django.utils import timezone
        if self.next_due_date:
            delta = self.next_due_date - timezone.now().date()
            return delta.days
        return None