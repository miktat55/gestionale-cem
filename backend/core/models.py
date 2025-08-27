from django.db import models
from django.contrib.auth import get_user_model
User = get_user_model()
class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True
class Customer(TimeStampedModel):
    name = models.CharField(max_length=255)
    vat_number = models.CharField(max_length=50, blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=50, blank=True, null=True)
    def __str__(self):
        return self.name
class StockLocation(TimeStampedModel):
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    def __str__(self):
        return f"{self.code} - {self.name}"
class Product(TimeStampedModel):
    sku = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=255)
    unit = models.CharField(max_length=16, default="pz")
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    is_stock_item = models.BooleanField(default=True)
    default_location = models.ForeignKey(StockLocation, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return f"{self.sku} - {self.name}"
class BOM(TimeStampedModel):
    product = models.ForeignKey(Product, related_name="bom_items", on_delete=models.CASCADE)
    component = models.ForeignKey(Product, related_name="component_of", on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=12, decimal_places=3)
    class Meta:
        unique_together = ("product", "component")
    def __str__(self):
        return f"{self.product.sku} <= {self.quantity} x {self.component.sku}"
class Quote(TimeStampedModel):
    STATUS_CHOICES = [("draft","Bozza"),("sent","Inviato"),("accepted","Accettato"),("rejected","Rifiutato")]
    number = models.CharField(max_length=32, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT)
    date = models.DateField()
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default="draft")
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return self.number
    @property
    def total(self):
        return sum([item.subtotal for item in self.items.all()])
class QuoteItem(models.Model):
    quote = models.ForeignKey(Quote, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT, null=True, blank=True)
    description = models.CharField(max_length=255)
    quantity = models.DecimalField(max_digits=12, decimal_places=3)
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    discount = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    @property
    def subtotal(self):
        gross = self.quantity * self.unit_price
        return gross * (1 - (self.discount or 0)/100)
class StockMove(TimeStampedModel):
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    from_location = models.ForeignKey(StockLocation, on_delete=models.PROTECT, related_name="moves_out", null=True, blank=True)
    to_location = models.ForeignKey(StockLocation, on_delete=models.PROTECT, related_name="moves_in", null=True, blank=True)
    quantity = models.DecimalField(max_digits=12, decimal_places=3)
    reference = models.CharField(max_length=255, blank=True, null=True)
    when = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.product.sku} {self.quantity} from {self.from_location} to {self.to_location}"
class WorkOrder(TimeStampedModel):
    STATUS_CHOICES = [("planned","Pianificato"),("in_progress","In lavorazione"),("done","Completato"),("cancelled","Annullato")]
    number = models.CharField(max_length=32, unique=True)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=12, decimal_places=3)
    status = models.CharField(max_length=16, choices=STATUS_CHOICES, default="planned")
    due_date = models.DateField(null=True, blank=True)
    created_from_quote = models.ForeignKey(Quote, on_delete=models.SET_NULL, null=True, blank=True)
    def __str__(self):
        return self.number
class WorkOrderMaterial(TimeStampedModel):
    work_order = models.ForeignKey(WorkOrder, related_name="materials", on_delete=models.CASCADE)
    component = models.ForeignKey(Product, on_delete=models.PROTECT)
    required_qty = models.DecimalField(max_digits=12, decimal_places=3)
    consumed_qty = models.DecimalField(max_digits=12, decimal_places=3, default=0)
