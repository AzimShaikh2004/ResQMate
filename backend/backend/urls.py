from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # All service-related routes now go through locator/urls.py
    path('api/services/', include('locator.urls')),
]
