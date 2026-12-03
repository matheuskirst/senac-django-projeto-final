from django.db import models
from django.db.models import Case, F, Value, When

from ..enums import StockLevelStatus
from .product import Product

class StockLevel(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="stock_levels")
    sku = models.CharField(max_length=40, unique=True)
    quantity = models.PositiveIntegerField(default=0)
    reorder_point = models.PositiveIntegerField(default=0)

    stock_status = models.GeneratedField(
        expression=Case(
            When(quantity=0, then=Value(StockLevelStatus.OUT_OF_STOCK.value)),
            When(quantity__lt=F("reorder_point"), then=Value(StockLevelStatus.LOW_STOCK.value)),
            default=Value(StockLevelStatus.IN_STOCK.value),
            output_field=models.IntegerField()
        ),
        output_field=models.IntegerField(choices=StockLevelStatus.choices),
        db_persist=True
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.product.name} | {self.location}: {self.quantity}"

    @property
    def stock_status_label(self) -> str:
        if self.stock_status is None:
            return ""
        return StockLevelStatus(self.stock_status).label

    @property
    def is_low_stock(self) -> bool:
        return self.stock_status == StockLevelStatus.LOW_STOCK

    @property
    def is_out_of_stock(self) -> bool:
        return self.stock_status == StockLevelStatus.OUT_OF_STOCK
