from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import (CustomerViewSet, ProductViewSet, BOMViewSet, QuoteViewSet,
    StockLocationViewSet, StockMoveViewSet, WorkOrderViewSet, InventoryViewSet)
router = DefaultRouter()
router.register(r"customers", CustomerViewSet)
router.register(r"products", ProductViewSet)
router.register(r"bom", BOMViewSet)
router.register(r"quotes", QuoteViewSet)
router.register(r"locations", StockLocationViewSet)
router.register(r"moves", StockMoveViewSet)
router.register(r"workorders", WorkOrderViewSet)
router.register(r"inventory", InventoryViewSet, basename="inventory")
urlpatterns = [path("", include(router.urls)),]
