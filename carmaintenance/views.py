"""
Views for car maintenance application.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.utils import timezone
from datetime import timedelta

from .models import Car, Maintenance
from .forms import CarForm, MaintenanceForm


# ==================== HOME & DASHBOARD ====================

def index(request):
    """Home page and dashboard."""
    context = {
        'page_title': 'Dashboard',
        'total_cars': Car.objects.filter(is_active=True).count(),
        'total_maintenance': Maintenance.objects.count(),
        'pending_maintenance': Maintenance.objects.filter(completed=False).count(),
        'total_costs': Maintenance.objects.aggregate(
            total=Sum('cost')
        )['total'] or 0,
    }

    # Get upcoming maintenance
    today = timezone.now().date()
    upcoming = Maintenance.objects.filter(
        completed=False,
        next_due_date__gte=today,
        next_due_date__lte=today + timedelta(days=30)
    ).order_by('next_due_date')[:5]

    context['upcoming_maintenance'] = upcoming

    # Get overdue maintenance
    overdue = Maintenance.objects.filter(
        completed=False,
        next_due_date__lt=today
    ).count()

    context['overdue_maintenance'] = overdue

    return render(request, 'carmaintenance/index.html', context)


# ==================== CAR VIEWS ====================

def car_list(request):
    """List all cars with pagination and filtering."""
    cars = Car.objects.all().order_by('-created_at')

    # Search functionality
    search_query = request.GET.get('q', '')
    if search_query:
        cars = cars.filter(
            Q(make__icontains=search_query) |
            Q(model__icontains=search_query) |
            Q(license_plate__icontains=search_query) |
            Q(owner_name__icontains=search_query)
        )

    # Filter by active status
    is_active = request.GET.get('active')
    if is_active == 'true':
        cars = cars.filter(is_active=True)
    elif is_active == 'false':
        cars = cars.filter(is_active=False)

    # Pagination
    paginator = Paginator(cars, 10)
    page_number = request.GET.get('page')
    cars = paginator.get_page(page_number)

    context = {
        'page_title': 'My Vehicles',
        'cars': cars,
        'search_query': search_query,
    }

    return render(request, 'carmaintenance/cars_form.html', context)


def car_detail(request, pk):
    """Display detailed information about a specific car."""
    car = get_object_or_404(Car, pk=pk)

    # Get related data
    maintenance_records = car.maintenance_set.all().order_by('-date_performed')[:10]

    # Calculate statistics
    total_maintenance_cost = car.maintenance_set.aggregate(
        total=Sum('cost')
    )['total'] or 0

    upcoming_maintenance = car.maintenance_set.filter(
        completed=False,
        next_due_date__isnull=False
    ).order_by('next_due_date').first()

    context = {
        'page_title': f'{car} - Details',
        'car': car,
        'maintenance_records': maintenance_records,
        'total_maintenance_cost': total_maintenance_cost,
        'upcoming_maintenance': upcoming_maintenance,
    }

    return render(request, 'carmaintenance/car_detail.html', context)


def car_create(request):
    """Create a new car record."""
    if request.method == 'POST':
        form = CarForm(request.POST)
        if form.is_valid():
            car = form.save()
            messages.success(request, f'Car {car} has been added successfully!')
            return redirect('car_detail', pk=car.pk)
    else:
        form = CarForm()

    context = {
        'page_title': 'Add New Vehicle',
        'form': form,
        'is_create': True,
    }

    return render(request, 'carmaintenance/car_form.html', context)


def car_update(request, pk):
    """Update an existing car record."""
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        form = CarForm(request.POST, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, f'Car {car} has been updated successfully!')
            return redirect('car_detail', pk=car.pk)
    else:
        form = CarForm(instance=car)

    context = {
        'page_title': f'Edit {car}',
        'form': form,
        'car': car,
        'is_create': False,
    }

    return render(request, 'carmaintenance/car_form.html', context)


def car_delete(request, pk):
    """Delete a car record."""
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        car_name = str(car)
        car.delete()
        messages.success(request, f'Car {car_name} has been deleted successfully!')
        return redirect('car_list')

    context = {
        'page_title': 'Confirm Delete',
        'object': car,
        'object_type': 'Car',
    }

    return render(request, 'carmaintenance/confirm_delete.html', context)


# ==================== MAINTENANCE VIEWS ====================

def maintenance_list(request):
    """List all maintenance records with filtering and search."""
    maintenance_records = Maintenance.objects.all().order_by('-date_performed')

    # Filter by car
    car_id = request.GET.get('car')
    if car_id:
        maintenance_records = maintenance_records.filter(car_id=car_id)

    # Filter by status
    status = request.GET.get('status')
    if status == 'completed':
        maintenance_records = maintenance_records.filter(completed=True)
    elif status == 'pending':
        maintenance_records = maintenance_records.filter(completed=False)

    # Search
    search_query = request.GET.get('q', '')
    if search_query:
        maintenance_records = maintenance_records.filter(
            Q(car__license_plate__icontains=search_query) |
            Q(car__make__icontains=search_query) |
            Q(car__model__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Pagination
    paginator = Paginator(maintenance_records, 20)
    page_number = request.GET.get('page')
    maintenance_records = paginator.get_page(page_number)

    context = {
        'page_title': 'Maintenance Records',
        'maintenance_records': maintenance_records,
        'cars': Car.objects.filter(is_active=True),
        'maintenance_types': Maintenance.MAINTENANCE_TYPE_CHOICES,
        'search_query': search_query,
    }

    return render(request, 'carmaintenance/maintenance.html', context)


def maintenance_create(request, car_id=None):
    """Create a new maintenance record."""
    car = None
    if car_id:
        car = get_object_or_404(Car, pk=car_id)

    if request.method == 'POST':
        form = MaintenanceForm(request.POST, request.FILES)
        if form.is_valid():
            maintenance = form.save()
            messages.success(
                request,
                f'Maintenance record has been added successfully!'
            )
            return redirect('car_detail', pk=maintenance.car.pk)
    else:
        initial_data = {}
        if car:
            initial_data['car'] = car
        form = MaintenanceForm(initial=initial_data)

    context = {
        'page_title': 'Add Maintenance Record',
        'form': form,
        'is_create': True,
        'car': car,
    }

    return render(request, 'carmaintenance/maintenance_form.html', context)


def maintenance_update(request, pk):
    """Update an existing maintenance record."""
    maintenance = get_object_or_404(Maintenance, pk=pk)

    if request.method == 'POST':
        form = MaintenanceForm(request.POST, request.FILES, instance=maintenance)
        if form.is_valid():
            form.save()
            messages.success(request, 'Maintenance record has been updated!')
            return redirect('car_detail', pk=maintenance.car.pk)
    else:
        form = MaintenanceForm(instance=maintenance)

    context = {
        'page_title': 'Edit Maintenance Record',
        'form': form,
        'maintenance': maintenance,
        'is_create': False,
    }

    return render(request, 'carmaintenance/maintenance_form.html', context)


def maintenance_delete(request, pk):
    """Delete a maintenance record."""
    maintenance = get_object_or_404(Maintenance, pk=pk)
    car_pk = maintenance.car.pk

    if request.method == 'POST':
        maintenance.delete()
        messages.success(request, 'Maintenance record has been deleted!')
        return redirect('car_detail', pk=car_pk)

    context = {
        'page_title': 'Confirm Delete',
        'object': maintenance,
        'object_type': 'Maintenance Record',
    }

    return render(request, 'carmaintenance/confirm_delete.html', context)


# ==================== ERROR HANDLERS ====================

def handler404(request, exception=None):
    """Handle 404 errors."""
    context = {
        'page_title': 'Page Not Found',
        'error_message': 'The page you are looking for does not exist.',
    }
    return render(request, 'carmaintenance/404.html', context, status=404)


def handler500(request):
    """Handle 500 errors."""
    context = {
        'page_title': 'Server Error',
        'error_message': 'An error occurred on the server. Please try again later.',
    }
    return render(request, 'carmaintenance/500.html', context, status=500)