from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import HomePageViewSet

router = DefaultRouter()
router.register(r"pages", HomePageViewSet, basename="page")

urlpatterns = [
    path("", include(router.urls)),
]
