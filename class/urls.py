from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ResultViewSet,home

router = DefaultRouter()
router.register(r'results', ResultViewSet, basename='results')

urlpatterns = [
    path('', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    path('',home),
]