from django.contrib import admin
from .models import Customer, Product, BOM, Quote, QuoteItem, StockLocation, StockMove, WorkOrder, WorkOrderMaterial
class QuoteItemInline(admin.TabularInline):
    model = QuoteItem
    extra = 1
@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ("number", "customer", "date", "status", "total")
    list_filter = ("status", "date")
    search_fields = ("number", "customer__name")
    inlines = [QuoteItemInline]
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    search_fields = ("name", "vat_number", "email")
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("sku", "name", "unit", "price", "is_stock_item")
    search_fields = ("sku", "name")
    list_filter = ("is_stock_item",)
@admin.register(BOM)
class BOMAdmin(admin.ModelAdmin):
    list_display = ("product", "component", "quantity")
    search_fields = ("product__sku", "component__sku")
@admin.register(StockLocation)
class StockLocationAdmin(admin.ModelAdmin):
    list_display = ("code", "name")
    search_fields = ("code", "name")
@admin.register(StockMove)
class StockMoveAdmin(admin.ModelAdmin):
    list_display = ("product", "from_location", "to_location", "quantity", "when", "reference")
    list_filter = ("when", "product")
@admin.register(WorkOrder)
class WorkOrderAdmin(admin.ModelAdmin):
    list_display = ("number", "product", "quantity", "status", "due_date")
    list_filter = ("status", "due_date")
    search_fields = ("number", "product__sku", "product__name")
@admin.register(WorkOrderMaterial)
class WorkOrderMaterialAdmin(admin.ModelAdmin):
    list_display = ("work_order", "component", "required_qty", "consumed_qty")
