from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import PostViewSet, DraftViewSet

router = DefaultRouter()
router.register(r"posts", PostViewSet)
router.register(r"users/me/drafts", DraftViewSet, basename="drafts")

urlpatterns = [path("", include(router.urls))]
