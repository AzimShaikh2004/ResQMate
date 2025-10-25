from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Service
from .serializers import ServiceSerializer
from .utils import calculate_distance


# ✅ Your existing view (keep it)
class ServiceListView(APIView):
    def get(self, request):
        services = Service.objects.all()
        serializer = ServiceSerializer(services, many=True)
        return Response(serializer.data)


# ✅ New function-based view for "nearest service search"
@api_view(['POST'])
def search_services(request):
    """
    API endpoint to find nearest services based on user's location and selected service type.
    """
    user_lat = request.data.get('latitude')
    user_lon = request.data.get('longitude')
    service_type = request.data.get('service_type')

    # Validate required fields
    if not all([user_lat, user_lon, service_type]):
        return Response({"error": "latitude, longitude, and service_type are required"}, status=400)

    # Filter by service type
    services = Service.objects.filter(service_type=service_type)
    result = []

    for service in services:
        distance = calculate_distance(float(user_lat), float(user_lon), service.latitude, service.longitude)
        result.append({
            "id": service.id,
            "name": service.name,
            "service_type": service.service_type,
            "distance_km": round(distance, 2),
            "phone_number": service.phone_number,
            "address": service.address,
        })

    # Sort by nearest distance
    result.sort(key=lambda x: x["distance_km"])
    return Response(result)
