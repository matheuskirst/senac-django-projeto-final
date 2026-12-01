from django.db import models

from .product import Product
from ..enums import MovementType

class StockMovement(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="movements")
    movement_type = models.CharField(choices=MovementType.choices)
    quantity = models.PositiveIntegerField(default=0)

    description = models.CharField(
        max_length=200,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
