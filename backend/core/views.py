from rest_framework import viewsets, decorators, response, status
from django.db.models import Sum, F, Case, When
from .models import Customer, Product, BOM, Quote, StockLocation, StockMove, WorkOrder
from .serializers import (CustomerSerializer, ProductSerializer, BOMSerializer, QuoteSerializer,
    StockLocationSerializer, StockMoveSerializer, WorkOrderSerializer)
from .permissions import IsSales, IsWarehouse, IsProduction, ReadOnly
from rest_framework.permissions import IsAuthenticated
class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all().order_by("name")
    serializer_class = CustomerSerializer
    permission_classes = [IsAuthenticated]
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("sku")
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
class BOMViewSet(viewsets.ModelViewSet):
    queryset = BOM.objects.all()
    serializer_class = BOMSerializer
    permission_classes = [IsAuthenticated]
class QuoteViewSet(viewsets.ModelViewSet):
    queryset = Quote.objects.all().order_by("-date")
    serializer_class = QuoteSerializer
    permission_classes = [IsSales | ReadOnly]
    @decorators.action(detail=True, methods=["post"], permission_classes=[IsSales])
    def set_status(self, request, pk=None):
        quote = self.get_object()
        status_value = request.data.get("status")
        if status_value not in dict(Quote.STATUS_CHOICES):
            return response.Response({"detail":"Invalid status"}, status=status.HTTP_400_BAD_REQUEST)
        quote.status = status_value
        quote.save()
        return response.Response({"status": quote.status})
class StockLocationViewSet(viewsets.ModelViewSet):
    queryset = StockLocation.objects.all()
    serializer_class = StockLocationSerializer
    permission_classes = [IsAuthenticated]
class StockMoveViewSet(viewsets.ModelViewSet):
    queryset = StockMove.objects.all().order_by("-when")
    serializer_class = StockMoveSerializer
    permission_classes = [IsWarehouse | ReadOnly]
class WorkOrderViewSet(viewsets.ModelViewSet):
    queryset = WorkOrder.objects.all().order_by("-created_at")
    serializer_class = WorkOrderSerializer
    permission_classes = [IsProduction | ReadOnly]
    @decorators.action(detail=True, methods=["post"], permission_classes=[IsProduction])
    def set_status(self, request, pk=None):
        wo = self.get_object()
        status_value = request.data.get("status")
        if status_value not in dict(WorkOrder.STATUS_CHOICES):
            return response.Response({"detail":"Invalid status"}, status=status.HTTP_400_BAD_REQUEST)
        wo.status = status_value
        wo.save()
        return response.Response({"status": wo.status})
class InventoryViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    def list(self, request):
        moves = StockMove.objects.values("product__id", "product__sku", "product__name").annotate(
            qty_in=Sum(Case(When(to_location__isnull=False, then=F("quantity")), default=0)),
            qty_out=Sum(Case(When(from_location__isnull=False, then=F("quantity")), default=0)),
        )
        data = []
        for m in moves:
            total = (m["qty_in"] or 0) - (m["qty_out"] or 0)
            data.append({"product_id": m["product__id"],"sku": m["product__sku"],"name": m["product__name"],"on_hand": total})
        return response.Response(data)
