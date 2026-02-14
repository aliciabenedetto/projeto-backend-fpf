from django.urls import path, include
from django.contrib import admin
from rest_framework.routers import DefaultRouter
from .viewsets import (
    ClientViewSet,
    ProductViewSet,
    EmployeeViewSet,
    SaleViewSet
)

router = DefaultRouter()
router.register(r'clients', ClientViewSet)
router.register(r'products', ProductViewSet)
router.register(r'employees', EmployeeViewSet)
router.register(r'sales', SaleViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),

]