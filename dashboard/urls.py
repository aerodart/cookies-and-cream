from django.urls import path
from .views import dashboard_home, export_registrations_csv

urlpatterns = [
    path('', dashboard_home, name='dashboard_home'),
    path('export/<int:activity_id>/', export_registrations_csv, name='export_registrations_csv'),
]
