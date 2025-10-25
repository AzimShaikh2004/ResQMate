from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'service_type', 'phone_number')
    search_fields = ('name', 'service_type')
    list_filter = ('service_type',)
