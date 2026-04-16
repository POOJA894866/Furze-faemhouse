from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
import json

from .models import HomePage


@require_http_methods(["GET"])
def homepage_api(request):
    """Get the home page content as JSON"""
    try:
        homepage = HomePage.objects.live().public().first()
        if not homepage:
            return JsonResponse(
                {"error": "No homepage found"},
                status=404
            )
        
        # Serialize the body StreamField blocks
        blocks_data = []
        if homepage.body:
            for block in homepage.body:
                try:
                    block_data = {
                        "type": block.block_type,
                        "data": block.value
                    }
                    blocks_data.append(block_data)
                except Exception as e:
                    print(f"Error serializing block: {e}")
        
        return JsonResponse({
            "id": homepage.id,
            "title": homepage.title,
            "slug": homepage.slug,
            "body": blocks_data,
            "live": homepage.live,
            "first_published_at": str(homepage.first_published_at) if homepage.first_published_at else None,
            "last_published_at": str(homepage.last_published_at) if homepage.last_published_at else None,
        })
    except Exception as e:
        import traceback
        traceback.print_exc()
        return JsonResponse(
            {"error": str(e)},
            status=500
        )

