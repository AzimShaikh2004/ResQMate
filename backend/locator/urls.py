# locator/urls.py
from django.urls import path
from .views import ServiceListView, search_services

urlpatterns = [
    # Get list of all services
    path('', ServiceListView.as_view(), name='service-list'),
    
    # Find nearest service (Haversine formula)
    path('search/', search_services, name='search-services'),
]
