from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    HealthCheckView,
    ItemMasterViewSet,
    PackingListViewSet
)


router = DefaultRouter()

router.register('health', HealthCheckView, basename='health')
router.register('items', ItemMasterViewSet, basename='items')
router.register('packing-lists', PackingListViewSet, basename='packing-lists')


urlpatterns = [
    path('', include(router.urls)),
]