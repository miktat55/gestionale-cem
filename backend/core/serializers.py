from rest_framework import serializers
from .models import Customer, Product, BOM, Quote, QuoteItem, StockLocation, StockMove, WorkOrder, WorkOrderMaterial
class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = "__all__"
class StockLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockLocation
        fields = "__all__"
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
class BOMSerializer(serializers.ModelSerializer):
    class Meta:
        model = BOM
        fields = "__all__"
class QuoteItemSerializer(serializers.ModelSerializer):
    subtotal = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    class Meta:
        model = QuoteItem
        fields = "__all__"
class QuoteSerializer(serializers.ModelSerializer):
    items = QuoteItemSerializer(many=True)
    total = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    class Meta:
        model = Quote
        fields = ["id", "number", "customer", "date", "status", "created_by", "items", "total"]
    def create(self, validated_data):
        items_data = validated_data.pop("items", [])
        quote = Quote.objects.create(**validated_data)
        for item in items_data:
            QuoteItem.objects.create(quote=quote, **item)
        return quote
    def update(self, instance, validated_data):
        items_data = validated_data.pop("items", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if items_data is not None:
            instance.items.all().delete()
            for item in items_data:
                QuoteItem.objects.create(quote=instance, **item)
        return instance
class StockMoveSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMove
        fields = "__all__"
class WorkOrderMaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkOrderMaterial
        fields = "__all__"
class WorkOrderSerializer(serializers.ModelSerializer):
    materials = WorkOrderMaterialSerializer(many=True, required=False)
    class Meta:
        model = WorkOrder
        fields = ["id", "number", "product", "quantity", "status", "due_date", "created_from_quote", "materials"]
    def create(self, validated_data):
        materials = validated_data.pop("materials", [])
        wo = WorkOrder.objects.create(**validated_data)
        for mat in materials:
            WorkOrderMaterial.objects.create(work_order=wo, **mat)
        return wo
    def update(self, instance, validated_data):
        materials = validated_data.pop("materials", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if materials is not None:
            instance.materials.all().delete()
            for mat in materials:
                WorkOrderMaterial.objects.create(work_order=instance, **mat)
        return instance
