"""
URL configuration for carmaintenance app.
"""

from django.urls import path
from . import views

app_name = 'carmaintenance'

urlpatterns = [
    # Home and Dashboard
    path('', views.index, name='index'),

    # Car URLs
    path('cars/', views.car_list, name='car_list'),
    path('cars/create/', views.car_create, name='car_create'),
    path('cars/<int:pk>/', views.car_detail, name='car_detail'),
    path('cars/<int:pk>/edit/', views.car_update, name='car_update'),
    path('cars/<int:pk>/delete/', views.car_delete, name='car_delete'),

    # Maintenance URLs
    path('maintenance/', views.maintenance_list, name='maintenance_list'),
    path('maintenance/create/', views.maintenance_create, name='maintenance_create'),
    path('maintenance/<int:pk>/edit/', views.maintenance_update, name='maintenance_update'),
    path('maintenance/<int:pk>/delete/', views.maintenance_delete, name='maintenance_delete'),
    path('cars/<int:car_id>/maintenance/create/', views.maintenance_create, name='car_maintenance_create'),
]