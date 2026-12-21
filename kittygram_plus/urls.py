# kittygram_plus/urls.py
from rest_framework.routers import DefaultRouter

from django.urls import include, path

from cats.views import CreateRetrieveViewSet, CatViewSet, OwnerViewSet

router = DefaultRouter()
router.register('cats', CatViewSet)
router.register('owners', OwnerViewSet)
router.register(r'mycats', CreateRetrieveViewSet, basename='mycats')

urlpatterns = [
    path('', include(router.urls)),
]