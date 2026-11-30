from django.db import models

from .product import Product
from .warehouse import Warehouse

class WarehouseItem(models.Model):
    facility = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    location = models.CharField(max_length=50)
    quantity = models.PositiveIntegerField(default=0)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["facility", "product"], name="unique_facility_product_sku"
            )
        ]

    def __str__(self):
        return f"{self.facility} | {self.product_name}: {self.quantity}"
