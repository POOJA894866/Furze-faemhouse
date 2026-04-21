from django.urls import path, include

urlpatterns = [
    path("api/", include("home.api_urls")),
]