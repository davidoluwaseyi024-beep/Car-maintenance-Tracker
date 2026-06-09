"""
Forms for car maintenance application.
"""

from django import forms
from django.core.exceptions import ValidationError
from .models import Car, Maintenance


class CarForm(forms.ModelForm):
    """
    Form for creating and updating Car records.
    """

    class Meta:
        model = Car
        fields = [
            'make', 'model', 'year', 'license_plate',
            'owner_name', 'purchase_date', 'current_mileage',
            'fuel_type', 'color', 'vin', 'description', 'is_active'
        ]
        widgets = {
            'make': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Toyota',
                'required': True
            }),
            'model': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Camry',
                'required': True
            }),
            'year': forms.NumberInput(attrs={
                'class': 'form-control',
                'type': 'number',
                'placeholder': '2020',
                'required': True,
                'min': '1900',
                'max': '2099'
            }),
            'license_plate': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., ABC-1234',
                'required': True
            }),
            'owner_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Full name of owner',
                'required': True
            }),
            'purchase_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'current_mileage': forms.NumberInput(attrs={
                'class': 'form-control',
                'type': 'number',
                'placeholder': '50000',
                'required': True,
                'step': '0.01',
                'min': '0'
            }),
            'fuel_type': forms.Select(attrs={
                'class': 'form-select',
                'required': True
            }),
            'color': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Silver'
            }),
            'vin': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Vehicle Identification Number',
                'maxlength': '17'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Additional notes about the vehicle...'
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }

    def clean_year(self):
        """Validate year."""
        year = self.cleaned_data.get('year')
        from django.utils import timezone
        current_year = timezone.now().year

        if year < 1900 or year > current_year + 1:
            raise ValidationError('Please enter a valid year.')

        return year

    def clean_current_mileage(self):
        """Validate mileage."""
        mileage = self.cleaned_data.get('current_mileage')

        if mileage < 0:
            raise ValidationError('Mileage cannot be negative.')

        return mileage

    def clean_license_plate(self):
        """Validate license plate uniqueness."""
        license_plate = self.cleaned_data.get('license_plate')

        # Check if license plate is unique (except for current instance)
        existing = Car.objects.filter(license_plate=license_plate)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise ValidationError('This license plate is already registered.')

        return license_plate.upper()


class MaintenanceForm(forms.ModelForm):
    """
    Form for creating and updating Maintenance records.
    """

    class Meta:
        model = Maintenance
        fields = [
            'car', 'maintenance_type', 'description', 'date_performed',
            'cost', 'mileage', 'service_provider', 'next_due_date',
            'next_due_mileage', 'completed', 'notes'
        ]
        widgets = {
            'car': forms.Select(attrs={
                'class': 'form-select',
                'required': True
            }),
            'maintenance_type': forms.Select(attrs={
                'class': 'form-select',
                'required': True
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Describe the maintenance work performed...'
            }),
            'date_performed': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'required': True
            }),
            'cost': forms.NumberInput(attrs={
                'class': 'form-control',
                'type': 'number',
                'placeholder': '0.00',
                'required': True,
                'step': '0.01',
                'min': '0'
            }),
            'mileage': forms.NumberInput(attrs={
                'class': 'form-control',
                'type': 'number',
                'placeholder': '0',
                'required': True,
                'step': '0.01',
                'min': '0'
            }),
            'service_provider': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., ABC Auto Repair Shop'
            }),
            'next_due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'next_due_mileage': forms.NumberInput(attrs={
                'class': 'form-control',
                'type': 'number',
                'placeholder': '0',
                'step': '0.01',
                'min': '0'
            }),
            'completed': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Additional notes...'
            })
        }

    def clean(self):
        """Validate form data."""
        cleaned_data = super().clean()
        date_performed = cleaned_data.get('date_performed')
        next_due_date = cleaned_data.get('next_due_date')
        cost = cleaned_data.get('cost')
        mileage = cleaned_data.get('mileage')

        # Validate dates
        if date_performed and next_due_date:
            if next_due_date <= date_performed:
                raise ValidationError(
                    'Next due date must be after the date performed.'
                )

        # Validate cost
        if cost is not None and cost < 0:
            raise ValidationError('Cost cannot be negative.')

        # Validate mileage
        if mileage is not None and mileage < 0:
            raise ValidationError('Mileage cannot be negative.')

        return cleaned_data

    def clean_cost(self):
        """Validate cost."""
        cost = self.cleaned_data.get('cost')

        if cost is not None and cost < 0:
            raise ValidationError('Cost cannot be negative.')

        return cost

    def clean_mileage(self):
        """Validate mileage."""
        mileage = self.cleaned_data.get('mileage')

        if mileage is not None and mileage < 0:
            raise ValidationError('Mileage cannot be negative.')

        return mileage