# properties/utils.py

from django.core.cache import cache
from django_redis import get_redis_connection
from .models import Property
import logging

# Define the logger at the top of the file
logger = logging.getLogger(__name__)


def get_all_properties():
    """
    Retrieve all properties with Redis low-level caching for 1 hour (3600 seconds)
    """
    # Try to get data from cache
    properties = cache.get('all_properties')

    if not properties:
        # Cache miss: fetch from database
        properties = list(Property.objects.all())
        # Store in Redis for 1 hour
        cache.set('all_properties', properties, timeout=3600)

    return properties


def get_redis_cache_metrics():
    """
    Retrieve Redis keyspace hit/miss metrics and calculate hit ratio
    """
    # Connect to Redis using django-redis
    redis_conn = get_redis_connection("default")  # 'default' is Django cache alias

    # Get Redis INFO stats
    info = redis_conn.info("stats")
    hits = info.get("keyspace_hits", 0)
    misses = info.get("keyspace_misses", 0)

    # Calculate hit ratio
    total = hits + misses
    hit_ratio = (hits / total) if total > 0 else 0

    metrics = {
        "hits": hits,
        "misses": misses,
        "hit_ratio": round(hit_ratio, 2)
    }

    # Log metrics
    logger.info(f"Redis cache metrics: {metrics}")

    return metrics
