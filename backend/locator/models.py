from django.db import models


class Service(models.Model):
    SERVICE_TYPES = [
        ('hospital', 'Hospital'),
        ('police', 'Police Station'),
        ('puncture', 'Puncture Shop'),
        ('petrol', 'Petrol Pump'),
        ('fire', 'Fire Station'),
        ('ambulance', 'Ambulance'),
    ]

    name = models.CharField(max_length=100)
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPES)
    address = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.name} ({self.service_type})"


class SOSRequest(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    latitude = models.FloatField()
    longitude = models.FloatField()
    message = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SOS from {self.name} at {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"
