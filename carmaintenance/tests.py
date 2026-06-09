"""
Tests for car maintenance application.
"""

from django.test import TestCase
from .models import Car, Maintenance


class CarModelTest(TestCase):
    """Test Car model."""

    def setUp(self):
        """Create test data."""
        self.car = Car.objects.create(
            make='Toyota',
            model='Camry',
            year=2020,
            license_plate='ABC-1234',
            owner_name='John Doe',
            current_mileage=50000
        )

    def test_car_creation(self):
        """Test that car is created successfully."""
        self.assertEqual(self.car.make, 'Toyota')
        self.assertEqual(self.car.license_plate, 'ABC-1234')

    def test_car_string_representation(self):
        """Test car string representation."""
        self.assertEqual(str(self.car), '2020 Toyota Camry (ABC-1234)')


class MaintenanceModelTest(TestCase):
    """Test Maintenance model."""

    def setUp(self):
        """Create test data."""
        self.car = Car.objects.create(
            make='Honda',
            model='Civic',
            year=2021,
            license_plate='XYZ-5678',
            owner_name='Jane Doe',
            current_mileage=30000
        )

        self.maintenance = Maintenance.objects.create(
            car=self.car,
            maintenance_type='oil_change',
            date_performed='2024-01-15',
            cost=50.00,
            mileage=30000
        )

    def test_maintenance_creation(self):
        """Test that maintenance is created successfully."""
        self.assertEqual(self.maintenance.car, self.car)
        self.assertEqual(self.maintenance.maintenance_type, 'oil_change')