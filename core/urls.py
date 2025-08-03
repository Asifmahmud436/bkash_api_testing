from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import IceCreamViewSet

router = DefaultRouter()
router.register(r'icecreams',IceCreamViewSet)

urlpatterns = [
    path('',include(router.urls)),
]
