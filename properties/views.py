from django.shortcuts import render
from django.http import JsonResponse
from .utils import get_all_properties  # Import the low-level cache function

def property_list(request):
    """
    Return all properties using low-level Redis cache (1 hour)
    """
    # Fetch properties from Redis cache or DB
    properties = get_all_properties()

    # Serialize queryset into JSON
    data = [
        {
            "id": prop.id,
            "title": prop.title,
            "description": prop.description,
            "price": str(prop.price),
            "location": prop.location,
            "created_at": prop.created_at.isoformat(),
        }
        for prop in properties
    ]

    return JsonResponse(data, safe=False)
